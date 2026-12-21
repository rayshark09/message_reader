Tu auras besoin de la compréhension de ces schémas pour répondre à la tache demandé, donc commence d'abord par les consulter (tous les chemins sont pris depuis la racine du projet):
1. OrderGroundTruth; dans "./message_reader/data_generator/schema/process.py";
2. ConversationGroundTruthModel; dans "./message_reader/data_generator/models.py";
3. ExtractedItem; dans "./message_reader/agent/schema/extraction.py"
4. OrderCandidate et ResolvedItem; dans "./message_reader/agent/schema/resolution.py";
5. ValidOrder et ValidOrderItem; dans "./message_reader/agent/schema/validation.py"
6. Order et OrderWarning; dans "./message_reader/agent/models.py";
7. Tu peux aussi la fonction triage dans "./message_reader/agent/tools/triage;

## Definition de la tache
### Contexte du projet
Le but du projet est la mise en place d'un workflow qui permet d'extraire des commandes à partir de conversatin utile pour des commerce qui recoive leurs commandes par app de  messagerie, c'est le workflow implementé par l'app l'agent. Dans l'optique d'avoir des données de test et de faire l'évaluation un autre workflow a été mis en place celui de l'app data_generator. Ce qu'il faut savoir:
- OrderGroundTruth: c'est la vérité terrain c'est à partir de ça quand génère les messages des conversations, utilisé dans le code, il contient ce que l'agent extracteur doit devoir générer lors de l'extraction;
- ConversationGroundTruth: On enregistre les informations OrderGroundTruth en base de données;
- OrderWarning: est crée si l'extraction contient des problèmes, pour comprendre les champs payload et missing regarde la fonction "_incomplete" dans "./message_reader/agent/tools/triage".
- Order c'est la commande créer avec succès.
### La tache à faire
- Créer une fonction ou deux fonctions dans le but est de générer un schema comparable à OrderGroundTruth ajouté de conversation_id et customer_id. Concretement, lire un orderWarning ou un Order et produire une sortie comparable avec OrderGroundTruth afin de pouvoir mesurer d'avoir visuelement la confiance de l'extraction. J'aimerai affiché sous forme de tableau, où j'afficherai cote à cote les champs directement exploitable, donc crée aussi des fonctions qui les prépare pour la visualisation cote à cote (pas besoin de html) prépare un truc comme un csv peut être ou même directement du markdown ce serait mieux mais un peu limite.
- Dans le cas ou l'on va extraire plusieurs conversations (l'ordre de 100), passer par le visuel pour estimer le pourcentage de reussite de l'extraction serait limite pas bon, proposer (pas de code) mais une demarche rigoureuse ainsi que les améliorations des modèles présent pour passer de extraction à score de réussite. Tu écrira la sortie dans à la racine dans "ameliorations.md". Moi je pensais à donner les sortie à un LLM avec reasonning afin de les classé, simple peut être couteux mais c'est bon.