# Allemagne · Usines de blindés et caoutchouc en 1940

**DERIVED** La priorité est de répartir le caoutchouc entre les pièces nécessaires à une division complète. Le 1er octobre, les usines de StuG sont déjà les dernières servies. En enlever uniquement à cette ligne réduit le déficit affiché sans lui livrer de caoutchouc.

| Périmètre | Contrôle |
|---|---|
| **MEASURED** Campagne locale | Allemagne, `2a7e7bc0-de83-4f8c-81fd-59e5ed9d117d`, HOI4 1.20.2.1.0f3f (5ad6), world-ablaze-beta. [Contexte et modèles](ger-barbarossa-armor.md). Lecture du dépôt au 4dad643439, avec réordonnancement local des silos postérieur à la campagne. |
| **MEASURED** Autre campagne | Le propriétaire a confirmé que la courbe fournie provient d'une autre partie avec le même code. Elle montre également un creux en 1940 et un surplus ultérieur. Les tableaux ci-dessous utilisent uniquement les sauvegardes locales. |
| **DERIVED** Vérifications | [56 bilans mensuels](caoutchouc-mensuel.csv) de janvier 1940 à août 1944. Production + transferts + importations − quantité réservée à l’exportation = disponible, sans résidu. [945 lignes militaires à 27 dates](caoutchouc-usines.csv) regroupées par famille. Les sommes des demandes et livraisons correspondent aux bilans aux 27 dates. Les usines demandées ne sont pas toutes affectées. |

## Qui consomme en octobre ?

| **DERIVED** Familles d'après les [lignes du 1er octobre](caoutchouc-octobre.csv) | Usines actives | Usines demandées | Caoutchouc demandé | Reçu |
|---|---:|---:|---:|---:|
| Matériel terrestre sans caoutchouc | 31 | 32 | 0 | 0 |
| Camions et mécanisés | 31 | 31 | 31 | 31 |
| Avions | 145 | 150 | 145 | 145 |
| Autres blindés | 15 | 15 | 15 | 15 |
| Chars moyens | 80 | 80 | 80 | 73 |
| Flakpanzer, antiaériens chenillés | 75 | 97 | 75 | 0 |
| StuG, canons d’assaut | 156 | 282 | 156 | 0 |
| Total | 533 | 687 | 502 | 264 |

| Observation | Conséquence |
|---|---|
| **MEASURED** Capture du propriétaire | 62 usines terrestres, 327 blindées et 145 aéronautiques. **DERIVED** Au premier du mois, les lignes donnent 62, 326 et 145. Écart d'une usine, à conserver entre les deux relevés. |
| **DERIVED** Ordre de livraison | Les lignes 1 à 23 demandent 346 pour 264 disponibles. Il manque 7 aux chars moyens et 75 aux Flakpanzer avant le premier StuG. Les lignes 24 à 26 demandent 156 de plus. La totalité des 238 unités manquantes concerne les blindés. |
| **DERIVED** Test comptable | À ordre et offre identiques, retirer 100 usines de StuG laisse 346 demandés en amont et zéro pour les 56 restantes. Retirer 100 demandes en amont, par exemple 20 camions/mécanisés, 25 chars moyens et 55 Flakpanzer, laisse 246 à servir avant les StuG, donc 18 pour eux. Dans les deux cas le solde vaut −138 si les usines déplacées ne consomment plus de caoutchouc. Il s’agit d'une comparaison, pas d'un quota conseillé. |
| **MEASURED** Autre pièce manquante | [Relevé de dotation](ger-barbarossa-armor.md) du 1er octobre, 144 StuG et 80 Flakpanzer manquent aux unités déployées. Stock libre de 510 chars moyens, 0 StuG et 0 Flakpanzer. **DERIVED** Supprimer la production de Flakpanzer déplacerait le manque. La ligne Flakpanzer affiche encore environ 0,71 unité par jour malgré zéro caoutchouc livré. |
| **DERIVED** Contrôle positif | En novembre, 225 usines de StuG reçoivent 13 unités de caoutchouc et produisent environ 2,62 par jour. En décembre, 257 en reçoivent 54 et produisent 8,22 par jour. En février 1941, 164 usines en produisent 21,6 par jour. La disponibilité des ressources et le rendement changent aussi. Ces comparaisons ne mesurent pas l'effet isolé d'une usine de plus. |

## Le creux et la reprise ont des causes différentes

| **DERIVED** Variation entre premiers du mois | Disponible | Demande | Solde | Lecture |
|---|---:|---:|---:|---|
| Juil. → oct. 1940 | +14 | +250 | −236 | 117 usines actives supplémentaires et 133 de moins sur les matériels sans caoutchouc. Les blindés passent de 68 à 326, l'aviation de 112 à 145, les camions et mécanisés de 72 à 31. |
| Oct. 1940 → mai 1941 | +251 | +13 | +238 | Le déficit disparaît grâce à l'offre. Les raffineries passent de 25 à 44 et une technologie est achevée fin janvier. |
| Mai → oct. 1941 | +52 | −217 | +269 | 81 % du gain vient de la baisse de demande. Les blindés passent de 334 à 131, l'aviation de 165 à 110 et les véhicules de 16 à 57. |
| Oct. 1941 → déc. 1942 | +111 | +364 | −253 | 678 disponibles et 662 demandés en décembre. Cette partie n'a plus que 16 de marge, même avec 63 raffineries. |

| Recherche | Constat |
|---|---|
| **MEASURED** Bonus de deux ans | [Priorité nationale](../../common/national_focus/germany.txt#L1470) donnant trois utilisations pour le caoutchouc, indépendantes du pétrole. Deux encore disponibles en octobre 1940. [Le pays est admissible](../../common/scripted_triggers/WA_AI_CONFIG.txt#L1080). [La technologie de 1943](../../common/technologies/industry.txt#L6110) ajoute 2 par raffinerie avant modificateurs. Son poids de 5 est ramené à zéro avant le 1er janvier 1941, même avec ce bonus. |
| **MEASURED** Sauvegardes de janvier et février | Recherche absente au 1er janvier à 2 h, achevée le 31 janvier à 1 h, une utilisation restante en février. **DERIVED** Augmenter son poids sans toucher à la date ne résout rien en octobre. Même acquise à cette date, elle ajouterait 50 unités brutes sur 25 raffineries, avant rendement et exportations. |

## Option à tester

| Étape | Justification et risque |
|---|---|
| **MEASURED** Détection | Le [compteur de pénurie](../../common/scripted_effects/WA_AI_misc_effects.txt#L292) vaut 3 d'août 1940 à février 1941, puis 2 en mars et 0 en avril. Il vaut aussi 3 en juin 1940 avec seulement −16. Le [compteur de besoin](../../common/scripted_effects/WA_AI_misc_effects.txt#L504) atteint 3 même avec des importations suffisantes. [Contrôle](../../events/WA_AI_misc.txt#L119) tous les deux jours en moyenne. |
| **ASSUMED** Réponse temporaire | Tester une réduction des priorités des matériels déjà couverts quand la pénurie persiste et qu'une pièce manque au front. Distinguer une pénurie sévère d'une petite fluctuation par sa part dans la demande. Rétablir les poids progressivement après reprise. Utiliser les stocks, les besoins du modèle et les renforts de chaque pays, y compris sans conquêtes historiques. |
| **MEASURED** Leviers | [Poids commun des blindés +100](../../common/ai_strategy/WA_AI_PRODUCTION_DEFAULT_tanks.txt#L384) et [complément allemand +35](../../common/ai_strategy/WA_AI_PRODUCTION_COUNTRY_GER.txt#L20). La documentation installée `common/ai_strategy/_documentation.md:487–505` décrit une modification de la demande d'usines. **DERIVED** Cela ne fixe ni le rang ni les usines effectivement servies. Éviter la baisse permanente de toutes les variantes, [déjà observées en pénurie sur d'autres campagnes](../../WORK.md#L2934). |
| **DERIVED** Débouchés | D'après les stocks libres, le soutien passe de 1 523 en juillet à 37 028 en août, dont 34 470 de fabrication française. Le mécanisme d'acquisition précis reste inconnu. En octobre, 87 248 fusils, 36 910 équipements de soutien et 30 936 camions sont libres. Les lignes terrestres sans caoutchouc ne demandent qu'une usine de plus. Il n'y a pas 100 commandes utiles en attente dans cette catégorie. |
| **DERIVED** Garde-fous | La [DCA lourde](../../common/units/equipment/heavy_anti_air_GENERATED.txt#L672) manque de 3 usines sur 3 en décembre. Le [soutien](../../common/units/equipment/support.txt#L32) manque de 105 sur 105 en juin 1941. Préserver la capacité de ces lignes avant épuisement, sous contrôle des besoins. La marge d'aluminium d'octobre n'est que de 19, et la DCA demande du tungstène. Surveiller les pénuries déplacées, le rendement perdu lors des réaffectations et les livraisons de chars moyens en 1941. |
| **ASSUMED** Vérification en jeu | Depuis la sauvegarde de juillet 1940, deux témoins inchangés et deux essais de modulation seule, mêmes dates et version. À chaque premier du mois jusqu'en juin 1941, comparer caoutchouc reçu par ligne, production, manques au front et en formation, divisions lancées puis déployées, DCA, soutien et aviation. Une baisse du déficit sans livraison plus précoce aux deux variantes ne valide pas la piste. Tester séparément l'ordre des constructions sur départ 1936. |
