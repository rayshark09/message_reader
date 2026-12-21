# Méthode d'évaluation de l'extraction

Cette démarche vise à comparer une extraction automatique à une vérité terrain avant l'enregistrement, puis à mesurer les améliorations du workflow. Elle ne suppose pas l'intervention d'un LLM pour attribuer un score humain à chaque cas.

## 1. Construire un jeu de référence stable

- Conserver les 100 conversations synthétiques couvertes par les scénarios existants.
- Conserver séparément la vérité terrain, les messages, les résultats d'extraction et le résultat de tri.
- Figer une version du catalogue utilisée pour chaque run afin que les prix et SKU restent reproductibles.
- Utiliser un identifiant de run pour distinguer les expériences de prompts et de modèles.
- Conserver chaque sortie brute, même lorsqu'elle échoue au parsing ou au tri.

## 2. Comparer les champs selon leur nature

Établir des critères déterministes pour chaque champ :

| Domaine | Comparaison |
|---|---|
| Identité | égalité normalisée du nom, prénom, téléphone, email et adresse |
| Articles | comparaison du SKU résolu, puis de la mention, description, quantité et statut de résolution |
| Ligne inconnue | conserver la ligne dans le résultat afin de comparer sa mention ou description |
| Montants | calcul serveur à partir du catalogue et du produit résolu |
| Statut | égalité exacte entre `in_progress`, `cancelled` et motif d'annulation |
| Décision | comparer le résultat attendu entre commande complète, avertissement incomplet et absence de commande |

Les différences textuelles doivent être normalisées pour les espaces, la casse et la ponctuation, sans supprimer les informations utiles à une revue humaine.

## 3. Produire des sorties exploitables

- Générer une vue Markdown ligne par ligne avec la vérité terrain à gauche et l'extraction à droite.
- Ajouter dans les lignes d'avertissement les champs manquants et leurs raisons.
- Conserver les lignes non résolues ou ambiguës avec `match_status`, candidats, mention et description.
- Exporter aussi les données structurées en JSON ou CSV pour les traitements automatiques.

## 4. Mesurer les résultats

Le score global ne doit pas masquer les erreurs. Publier séparément :

- taux de décisions correctes : complète, incomplète ou aucune commande ;
- rappel et précision des produits résolus ;
- taux de correspondance exacte des quantités ;
- taux d'identités exactes ;
- taux d'adresses exactes ;
- taux d'avertissements dont tous les champs manquants sont correctement expliqués ;
- taux de faux produits résolus avec une confiance élevée ;
- taux de doublons ou produits inconnus détectés ;
- taux d'annulations correctement identifiées.

Pour plusieurs conversations, calculer les proportions avec leur effectif et un intervalle de confiance. Ajouter une ventilation par scénario, par langue d'expression et par nombre de lignes afin d'identifier les lacunes.

## 5. Ajouter une automatisation progressive

Commencer avec des règles déterministes pour les champs structurés. Les règles peuvent automatiser les égalités exactes, les SKU, les quantités, les montants calculés et les décisions de tri. Elles ne doivent pas être utilisées seules pour juger des formulations sémantiquement proches.

Ensuite, créer un échantillon humain représentatif par strates de scénario. Pour chaque cas, demander à plusieurs évaluateurs de comparer les champs sans exposer le score automatique. Mesurer l'accord inter-évaluateurs avec Kappa de Cohen pour les décisions binaires et Kappa pondéré ou accord par classe pour les cas plus détaillés.

Seulement après cette calibration peut-on introduire un arbitrage automatisé pour les cas ambigus. Un LLM peut être utilisé en second avis sur des cas non tranchés, avec preuve des champs utilisés et statut incertain. Il ne doit jamais devenir la seule source de vérité.

## 6. Améliorer les modèles par étape

- Instrumenter chaque étape avec modèle, durée, nombre de tentatives et échec.
- Mesurer séparément extraction, résolution, tri et écriture.
- Modifier d'abord les prompts les plus faibles observés dans les erreurs regroupées.
- Ajouter des exemples au prompt pour les défauts récurrents, pas seulement le meilleur exemple global.
- Renforcer la résolution par produit avec une recherche hybride mention/SKU/description.
- Retourner les ambiguïtés avec leurs candidats au lieu de choisir arbitrairement.
- Conserver les champs manquants et leurs raisons dans le pipeline.
- Comparer les versions sur le même jeu gelé.
- Ne retenir une nouvelle version que si elle améliore les métriques globales sans dégrader les scénarios critiques.

## 7. Critères d'acceptation

La version est acceptable lorsqu'elle atteint les seuils fixés sur un jeu de test gelé, conserve une trace reproductible de chaque décision et ne dégrade aucune classe de scénario au-delà de la marge définie. Les seuils doivent être approuvés avant les changements de modèle, afin d'éviter d'ajuster les critères après avoir vu les résultats.
