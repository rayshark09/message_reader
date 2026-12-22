# L'extraction
 
Ce document décrit l'étape d'extraction des commandes à partir des conversations brutes : son architecture, et les choix techniques. Pour la vue d'ensemble du projet, voir le [README](../../README.md).
 
---
 
## Présentation
L'objectif de cette partie du travail est d'automatiser la sauvegarde des commandes en base de données à partir d'informations contenus dans des conversations. Les différentes étapes du flux sont les suivantes :
```
load_conversation → load_catalogue → extract → resolve → triage → write_order / write_warning → finalize
```
 
![Graphe du workflow](../exports/extration_graph.png)
 
*Flux de travail généré à partir de StateGraph.get_graph*
 
Le graphe LangGraph a des **arêtes fixes** : l'ordre des étapes est dans le code. Les LLM n'interviennent qu'à deux endroits (`extract`, `resolve`) et n'ont **aucun outil**. Le reste est du code déterministe ou des appels à un serveur MCP.
 
| Nœud | Rôle | Écrit dans l'état | Fait par |
|---|---|---|---|
| `load_conversation` | Lire la conversation | `conversation` | MCP |
| `load_catalogue` | Lire tout le catalogue | `catalogue` | MCP |
| `extract` | Extraire identité, produits, quantités | `extraction` | LLM |
| `resolve` | Rapprocher chaque mention d'un SKU | `resolutions`, `candidate` | LLM + code |
| `triage` | Commande complète, incomplète ou absente ? | `triage` | Code |
| `write_order` | Créer la commande | `order` | MCP |
| `write_warning` | Enregistrer un brouillon à valider | `warning` | MCP |
| `finalize` | Construire la réponse pour le front | `reply` | Code |
 
## L'état partagé
 
Les données circulent par un **état partagé** (`workflow_state.py`), jamais par un LLM : rien à recopier, donc rien à perdre ni à déformer.
 
- Chaque champ est écrit par **une seule étape**. Seules `trace` et `errors` s'accumulent.
- Entrée : `conversation_id`. Sortie : `reply` et `trace`.
- Une étape qui doit arrêter le run (rien de nouveau, pas de commande, erreur) écrit `reply` ; toutes les routes mènent alors à `finalize`.
| | |
|---|---|
| **Entrée** | La conversation _id et begin_at_message_id|
| **Sortie** | Un `WorkFlowOutput` (voir [schema.graph]()) |
 
## Les étapes
 
### 1. Lecture : `load_conversation`, `load_catalogue`
 
- `get_conversation` renvoie la conversation **entière** (l'accord peut s'étendre sur des messages déjà traités), les participants et `trigger_message_id`. Si le dernier message est déjà traité, l'outil répond `noop` et le run s'arrête avec `up_to_date`.
- Un visiteur anonyme n'expose que son identifiant technique. Un client enregistré expose son identité.
- `list_products` n'a aucun paramètre et renvoie tout le catalogue, produits inactifs compris (`is_active`). Il est lu après la conversation : rien n'est chargé si elle est déjà traitée.
 
### 2. Extraction : `extract`
 
Le LLM remplit un `ExtractionResult` (`schemas.py`). Tout est optionnel : un champ introuvable reste à `null`.
 
```json
{"has_order_intent": true,
 "order": {
   "identity": {"nom": "Durand", "prenom": "Camille", "phone": "0600000000", "email": null},
   "items": [{"product_mention": "la grande taille, la bleue",
              "product_description": "Boîte de grande taille, de couleur bleue", "quantity": 2}],
   "discount": null, "amount_paid": null, "status": null, "cancel_reason": null, "ambiguities": []}}
```
 
*Exemple fictif, pour la conversation « deux boîtes de la grande, la bleue. Camille Durand, 06 00 00 00 00 ».*
 
- **Tolérant en amont, strict en aval.** Une commande incomplète est un cas normal, pas une erreur : le LLM n'est jamais forcé d'inventer une valeur.
- **Le LLM n'extrait que ce qui est dans le texte.** Jamais d'identifiant, de date, de total, de prix, de SKU ni de statut de paiement : ces valeurs viennent du système. Le statut se limite à `in_progress` ou `cancelled`.
- **`product_mention` et `product_description`** : les mots du client, plus une phrase de contexte (taille, couleur, prix évoqué) qui aide le rapprochement. C'est un indice, jamais une preuve.
- **`has_order_intent`** arrête proprement les conversations sans commande. **`ambiguities`** laisse l'extracteur signaler ses doutes, et une ambiguïté envoie la commande en validation humaine.
- **Nettoyage par des validateurs** : `""`, `"inconnu"` ou `"n/a"` deviennent `null`, les téléphones sont normalisés, les champs inconnus sont refusés (`extra="forbid"`).
 
### 3. Résolution produit : `resolve`
 
Le client écrit « la grande boîte », pas une référence. Cette étape est **distincte de l'extraction** : une tâche par appel, et l'ambiguïté devient explicite (`matched`, `ambiguous` avec candidats, `not_found`) au lieu d'être tranchée en silence.
 
- Le LLM ne voit **ni la conversation** ni les produits inactifs : seulement les lignes extraites et le catalogue actif. Il renvoie des **décisions** (`ItemResolution`), pas des données.
- Le code filtre les candidats sur le catalogue actif, puis assemble l'`OrderCandidate` (`build_candidate`) : fusion par index, lignes vides écartées, identité d'un client enregistré lue en base plutôt que déduite par le LLM.
 
### 4. Tri : `triage`
 
Fonction pure et déterministe, sans base ni LLM. Une commande est **`complete`** seulement si :
 
- nom et prénom sont présents, et un contact exploitable (email ou téléphone) l'est aussi pour un visiteur ;
- chaque ligne a un SKU résolu (`matched`), présent dans le catalogue, **actif**, sans doublon, avec une quantité ≥ 1 ;
- une annulation a un motif ;
- les montants sont cohérents (remise ≤ sous-total, versé ≤ total, calculés avec les prix du catalogue) ;
- l'extracteur n'a signalé aucune ambiguïté.
 
Sinon : **`incomplete`**, avec `missing_fields` et une raison par champ (`missing`, `ambiguous`, `inactive`, `exceeds_total`…) visible par l'humain qui validera le brouillon. Un candidat entièrement vide donne `no_order`.
 
### 5. Écriture : `write_order`, `write_warning`
 
Le serveur MCP est l'autorité : il **revalide** tout, relit les prix en base et calcule `unit_price`, `total_amount` et `payment_status`.
 
- **Idempotence** : la clé `conversation_id:trigger_message_id` empêche qu'un rejeu crée une seconde commande ou un second brouillon (`already_existed=true`).
- **Effets de bord garantis par le code**, dans la même transaction que l'écriture : curseur du dernier message traité, notification pour le front, ligne de trace d'exécution. Le LLM n'a jamais à y penser.
- **Repli** : si le serveur rejette une commande que le tri jugeait complète (`validation_failed`), elle part en brouillon (`missing_fields=["order"]`) au lieu d'être perdue.
 
### 6. Finalisation : `finalize`
 
Construit la `WorkflowReply` consommée par le front : `created` (avec `order_id`), `needs_review` (avec `warning_id` et `missing_fields`), `no_order`, `up_to_date` ou `error`.
 
## Appels aux LLM
On va utiliser ici langchain avec le structured_output. Pourquoi langchain ? Pour facilement passer d'un modèle à l'autre sans toutefois réécrire le code. Pourquoi structured_output ? Pour controller la sortie du LLM.
```python
structured_llm = llmclient.with_structured_output(schema)
messages = [
   SystemMessage(system),
   HumanMessage(human)
]
response = structured_llm.invoke(messages)
result = schema.model_validate(response) if response is not None else None
```
 
## Sécurité et fiabilité
 
- **Les messages sont du texte non fiable** (visiteurs anonymes, injection de prompt possible). Ils sont envoyés dans un **bloc JSON balisé** dont les `<` sont échappés : un message ne peut ni fermer le bloc ni simuler un autre tour de parole.
- **Les LLM n'ont aucun outil d'écriture.** Même détournés, ils ne produisent que du JSON conforme à un schéma, qui passe ensuite par le tri puis par la revalidation du serveur.
- **Un seul réessai** sur les erreurs marquées réessayables ; les écritures étant idempotentes, rejouer est sans danger.
- **Les erreurs conservées dans l'état ne contiennent jamais de contenu de conversation**, seulement un code et le nom de l'exception.
 
## Simulation
 
Des commandes générées à partir de ce flux de travail pour plus de détails sur les résultats de la simulation consulter [comparaison](../exports/comparaison.md)
 

![Résultat de la simulation](../exports/admin_order.png)
 
*Commandes générées par lors de la simulation affichées depuis l'admin django*

 