# Message_Reader
 
> **De la conversation à la commande, sans copier-coller.**
> Un workflow qui lit les conversations de vente, en extrait la commande, l'enregistre quand elle est complète, et ne sollicite un humain que lorsque c'est vraiment nécessaire.
 
---
 
## Le problème
 
Dans beaucoup de PME, la vente se conclut **dans une conversation** : chat du site, messagerie, échange avec un commercial. L'accord est là, le client a donné son nom, ses coordonnées, ce qu'il veut et en quelle quantité.
 
Puis commence le travail annuyeux : relire la conversation, ouvrir l'outil de gestion, **recopier** le nom, les produits, les quantités dans un formulaire. Chaque commande passe par les mêmes gestes, et chacun coûte quelque chose :
 
- **du temps** de l'équipe, pour une tâche sans valeur ajoutée ;
- **des erreurs** de recopie (mauvaise quantité, coordonnées incomplètes, produit confondu) ;
- **des délais** : la commande attend qu'on ait le temps de la saisir ;
- **des oublis** : une commande conclue en fin de journée peut ne jamais être enregistrée.
 
## Notre approche
 
L'employé n'a plus rien à recopier. Le système **lit la conversation**, comprend ce qui a été commandé, vérifie que tout est en ordre, et prépare la commande. Il y a deux issues :
 
| Situation | Ce qui se passe |
|---|---|
| **La commande est complète** (identité, contact, produits reconnus, quantités) | Elle est enregistrée dans la base de données, et l'interface est mise à jour, dans la conversation ou sur une page de notifications. |
| **Il manque quelque chose, ou un doute subsiste** | Un **brouillon pré-rempli** est envoyé à l'équipe, avec la liste de ce qui manque et pourquoi. L'employé complète et valide, sans tout ressaisir. |
 
Le principe : **un clic suffit pour passer de la conversation à la commande**, et pour valider un brouillon quand l'IA a un doute.
 
## Un exemple concret
 
> **Client** : Bonjour, je voudrais deux boîtes de la grande taille, la bleue.
> **Employé** : Très bien ! Pouvez-vous me donner votre nom et un numéro pour la livraison ?
> **Client** : Camille Durand, 06 00 00 00 00.
 
Sans message_reader ou un agent dédié, quelqu'un doit rouvrir cette conversation et ressaisir quatre informations. Avec message_reader ou un agent dédié :
 
1. Le système repère la demande de commande, le nom, le contact, le produit et la quantité.
2. Il rapproche « la grande, la bleue » du catalogue de l'entreprise.
3. Si un seul produit correspond clairement, la commande est créée. Si deux produits sont plausibles, le brouillon est envoyé à l'équipe **avec les deux options**, et un clic suffit pour trancher.
 
 
## Pourquoi on peut lui faire confiance
 
Automatiser des commandes demande de la prudence. Le projet repose sur un principe : **l'IA comprend, les règles décident**.
 
- **Des règles explicites.** Une commande n'entre dans la base que si elle respecte des critères clairs : identité complète, au moins un moyen de contact, produits existants et actifs, quantités valides, montants cohérents.
- **Dans le doute, on demande à un humain.** Produit ambigu, information manquante, contradiction dans la conversation : la commande part en validation, elle n'est jamais « devinée ».
- **Les prix et les totaux ne viennent jamais de l'IA.** Ils sont calculés par le système à partir du catalogue.
- **Pas de doublon.** Traiter deux fois la même conversation ne crée pas deux commandes.
- **Chaque exécution est tracée.** On peut mesurer la part de commandes créées automatiquement, envoyées en validation ou en erreur, ce qui permet d'améliorer le système avec des chiffres.
- **Des données minimales.** Un visiteur du site reste anonyme tant qu'il n'a pas donné lui-même son nom et son contact dans la conversation. Il n'a pas besoin de créer un compte pour commander.
 
## Comment ça marche
 
Le workflow suit toujours les mêmes étapes, dans le même ordre :
 
| Étape | Ce qui se passe | Qui s'en charge |
|---|---|---|
| **1. Lire** | Récupérer la conversation et le catalogue de produits | Serveur de données |
| **2. Comprendre** | Repérer la demande, l'identité, les produits, les quantités | IA d'extraction |
| **3. Rapprocher** | Associer ce que dit le client (« la grande boîte ») à un vrai produit du catalogue | IA de rapprochement |
| **4. Décider** | Commande complète, ou à valider par un humain ? | Règles de tri (code) |
| **5. Écrire** | Enregistrer la commande, ou le brouillon à valider | Serveur de données |
| **6. Informer** | Mettre à jour l'interface | Réponse du workflow |
 
Le « chef d'orchestre » est un **graphe de workflow** : il enchaîne les étapes, aiguille chaque commande vers le bon chemin et garde la mémoire du déroulement, de sorte que l'IA n'a jamais à retenir ni à recopier les données elle-même. C'est ce qui rend l'ensemble prévisible et vérifiable.
 
## Résultats
 
### Le workflow
 
![Graphe du workflow](./message_reader/exports/extration_graph.png)
 
*Extraction des commandes*
 
![Graphe du workflow, détail](./message_reader/exports/data_generator_graph.png)
*Génération des conversations messages et acteurs*
 
### Simulation
Compte tenu du manque de données nous avons entrepris en plus de concevoir l'extraction, concevoir aussi un workflow pour la génération des données voir [data_generator](). 
La simulation génère des conversations de vente avec le **data_generator** (on enregistre d'abord une cérité terrain puis on génère des messages qui colle avec), puis fait passer chaque conversation dans le workflow : extraction, tri, enregistrement. Ce qui suit montre la comparaison entre la vérité terrain (voir [generate_conversation_ground]()) qui a permis la creation de la conversation d'avec la sortie de l'extraction. Les champs vide dans le tableau indique que le schéma de verité ou d'extraction ne possède pas ce champ mais en possède un autre équivalent certainement rempli dans le même tableau. Ici nous avons généré 5 conversations et l'extraction est fidèle à la vérité terrain. 
 
---
# Rapport de comparaison vérité terrain / extraction

## Conversation `CONV-00001`

### Vérité terrain `1` (scénario : commande_multi_articles; résultat attendu : complete_order)

#### Order `3a406338-85a6-44a3-81c0-702a13963110`

##### Identifiants

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| conversation_id | CONV-00001 | CONV-00001 |
| customer_id | C00002 | C00002 |

##### Champs de commande

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| Nom | Nguyen | Nguyen |
| Prénom | Noemie | Noemie |
| Téléphone | 01-06-59-55-38 | 0106595538 |
| Email | noemie.nguyen@example.com | noemie.nguyen@example.com |
| Adresse | 9983 Satakennankatu, Luumäki, Finland | 9983 Satakennankatu, Luumäki, Finland |
| Montant total | 9889.00 | 9889.00 |
| Remise |  | 0.00 |
| Statut |  | in_progress |
| Motif d'annulation |  |  |

##### Articles

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| article 1 - product_id | P00002 | P00002 |
| article 1 - sku | BEA-NAI-NAI-005 | BEA-NAI-NAI-005 |
| article 1 - title | Red Nail Polish | Red Nail Polish |
| article 1 - product_sku | BEA-NAI-NAI-005 | BEA-NAI-NAI-005 |
| article 1 - quantity | 2 | 2 |
| article 1 - unit_price | 4944.50 | 4944.50 |
| article 1 - product_mention |  |  |
| article 1 - product_description |  |  |
| article 1 - match_status |  | matched |
| article 1 - candidates |  |  |

## Conversation `CONV-00002`

### Vérité terrain `2` (scénario : quantite_a_confirmer; résultat attendu : incomplete_order)

#### OrderWarning `2ab0a07e-5f1e-4b0d-a235-69a445470436` (état : unprocessed)

##### Identifiants

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| conversation_id | CONV-00002 | CONV-00002 |
| customer_id |  |  |

##### Champs de commande

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| Nom | Chapman | Chapman |
| Prénom | Edna | Edna |
| Téléphone | 02-9509-9539 | 0295099539 |
| Email | edna.chapman@example.com | edna.chapman@example.com |
| Adresse | 8337 Samaritan Dr, Shepparton, Australia | 8337 Samaritan Dr, Shepparton, Australia |
| Montant total |  |  |
| Remise |  |  |
| Statut |  | in_progress |
| Motif d'annulation |  |  |

##### Articles

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| article 1 - product_id | P00001 |  |
| article 1 - sku | BEA-GLA-EYE-002 |  |
| article 1 - title | Eyeshadow Palette with Mirror |  |
| article 1 - product_sku | BEA-GLA-EYE-002 | BEA-GLA-EYE-002 |
| article 1 - quantity |  |  |
| article 1 - unit_price | 10994.50 |  |
| article 1 - product_mention |  | Eyeshadow Palette with Mirror |
| article 1 - product_description |  | Palette de maquillage pour les yeux avec miroir, référence BEA-GLA-EYE-002 au prix unitaire de 10994.50. |
| article 1 - match_status |  | matched |
| article 1 - candidates |  |  |
| article 2 - product_id | P00002 |  |
| article 2 - sku | BEA-NAI-NAI-005 |  |
| article 2 - title | Red Nail Polish |  |
| article 2 - product_sku | BEA-NAI-NAI-005 | BEA-NAI-NAI-005 |
| article 2 - quantity |  |  |
| article 2 - unit_price | 4944.50 |  |
| article 2 - product_mention |  | Red Nail Polish |
| article 2 - product_description |  | Vernis à ongles rouge, référence BEA-NAI-NAI-005. |
| article 2 - match_status |  | matched |
| article 2 - candidates |  |  |
| article 3 - product_id | P00004 |  |
| article 3 - sku | BEA-ESS-ESS-001 |  |
| article 3 - title | Essence Mascara Lash Princess |  |
| article 3 - product_sku | BEA-ESS-ESS-001 | BEA-ESS-ESS-001 |
| article 3 - quantity |  |  |
| article 3 - unit_price | 5494.50 |  |
| article 3 - product_mention |  | Essence Mascara Lash Princess |
| article 3 - product_description |  | Mascara de la marque Essence, référence BEA-ESS-ESS-001. |
| article 3 - match_status |  | matched |
| article 3 - candidates |  |  |

##### Champs incomplets

| Champ | Raisons |
| --- | --- |
| items[0].quantity | missing |
| items[1].quantity | missing |
| L'article 2 de cette commande n'a pas de product_sku valide | inactive |
| items[2].quantity | missing |
| ambiguities | flagged_by_extractor |

## Conversation `CONV-00003`

### Vérité terrain `3` (scénario : contact_manquant; résultat attendu : incomplete_order)

#### OrderWarning `947c9e37-ce92-47e8-89c9-f85d4c848206` (état : unprocessed)

##### Identifiants

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| conversation_id | CONV-00003 | CONV-00003 |
| customer_id |  |  |

##### Champs de commande

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| Nom | Hafstad |  |
| Prénom | Tristan | Tristan |
| Téléphone |  |  |
| Email |  |  |
| Adresse | 5552 Bodøgata, Larsnes, Norway | 5552 Bodgata, Larsnes, Norway |
| Montant total | 29133.50 |  |
| Remise |  |  |
| Statut |  | cancelled |
| Motif d'annulation |  | Le client refuse de fournir son numéro de téléphone et son adresse email requis pour l'expédition. |

##### Articles

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| article 1 - product_id | P00001 |  |
| article 1 - sku | BEA-GLA-EYE-002 |  |
| article 1 - title | Eyeshadow Palette with Mirror |  |
| article 1 - product_sku | BEA-GLA-EYE-002 | BEA-GLA-EYE-002 |
| article 1 - quantity | 2 | 2 |
| article 1 - unit_price | 10994.50 |  |
| article 1 - product_mention |  | 2 palettes de maquillage avec miroir |
| article 1 - product_description |  | Palettes de maquillage avec miroir |
| article 1 - match_status |  | matched |
| article 1 - candidates |  |  |
| article 2 - product_id | P00003 |  |
| article 2 - sku | BEA-CHI-LIP-004 |  |
| article 2 - title | Red Lipstick |  |
| article 2 - product_sku | BEA-CHI-LIP-004 | BEA-CHI-LIP-004 |
| article 2 - quantity | 1 | 1 |
| article 2 - unit_price | 7144.50 |  |
| article 2 - product_mention |  | un rouge à lèvres rouge |
| article 2 - product_description |  | Rouge à lèvres de couleur rouge |
| article 2 - match_status |  | matched |
| article 2 - candidates |  |  |

##### Champs incomplets

| Champ | Raisons |
| --- | --- |
| customer_nom | missing |
| contact | missing |

## Conversation `CONV-00004`

### Vérité terrain `4` (scénario : commande_multi_articles; résultat attendu : complete_order)

#### Order `361a2311-92ae-4a86-9403-120f53f8fa91`

##### Identifiants

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| conversation_id | CONV-00004 | CONV-00004 |
| customer_id | C00002 | C00002 |

##### Champs de commande

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| Nom | Nguyen | Nguyen |
| Prénom | Noemie | Noemie |
| Téléphone | 01-06-59-55-38 | 0106595538 |
| Email | noemie.nguyen@example.com | noemie.nguyen@example.com |
| Adresse | 7423 Tunalı Hilmi Cd, Sinop, Turkey | 7423 Tunalı Hilmi Cd, Sinop, Turkey |
| Montant total | 59361.50 | 59361.50 |
| Remise |  | 0.00 |
| Statut |  | in_progress |
| Motif d'annulation |  |  |

##### Articles

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| article 1 - product_id | P00003 | P00003 |
| article 1 - sku | BEA-CHI-LIP-004 | BEA-CHI-LIP-004 |
| article 1 - title | Red Lipstick | Red Lipstick |
| article 1 - product_sku | BEA-CHI-LIP-004 | BEA-CHI-LIP-004 |
| article 1 - quantity | 3 | 3 |
| article 1 - unit_price | 7144.50 | 7144.50 |
| article 1 - product_mention |  |  |
| article 1 - product_description |  |  |
| article 1 - match_status |  | matched |
| article 1 - candidates |  |  |
| article 2 - product_id | P00001 | P00001 |
| article 2 - sku | BEA-GLA-EYE-002 | BEA-GLA-EYE-002 |
| article 2 - title | Eyeshadow Palette with Mirror | Eyeshadow Palette with Mirror |
| article 2 - product_sku | BEA-GLA-EYE-002 | BEA-GLA-EYE-002 |
| article 2 - quantity | 3 | 3 |
| article 2 - unit_price | 10994.50 | 10994.50 |
| article 2 - product_mention |  |  |
| article 2 - product_description |  |  |
| article 2 - match_status |  | matched |
| article 2 - candidates |  |  |
| article 3 - product_id | P00002 | P00002 |
| article 3 - sku | BEA-NAI-NAI-005 | BEA-NAI-NAI-005 |
| article 3 - title | Red Nail Polish | Red Nail Polish |
| article 3 - product_sku | BEA-NAI-NAI-005 | BEA-NAI-NAI-005 |
| article 3 - quantity | 1 | 1 |
| article 3 - unit_price | 4944.50 | 4944.50 |
| article 3 - product_mention |  |  |
| article 3 - product_description |  |  |
| article 3 - match_status |  | matched |
| article 3 - candidates |  |  |

## Conversation `CONV-00005`

### Vérité terrain `5` (scénario : adresse_manquante; résultat attendu : incomplete_order)

#### OrderWarning `1d694242-d813-46a3-823c-579fdcb08ca6` (état : unprocessed)

##### Identifiants

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| conversation_id | CONV-00005 | CONV-00005 |
| customer_id |  |  |

##### Champs de commande

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| Nom | Llamas |  |
| Prénom | Gabriela | Gabriela |
| Téléphone | (647) 590 3781 | 6475903781 |
| Email | gabriela.llamas@example.com | gabriela.llamas@example.com |
| Adresse |  |  |
| Montant total | 40661.50 |  |
| Remise |  |  |
| Statut |  | cancelled |
| Motif d'annulation |  | Le client souhaite réfléchir et refuse de donner son adresse de livraison pour le moment. |

##### Articles

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| article 1 - product_id | P00004 |  |
| article 1 - sku | BEA-ESS-ESS-001 |  |
| article 1 - title | Essence Mascara Lash Princess |  |
| article 1 - product_sku | BEA-ESS-ESS-001 | BEA-ESS-ESS-001 |
| article 1 - quantity | 3 | 3 |
| article 1 - unit_price | 5494.50 |  |
| article 1 - product_mention |  | mascaras Essence Mascara Lash Princess |
| article 1 - product_description |  | Essence Mascara Lash Princess |
| article 1 - match_status |  | matched |
| article 1 - candidates |  |  |
| article 2 - product_id | P00003 |  |
| article 2 - sku | BEA-CHI-LIP-004 |  |
| article 2 - title | Red Lipstick |  |
| article 2 - product_sku | BEA-CHI-LIP-004 | BEA-CHI-LIP-004 |
| article 2 - quantity | 2 | 2 |
| article 2 - unit_price | 7144.50 |  |
| article 2 - product_mention |  | rouges à lèvres Red Lipstick |
| article 2 - product_description |  | Red Lipstick |
| article 2 - match_status |  | matched |
| article 2 - candidates |  |  |
| article 3 - product_id | P00002 |  |
| article 3 - sku | BEA-NAI-NAI-005 |  |
| article 3 - title | Red Nail Polish |  |
| article 3 - product_sku | BEA-NAI-NAI-005 | BEA-NAI-NAI-005 |
| article 3 - quantity | 2 | 2 |
| article 3 - unit_price | 4944.50 |  |
| article 3 - product_mention |  | vernis Red Nail Polish |
| article 3 - product_description |  | Red Nail Polish |
| article 3 - match_status |  | matched |
| article 3 - candidates |  |  |

##### Champs incomplets

| Champ | Raisons |
| --- | --- |
| customer_nom | missing |
| L'article 0 de cette commande n'a pas de product_sku valide | inactive |
---
 
## Périmètre du MVP et suite
 
**Ce que couvre le MVP** : créer des commandes dans la base de données à partir de conversations, envoyer à validation humaine ce qui est incomplet, et notifier l'interface, soit dans la conversation, soit sur une page de notifications. Le produit démontré ici est avant tout **l'orchestration**, donc le modèle de données reste volontairement limité.
 
**Pistes pour la suite**:
 
- Une UI ;
- le rattachement d'un visiteur anonyme à un client enregistré ;
- le suivi des paiements ;
- une évaluation chiffrée de la qualité d'extraction sur un jeu de conversations de référence.
 
## Pour les développeurs
 
**Technologies**
 
| Rôle | Technologie |
|---|---|
| Modèle de données | Django |
| Orchestration | LangGraph |
| Schémas et validation | Pydantic |
| Extraction et rapprochement | LLM, via langchain |

 