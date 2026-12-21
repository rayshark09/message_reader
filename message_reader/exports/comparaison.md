# Rapport de comparaison vérité terrain / extraction

## Conversation `CONV-00001`

### Vérité terrain `1` (scénario : commande_multi_articles; résultat attendu : complete_order)

#### OrderWarning `a8d2bf98-2a2d-4201-a91a-b5ae8b53ae4d` (état : unprocessed)

##### Identifiants

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| conversation_id | CONV-00001 | CONV-00001 |
| customer_id |  |  |

##### Champs de commande

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| Nom | Padmanabha | Padmanabha |
| Prénom | Akshitha | Akshitha |
| Téléphone | 9778206587 | 9778206587 |
| Email | akshitha.padmanabha@example.com | akshitha.padmanabha@example.com |
| Adresse | 4838 Old Jail Rd, Dehri, India | 4838 Old Jail Rd, Dehri, India |
| Montant total | 16489.00 |  |
| Remise |  |  |
| Statut |  | in_progress |
| Motif d'annulation |  |  |

##### Articles

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| article 1 - product_id | P00004 |  |
| article 1 - sku | BEA-VEL-POW-003 |  |
| article 1 - title | Powder Canister |  |
| article 1 - product_sku | BEA-VEL-POW-003 |  |
| article 1 - quantity | 2 | 2 |
| article 1 - unit_price | 8244.50 |  |
| article 1 - product_mention |  | Powder Canister |
| article 1 - product_description |  | Powder Canister de beauté au prix unitaire de 8244.50. |
| article 1 - match_status |  | not_found |
| article 1 - candidates |  |  |

##### Champs incomplets

| Champ | Raisons |
| --- | --- |
| L'article 0 de cette commande n'a pas de product_sku valide | not_found |

## Conversation `CONV-00002`

### Vérité terrain `4` (scénario : quantite_a_confirmer; résultat attendu : incomplete_order)

#### OrderWarning `6c009657-abc6-4a19-a115-c3ca03f6b658` (état : unprocessed)

##### Identifiants

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| conversation_id | CONV-00002 | CONV-00002 |
| customer_id |  |  |

##### Champs de commande

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| Nom | Mendonsa |  |
| Prénom | Ravi | Ravi |
| Téléphone | 7843221738 | 7843221738 |
| Email | ravi.mendonsa@example.com | ravi.mendonsa@example.com |
| Adresse | 9006 Shanmugham Rd, Aligarh, India | 9006 Shanmugham Rd, Aligarh, India |
| Montant total |  |  |
| Remise |  |  |
| Statut |  | in_progress |
| Motif d'annulation |  |  |

##### Articles

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| article 1 - product_id | P00001 |  |
| article 1 - sku | BEA-NAI-NAI-005 |  |
| article 1 - title | Red Nail Polish |  |
| article 1 - product_sku | BEA-NAI-NAI-005 | BEA-NAI-NAI-005 |
| article 1 - quantity |  |  |
| article 1 - unit_price | 4944.50 |  |
| article 1 - product_mention |  | Red Nail Polish (BEA-NAI-NAI-005) |
| article 1 - product_description |  | Red Nail Polish. |
| article 1 - match_status |  | matched |
| article 1 - candidates |  |  |
| article 2 - product_id | P00002 |  |
| article 2 - sku | BEA-ESS-ESS-001 |  |
| article 2 - title | Essence Mascara Lash Princess |  |
| article 2 - product_sku | BEA-ESS-ESS-001 | BEA-ESS-ESS-001 |
| article 2 - quantity |  |  |
| article 2 - unit_price | 5494.50 |  |
| article 2 - product_mention |  | Essence Mascara Lash Princess (BEA-ESS-ESS-001) |
| article 2 - product_description |  | Essence Mascara Lash Princess. |
| article 2 - match_status |  | matched |
| article 2 - candidates |  |  |
| article 3 - product_id | P00004 |  |
| article 3 - sku | BEA-VEL-POW-003 |  |
| article 3 - title | Powder Canister |  |
| article 3 - product_sku | BEA-VEL-POW-003 |  |
| article 3 - quantity |  |  |
| article 3 - unit_price | 8244.50 |  |
| article 3 - product_mention |  | Powder Canister (BEA-VEL-POW-003) |
| article 3 - product_description |  | Powder Canister. |
| article 3 - match_status |  | not_found |
| article 3 - candidates |  |  |

##### Champs incomplets

| Champ | Raisons |
| --- | --- |
| customer_nom | missing |
| items[0].quantity | missing |
| items[1].quantity | missing |
| L'article 2 de cette commande n'a pas de product_sku valide | not_found |
| items[2].quantity | missing |
| ambiguities | flagged_by_extractor |

## Conversation `CONV-00003`

### Vérité terrain `2` (scénario : contact_manquant; résultat attendu : incomplete_order)

#### OrderWarning `601aab51-fe3d-4029-9036-53d25279e0f0` (état : unprocessed)

##### Identifiants

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| conversation_id | CONV-00003 | CONV-00003 |
| customer_id |  |  |

##### Champs de commande

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| Nom | Bräuer | Bräuer |
| Prénom | Bianca | Bianca |
| Téléphone |  |  |
| Email |  |  |
| Adresse | 6169 Uhlandstraße, Straelen, Germany | 6169 Uhlandstraße, Straelen, Germany |
| Montant total | 20883.50 |  |
| Remise |  |  |
| Statut |  | cancelled |
| Motif d'annulation |  | Le client refuse de fournir un moyen de contact (email ou téléphone) pour des raisons de confidentialité, ce qui empêche de finaliser la commande. |

##### Articles

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| article 1 - product_id | P00001 |  |
| article 1 - sku | BEA-NAI-NAI-005 |  |
| article 1 - title | Red Nail Polish |  |
| article 1 - product_sku | BEA-NAI-NAI-005 | BEA-NAI-NAI-005 |
| article 1 - quantity | 2 | 2 |
| article 1 - unit_price | 4944.50 |  |
| article 1 - product_mention |  | Red Nail Polish |
| article 1 - product_description |  | 2 flacons de vernis à ongles rouge. |
| article 1 - match_status |  | matched |
| article 1 - candidates |  |  |
| article 2 - product_id | P00003 |  |
| article 2 - sku | BEA-GLA-EYE-002 |  |
| article 2 - title | Eyeshadow Palette with Mirror |  |
| article 2 - product_sku | BEA-GLA-EYE-002 | BEA-GLA-EYE-002 |
| article 2 - quantity | 1 | 1 |
| article 2 - unit_price | 10994.50 |  |
| article 2 - product_mention |  | Eyeshadow Palette with Mirror |
| article 2 - product_description |  | 1 palette de fards à paupières avec miroir. |
| article 2 - match_status |  | matched |
| article 2 - candidates |  |  |

##### Champs incomplets

| Champ | Raisons |
| --- | --- |
| contact | missing |

## Conversation `CONV-00004`

### Vérité terrain `3` (scénario : commande_multi_articles; résultat attendu : complete_order)

#### OrderWarning `8e7ff149-e460-4899-abea-7d1f074772cf` (état : unprocessed)

##### Identifiants

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| conversation_id | CONV-00004 | CONV-00004 |
| customer_id | C00002 | C00002 |

##### Champs de commande

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| Nom | Peters | Peters |
| Prénom | Lily | Lily |
| Téléphone | 016973 33264 | 01697333264 |
| Email | lily.peters@example.com | lily.peters@example.com |
| Adresse | 2665 Bulvar Prosviti, Miusinsk, Ukraine | 2665 Bulvar Prosviti, Miusinsk, Ukraine |
| Montant total | 59911.50 |  |
| Remise |  |  |
| Statut |  | in_progress |
| Motif d'annulation |  |  |

##### Articles

| Champ | Vérité terrain | Extraction |
| --- | --- | --- |
| article 1 - product_id | P00005 |  |
| article 1 - sku | BEA-CHI-LIP-004 |  |
| article 1 - title | Red Lipstick |  |
| article 1 - product_sku | BEA-CHI-LIP-004 |  |
| article 1 - quantity | 3 | 3 |
| article 1 - unit_price | 7144.50 |  |
| article 1 - product_mention |  | Red Lipstick |
| article 1 - product_description |  | Rouge à lèvres Red Lipstick au prix de 7144.50 l'unité. |
| article 1 - match_status |  | not_found |
| article 1 - candidates |  |  |
| article 2 - product_id | P00002 |  |
| article 2 - sku | BEA-ESS-ESS-001 |  |
| article 2 - title | Essence Mascara Lash Princess |  |
| article 2 - product_sku | BEA-ESS-ESS-001 | BEA-ESS-ESS-001 |
| article 2 - quantity | 1 | 1 |
| article 2 - unit_price | 5494.50 |  |
| article 2 - product_mention |  | Essence Mascara Lash Princess |
| article 2 - product_description |  | Mascara Essence Mascara Lash Princess au prix de 5494.50. |
| article 2 - match_status |  | matched |
| article 2 - candidates |  |  |
| article 3 - product_id | P00003 |  |
| article 3 - sku | BEA-GLA-EYE-002 |  |
| article 3 - title | Eyeshadow Palette with Mirror |  |
| article 3 - product_sku | BEA-GLA-EYE-002 | BEA-GLA-EYE-002 |
| article 3 - quantity | 3 | 3 |
| article 3 - unit_price | 10994.50 |  |
| article 3 - product_mention |  | Eyeshadow Palette with Mirror |
| article 3 - product_description |  | Palette de fards à paupières Eyeshadow Palette with Mirror au prix de 10994.50 l'unité. |
| article 3 - match_status |  | matched |
| article 3 - candidates |  |  |

##### Champs incomplets

| Champ | Raisons |
| --- | --- |
| L'article 0 de cette commande n'a pas de product_sku valide | not_found |
