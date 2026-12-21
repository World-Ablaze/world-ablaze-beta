# Options et risques de régression — Blocage du recrutement en guerre (`ger-armor-training`)

**DERIVED** Le blocage allemand de mai à août 1941 provient d'une **zone morte structurelle entre 10 % et 20 % des effectifs déployés** : sous 20 %, le moteur gèle le recrutement (`DEPLOYED_UNIT_MANPOWER_RATIO_TO_BUFFER_WARTIME` = 0,20, réserve d'hommes imposée en guerre) ; au-dessus de 10 % (et ≥ 250 000), l'IA des lois de conscription WA (`wa_ai_law.pool.army_share` = 0,10, seuil de passage à la loi supérieure) refuse de monter de loi.

**DERIVED** Réduire cette réserve moteur à **0,10** supprime la zone morte mais crée un risque de second ordre mesurable sur 1941–1944 : sans écart entre l'arrêt du recrutement (10 %) et le seuil de loi (10 %), le recrutement seul peut drainer le pool jusqu'à déclencher plus tôt des lois industriellement très coûteuses (`service_by_requirement` −30 % IC, `all_adults_serve` −50 % IC).

## 1. Consommateurs moteur et constantes en jeu

| Élément | Valeur actuelle | Source | Rôle exact |
|---|---:|---|---|
| **MEASURED** `DEPLOYED_UNIT_MANPOWER_RATIO_TO_BUFFER_WARTIME` | 0,20 | Vanilla `common/defines/00_defines.lua:3114` (non surchargé dans [05_defines.lua](../../common/defines/05_defines.lua#L1469)) | Part des effectifs déployés réservée pour les renforts en guerre. |
| **MEASURED** `MAX_AVAILABLE_MANPOWER_RATIO_TO_BUFFER_WARTIME` | 0,40 | [05_defines.lua](../../common/defines/05_defines.lua#L1469) | Part du pool libre réservée en guerre. Le moteur retient `max(0,20 × déployé, 0,40 × libre)`. |
| **MEASURED** Consommateur moteur 1 — Recrutement | `FUN_14139a1d0` → `FUN_1413aba30` | Décompilation locale 1.20.2.1 (`14139a1d0.c`, `1413aba30.c:273-361`) | Bloque toute nouvelle file dès que `solde ≤ coût moyen d'une division`, et annule des files en cours si `solde < −2 × coût moyen`. |
| **MEASURED** Consommateur moteur 2 — Conversion terrain | `FUN_14139a1d0` → `FUN_1413995a0` / `FUN_1413af780` | Décompilation locale 1.20.2.1 (`1413995a0.c:36`, `1413fffb0.c:18` `CSetArmyTemplateCommand`) | Bloque les passages à un modèle de division plus coûteux en hommes si le surcoût dépasse le solde après réserve. |
| **MEASURED** Consommateur moteur 3 — Refonte navale | Lecture directe dans `FUN_1413a9020` | Décompilation locale 1.20.2.1 (`1413a9020.c:113-138`, `1413e64c0.c:21` `CNavyDetachShipsAndRefitCommand`) | Vérifie le solde avant d'envoyer un navire en refonte. Particularité moteur : le test `cVar4 == 0` y est inversé (les valeurs *wartime* servent en paix). |
| **MEASURED** Seuil de loi de conscription WA | `max(250 000, 0,10 × armée déployée)` | [wa_ai_law.txt](../../common/script_constants/wa_ai_law.txt#L23-L24), [WA_AI_law_effects.txt](../../common/scripted_effects/WA_AI_law_effects.txt#L80-L89) | Décision propriétaire 2026-09-08 ([WORK.md](../../WORK.md#L2219-L2220)) : l'IA ne monte de loi qu'en dessous de ce plancher (`WA_AI_LAW_is_pool_short`). |
| **MEASURED** Coût industriel des lois WA | −15 % / −30 % / −50 % / −75 % IC | [_manpower.txt](../../common/ideas/_manpower.txt#L845-L852), [L1134-L1141](../../common/ideas/_manpower.txt#L1134-L1141), [L1407-L1414](../../common/ideas/_manpower.txt#L1407-L1414), [L1680-L1687](../../common/ideas/_manpower.txt#L1680-L1687) | `extensive` (−15 % IC, +12 % temps d'entraînement) → `service_by_requirement` (−30 %, +24 %) → `all_adults_serve` (−50 %, +40 %) → `scraping_the_barrel` (−75 %, +60 %). |
| **MEASURED** Débarquement scripté en Crète | 12 divisions (8 inf. + 4 paras) | [WA_AI_invasions.txt](../../events/WA_AI_invasions.txt#L666-L689), [WA_AI_DIVISION_CREATOR_effects.txt](../../common/scripted_effects/WA_AI_DIVISION_CREATOR_effects.txt#L2639) | Prélève 206 800 hommes en mai 1941 et ajoute autant aux effectifs déployés (impact total −248 160 sur le solde recrutable à 20 %). |

## 2. Mesure multi-pays sur la campagne `a7caf9b2` (1941–1944)

### A. Effet des seuils sur les pays en guerre en 1941 (`.cache/ger-armor-training/compare.csv`)

Seuls les cas où le ratio `libre / déployé` descend sous 25 % sont touchés par une baisse de `DEPLOYED_UNIT_MANPOWER_RATIO_TO_BUFFER_WARTIME` : au-dessus de 25 %, le plafond `MAX_AVAILABLE_MANPOWER_RATIO_TO_BUFFER_WARTIME = 0,40` domine et reste inchangé.

| Date | Pays | **DERIVED** Libre | **MEASURED** Déployé | **DERIVED** Libre/Dépl. | **MEASURED** Act./Obj. (File) | **DERIVED** Solde @20 % | **DERIVED** Solde @15 % | **DERIVED** Solde @12 % | **DERIVED** Solde @10 % | Zone morte 10–20 % ? |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1941.5 | GER | 479 051 | 2 591 568 | 18,5 % | 155 / 152 (12) | −39 262 | +90 316 | +168 063 | +219 895 | Oui |
| 1941.6 | GER | 357 630 | 2 823 300 | 12,7 % | 169 / 150 (3) | −207 030 | −65 865 | +18 834 | +75 300 | Oui |
| 1941.6 | ENG | 217 807 | 1 041 912 | 20,9 % | 62 / 91 (5) | +9 425 | +61 521 | +92 778 | +113 616 | Limite (sous plancher 250k) |
| 1941.7 | GER | 360 612 | 2 800 560 | 12,9 % | 168 / 169 (0) | −199 500 | −59 472 | +24 545 | +80 556 | Oui |
| 1941.7 | SOV | 810 889 | 7 090 946 | 11,4 % | 417 / 399 (26) | −607 300 | −252 752 | −40 024 | +101 795 | Oui |
| 1941.8 | GER | 446 749 | 2 827 150 | 15,8 % | 171 / 187 (0) | −118 681 | +22 677 | +107 491 | +164 034 | Oui |
| 1941.9 | GER | 563 196 | 2 821 126 | 20,0 % | 172 / 202 (6) | −1 029 | +140 028 | +224 661 | +281 084 | Oui |
| 1941.9 | CAN | 17 669 | 129 300 | 13,7 % | 8 / 28 (2) | −8 191 | −1 726 | +2 153 | +4 739 | Non (plancher 250k) |
| 1941.12 | SOV | 719 255 | 7 213 602 | 10,0 % | 441 / 431 (2) | −723 465 | −362 785 | −146 377 | −2 105 | Non (au plancher 10 %) |

**MEASURED** Pays non affectés par le passage 20 % → 10 % sur ces mois (ratio libre/déployé > 25 %, plafond 40 % dominant) : ITA (93–116 %), JAP (156–184 %), FRA (149–156 %), HUN (82–115 %), ROM (37–74 %), ENG à partir de juillet (41–106 %), USA (en paix).

### B. Comportement en milieu et fin de guerre (sauvegardes `1941.6` à `1944.6`, campagne `a7caf9b2`)

| Date | Pays | **MEASURED** Loi active | **DERIVED** Libre | **MEASURED** Déployé | **DERIVED** Libre/Dépl. | **MEASURED** Act./Obj. | **MEASURED** `wa_ai_law_pool_floor` | **DERIVED** Solde @20 % | **DERIVED** Solde @12 % | **DERIVED** Solde @10 % |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1941.6 | GER | `extensive_conscription` | 357 630 | 2 823 300 | 12,7 % | 169 / 150 | 281 730 | −207 030 | +18 834 | +75 300 |
| 1941.12 | GER | `service_by_requirement` | 639 403 | 2 967 175 | 21,5 % | 179 / 237 | 295 219 | +45 968 | +283 342 | +342 686 |
| 1942.6 | GER | `service_by_requirement` | 772 534 | 3 699 952 | 20,9 % | 220 / 261 | 368 927 | +32 544 | +328 540 | +402 539 |
| 1942.6 | JAP | `service_by_requirement` | 438 399 | 3 738 778 | 11,7 % | 251 / 182 | 374 311 | −309 356 | −10 254 | +64 522 |
| 1942.12 | GER | `all_adults_serve` | 817 893 | 3 967 853 | 20,6 % | 237 / 267 | 394 261 | +24 323 | +341 751 | +421 108 |
| 1943.6 | GER | `all_adults_serve` | 2 045 684 | 4 698 607 | 43,5 % | 283 / 289 | 471 855 | +1 105 963 | +1 227 411 | +1 227 411 |
| 1944.6 | GER | `scraping_the_barrel` | 570 635 | 5 182 111 | 11,0 % | 311 / 326 | 519 289 | −465 787 | −51 218 | +52 424 |
| 1944.6 | SOV | `all_adults_serve` | 817 856 | 7 498 116 | 10,9 % | 466 / 387 | 755 218 | −681 767 | −81 917 | +68 045 |
| 1944.6 | USA | `extensive_conscription` | 496 142 | 2 765 338 | 17,9 % | 174 / 171 | 276 723 | −56 925 | +164 302 | +219 609 |

**DERIVED** Point critique révélé par `1941.12`, `1942.6` et `1942.12` : GER plafonne volontairement à **20,6 %–21,5 %** alors qu'il veut 30 à 58 divisions de plus. La réserve de 20 % joue le rôle de **butée anti-escalade** : elle arrête le recrutement ~350–420k hommes *au-dessus* de `wa_ai_law_pool_floor` (10 %). Si cette butée tombe à 10 %, GER recrute directement jusqu'au seuil de la loi suivante (`all_adults_serve` −50 % IC, puis `scraping_the_barrel` −75 % IC).

## 3. Matrice comparative des options

| Option | Mécanisme modifié | Gains estimés (**DERIVED** sur juin 1941 / campagne) | Risques de régression | Conformité philosophie IA WA |
|---|---|---|---|---|
| **0. Statu quo** | Aucun | Garde 20 % de réserve de renforts et 10 pts de marge avant l'escalade des lois. | **MEASURED/DERIVED** Zone morte 10 %–20 % intacte : GER bloqué 4 mois (mai–août 1941), 0 blindée recrutée malgré 1 066–2 105 chars en stock ; SOV bloqué en juillet 1941 ; ENG quasi bloqué en juin 1941. | — |
| **1A. Réserve moteur à 0,10** | `DEPLOYED_UNIT_MANPOWER_RATIO_TO_BUFFER_WARTIME = 0.10` (`05_defines.lua`), `MAX_AVAILABLE = 0.40` inchangé | **DERIVED** Supprime la zone morte. GER juin : **+75 300** (couvre les **4 blindées** équipables) ; GER mai : +220k (plus d'annulations) ; GER juil. : +81k ; SOV juil. : +102k ; ENG juin : +114k. Aucun effet sur les pays > 25 % libre/déployé. | **DERIVED / ASSUMED** 1) Coussin de renforts divisé par 2 (ex. GER 1942 : 370k au lieu de 740k ; GER 1944 à `scraping_the_barrel` continue de recruter ~3 divs sur ses derniers 570k). 2) **Écart 0 pt avec la loi (10 %)** : un pays avec `actives < voulues` (GER 1942, ENG, moyens avec `floor_min = 250k`) peut recruter jusqu'à déclencher la loi suivante (−30 % / −50 % / −75 % IC) sans pertes au combat. | **Élevée** (1 define, générique, historique + ahistorique, 0 tag). |
| **1B. Réserve moteur à 0,12** | `DEPLOYED_UNIT_MANPOWER_RATIO_TO_BUFFER_WARTIME = 0.12` (`05_defines.lua`) | **DERIVED** Réduit la zone morte à 2 pts (10 %–12 %), garde un tampon anti-escalade de ~56–74k pour GER. Mais GER juin ne gagne que **+18 834 (~1 blindée)**, juil. +24 545 (~1 blindée), SOV juil. reste bloqué (−40k). | **DERIVED / ASSUMED** Risques de 1A atténués mais toujours présents (coussin 12 % au lieu de 20 % ; écart 2 pts étroit pour les pays à `floor_min = 250k`). Gain trop faible seul pour le cas GER juin 1941. | **Élevée**. |
| **1C. Réserve moteur à 0,15** | `DEPLOYED_UNIT_MANPOWER_RATIO_TO_BUFFER_WARTIME = 0.15` (`05_defines.lua`) | **DERIVED** Garde 5 pts de marge avant la loi (10 %), débloque GER mai (+90k) et août (+23k), **mais laisse GER bloqué en juin (−66k) et juillet (−59k)** ainsi que SOV juillet (−253k). | **DERIVED** Risque faible, mais ne corrige pas le symptôme rapporté. | **Élevée**. |
| **2. Monter le seuil de loi WA à 0,20–0,22** | `wa_ai_law.pool.army_share = 0.20..0.22` (`wa_ai_law.txt`) | **DERIVED** Supprime la zone morte en conservant 20 % de réserve de renforts. | **DERIVED (majeurs)** 1) Contredit la décision propriétaire 2026-09-08 (10 % / 250k). 2) Pénalité industrielle lourde bien plus tôt : GER passe à −30 % IC dès avril/mai 1941 ; SOV déclenche dès **1,42 M** libres. 3) Latence de mobilisation (`BASE_MOBILIZATION_SPEED = 0.01`, 1–2 mois) : n'efface même pas le creux brutal de la Crète en mai. | **Faible** (contredit le design de `sov-conscription-oscillation`). |
| **3. Réduire la Crète scriptée seule** | `WA_AI_invasions.40` (`events/WA_AI_invasions.txt:666`), ex. 12 → 6 divs | **DERIVED** Économise ~103 400 hommes prélevés + ~20 680 de réserve = +124k sur le solde juin ; limite le surplus d'infanterie GER (169 vs 150). | **DERIVED / ASSUMED** 1) **Insuffisant seul** : GER reste à −83k en juin (même en supprimant 100 % de la Crète : +41k max, et déjà −39k en mai avant la Crète). 2) Ne règle ni Barbarossa ni les autres pays ni l'ahistorique. 3) Risque tactique d'échec en Crète si l'île est défendue. | **Faible** (rustine historique ciblée). |
| **4A. Hybride `buffer = 0,12` + Crète 12 → 6 divs** | `05_defines.lua` (0,12) + `WA_AI_invasions.40` (6 divs) | **DERIVED** GER juin passe à **~+135k** (couvre les 4 blindées équipables + marge), GER mai largement positif, tampon anti-escalade de 2 pts conservé (12 % vs 10 %), surplus d'infanterie réduit. | **DERIVED / ASSUMED** Touche deux systèmes ; SOV juil. reste légèrement bloqué (−40k) ; risque tactique en Crète à tester. | **Moyenne** (un define générique + un ajustement historique). |
| **4B. Hybride `buffer = 0,10` + `wa_ai_law` à `0,08` (min 200k)** | `05_defines.lua` (0,10) + `wa_ai_law.txt` (`army_share = 0.08`, `floor_min = 200000`) | **DERIVED** Débloque GER juin (+75k → 4 blindées), GER juil. (+81k), SOV juil. (+102k), ENG juin (+114k), **et restaure un écart anti-escalade de 2 pts (10 % − 8 %)** pour que le recrutement n'enclenche pas les lois −50 % / −75 % IC. | **DERIVED / ASSUMED** Baisse le déclenchement des lois de 10 % à 8 % (200k min) : si les pertes sont très rapides (Barbarossa 1941–1942), le pool libre peut descendre plus bas pendant les 1–2 mois de mobilisation de la nouvelle loi. À valider par l'owner puisqu'il touche `wa_ai_law.txt`. | **Élevée** (100 % générique, 0 tag, 2 constantes alignées). |
| **5. Écartées : baisser `MAX_AVAILABLE` (0,40) seul, ou conversion scriptée inf. → blindée** | `05_defines.lua` / `WA_AI_TEMPLATES_effects.txt` | **DERIVED** `MAX_AVAILABLE` seul = **0 effet** sur GER 1941 (le terme `0,20 × déployé` domine sous 50 % libre/déployé). Conversion scriptée contournerait le manpower mais sans corriger la zone morte. | **MEASURED / DERIVED** `MAX_AVAILABLE` seul affaiblit les pays riches sans rien gagner. La conversion scriptée (`create_unit` + `destroy_unit`) ne peut pas exclure les divisions en combat (`triggers_documentation.md`) et perd l'équipement détruit. | **Rejetée**. |

## 4. Protocole de test recommandé avant décision finale

**ASSUMED** Les chiffres ci-dessus sont des calculs statiques à la date de sauvegarde ; seul un essai en jeu mesure la boucle dynamique (recrutement → baisse du pool → date réelle de passage à `service_by_requirement` / `all_adults_serve` → taux de renforcement des divisions au front).

1. **Test court (1941.6 → 1941.9, observation)** : comparer `0.20` (témoin) vs `0.10` (Option 1A) vs `0.12` + Crète allégée (Option 4A) sur `1941.6_Jun.hoi4` (ou dès `1941.5_May.hoi4`) : relever le nombre de blindées allemandes en formation à J+14, le nombre de blindées actives au 1er septembre et la date exacte de `service_by_requirement`.
2. **Test campagne complète (1941 → 1944)** : vérifier sur GER, SOV et ENG les dates de passage à `all_adults_serve` / `scraping_the_barrel` et la force moyenne (`unit_strength`) des divisions au front pendant les gros pics de pertes (hiver 1941, été 1942, 1944).
