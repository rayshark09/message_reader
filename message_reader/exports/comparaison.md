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
