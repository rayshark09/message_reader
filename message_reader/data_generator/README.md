# Génération de données de test

L’application `data_generator` prépare des données de démonstration pour la
messagerie de **message_reader**. Elle permet de tester le projet avec des
personnes, un catalogue, des conversations et des messages qui forment un
ensemble cohérent.

## Présentation

Un traitement complet suit ces grandes étapes :

```text
personnes → identités → catalogue → conversations → messages → exports
```

![Vue d’ensemble du traitement de génération des données](../exports/data_generator_graph.png)

Le traitement complet peut être lancé pour plusieurs conversations.

## Génération des messages et vérité attendue

Pour chaque conversation, `generate_conversation_ground_truth` prépare une
**conversation ground truth** : une fiche qui décrit le résultat attendu, le
scénario et, si nécessaire, les informations de commande comme les produits,
les quantités et les coordonnées. Par exemple, elle permet de savoir si la
conversation doit représenter une commande complète, une commande incomplète
ou une demande sans commande.

Cette fiche sert de référence pour vérifier la fiabilité de l’extraction
effectuée ensuite par l’application `agent`. En comparant ce que l’agent a
extrait avec les informations attendues, on peut repérer les champs ou les
produits qu’il a correctement identifiés, ceux qu’il a manqués et les erreurs
éventuelles.

À partir de ce scénario, le générateur fait produire les messages de la
conversation, vérifie qu’ils correspondent aux informations prévues, puis les
enregistre. Le graphe ci-dessous montre ces étapes.

![Étapes de génération d’une conversation](../exports/conversation_graph.png)

## Les données générées

Le générateur peut préparer :

- des visiteurs, des clients et des employés ;
- les identités utilisées comme expéditeurs des messages ;
- un catalogue de produits ;
- des conversations rattachées aux personnes créées ;
- des messages correspondant au scénario de chaque conversation.

Des services en ligne peuvent fournir des profils et des produits. Si ces
services ne sont pas disponibles, le générateur peut utiliser des données de
remplacement pour continuer la préparation des données.

## Organisation du code

- **`schema/`** décrit les données échangées pendant le traitement et les
  informations attendues pour les conversations et les messages.
- **`utils/`** regroupe la création, la vérification, l’enregistrement, le
  nettoyage et l’export des données.
- **`workflow/`** présente un exemple de lancement du traitement complet.
- **`tests/`** vérifie les principales étapes, les cas d’erreur, les données de
  remplacement et les fichiers exportés.

## Résultats

Les données sont enregistrées dans la base du projet et exportées dans le
dossier choisi pour le lancement. Les exports comprennent, selon les données
créées, des fichiers CSV pour les personnes, les identités, les produits, les
conversations et les messages, ainsi qu’un fichier `ground_truths.json` avec
les informations attendues.

Les traitements gardent une trace des données créées pendant leur exécution.
Cela permet, en cas de problème, de limiter le nettoyage aux données de ce
lancement et de préserver les données déjà présentes.

Une partie du résultat peut également être consultée dans l’interface
d’administration :

![Exemple de conversations générées dans l’interface d’administration](../exports/admin_message.png)

*Exemple de conversations générées et affichées dans l’administration du projet.*