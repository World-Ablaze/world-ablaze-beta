# Analyse détaillée des régressions et effets de bord — Option 1A (`DEPLOYED_UNIT_MANPOWER_RATIO_TO_BUFFER_WARTIME = 0.10`)

**DERIVED** L'Option 1A (`NDefines.NAI.DEPLOYED_UNIT_MANPOWER_RATIO_TO_BUFFER_WARTIME = 0.10` dans [05_defines.lua](../../common/defines/05_defines.lua#L1469), en gardant `MAX_AVAILABLE_MANPOWER_RATIO_TO_BUFFER_WARTIME = 0.40` et `wa_ai_law.pool.army_share = 0.10`) est techniquement propre (1 define, 0 tag, aucun `CONFLICT` aux revues architecture et leçons), mais expose **deux risques élevés** concentrés sur les grands belligérants à armée > 2,5 M pendant les offensives majeures (surtout **GER été 1942** et **1944**) :
1. **Absence d'hystérésis à 10 %** avec la loi de conscription WA (`WA_AI_LAW_is_pool_short`), créant deux comportements opposés selon la taille de la file d'entraînement (`< 250k` → montée anticipée en loi −50 % IC ; `≥ 250k` → verrouillage temporaire du chemin scripté de `all_adults_serve`).
2. **Coussin de renforts ramené à ~1 mois de pertes de pic** (GER 9,7 %/mois en nov. 1941, 8,1 %/mois en sept. 1942 ; SOV 8,9 %/mois en nov. 1941), alors que la mobilisation d'une nouvelle loi prend 1 à 2 mois.

---

## 1. Vérification des 3 consommateurs moteur (binaire 1.20.2.1)

| Consommateur | Fonction décompilée | Dénominateur (**MEASURED**) | Effet exact de `0.20 → 0.10` |
|---|---|---|---|
| **1. Recrutement et annulation** | `14139a1d0.c` → `1413aba30.c` / `1413a8d30.c` | **MEASURED** (`140d60f80.c` → `140d606b0.c`) Divisions d'armée déployées uniquement (propres + expéditionnaires/volontaires utilisant les hommes du pays ; hors marine, air et garnisons). Même périmètre que `deployed_army_manpower_k`. | **MEASURED** Débloque le recrutement jusqu'à `libre > 0,10 × déployé + coût_moyen_div (~17k)` (si `libre/déployé < 25 %`, sinon `0,40 × libre` domine). Repousse l'annulation des files (`< 75 %` remplies) de `20 % − 34k` à `10 % − 34k`. Aucun levier `ai_strategy` dans `14139a1d0.c` (**MEASURED**). |
| **2. Conversion de modèle sur le terrain** | `14139a1d0.c` → `1413995a0.c` / `1413af780.c` (`CSetArmyTemplateCommand`) | **MEASURED** Même appel `14139a1d0` (armée déployée uniquement). | **MEASURED** Débloque les upgrades de divisions qui ajoutent des hommes (`delta_mp < solde`) entre 10 % et 20 %. S'exécute juste *avant* le recrutement dans `14139e690.c:75-78`. |
| **3. Refonte navale** | `1413a9020.c` (`CNavyDetachShipsAndRefitCommand`) | **MEASURED** (`140d61760.c`) Effectifs de la **marine déployée uniquement** (flottes → task forces → navires). | **MEASURED** Particularité moteur : test de guerre inversé (`cVar4 == 0`), donc `DEPLOYED_UNIT_MANPOWER_RATIO_TO_BUFFER_WARTIME` y agit en **paix**. **DERIVED** Impact négligeable (le delta d'équipage d'une refonte se compte en dizaines/centaines d'hommes). |

---

## 2. Risque #1 (Élevé) — Boucle recrutement ↔ lois de conscription (`t0 / t1 / t2`)

### Constantes et verrous en jeu (**MEASURED**)

| Chemin de montée de loi | Seuil de pool | Verrou mobilisation | Verrou file d'entraînement | Verrou usines / coût |
|---|---|---|---|---|
| **Script ~2 jours** ([WA_AI_law_effects.txt](../../common/scripted_effects/WA_AI_law_effects.txt#L80-L154), [WA_AI_LAW_triggers.txt](../../common/scripted_triggers/WA_AI_LAW_triggers.txt#L946-L1470)) | `has_manpower < max(250k, 0,10 × armée)` | `conscription_ratio >= 0,99` | `service_by_req.` : **aucun** ; `all_adults_serve` (`:1369`) et `scraping_the_barrel` (`:1456`) : **`amount_manpower_in_deployment_queue < 250 000`** | **0 PP** (`add_ideas` direct) |
| **Moteur `ai_will_do`** ([_manpower.txt](../../common/ideas/_manpower.txt#L1030-L1370)) | Même `WA_AI_LAW_is_pool_short` (`factor = 0` en dernier) | `MOBILIZATION_RATIO_REQUIRED_TO_RAISE_MOBILIZATION_LAW = 0,95` | **Aucun** | **100 PP** ; `all_adults_serve` (`:1338`) : **`factor = 0` si `manpower_per_military_factory > 300`** (~90–105k libres pour GER 1942 !) ; `scraping` (`:1615`) : **`factor = 0` si `> 100`** |

### Coût réel d'une montée anticipée (**MEASURED**)

| Loi | Conscription | `industrial_capacity_factory` ([_manpower.txt](../../common/ideas/_manpower.txt#L845-L1687)) | `training_time_factor` | Fatigue économique ([_economy_fatigue.txt](../../common/decisions/_economy_fatigue.txt#L4830-L5100)) |
|---|---:|---:|---:|---|
| `extensive_conscription` | 4 % | −15 % | +12 % | +1 pt / **42 jours** |
| `service_by_requirement` | 7 % | **−30 %** (−15 pts) | +24 % | +1 pt / **35 jours** |
| `all_adults_serve` | 10 % | **−50 %** (−20 pts) | +40 % | +1 pt / **28 jours** |
| `scraping_the_barrel` | 15 % | **−75 %** (−25 pts) | +60 % | +1 pt / **21 jours** |

### Cas réel mesuré : GER été 1942 (`a7caf9b2`) — chronologie `t0 / t1 / t2`

**MEASURED** (sauvegardes `1942.04`–`1942.10`) : en avril–juin 1942, GER est mobilisé à fond sur `service_by_requirement` (`MobRatio = 8,40 %`) et sa file est au plafond `MIN_FIELD_TO_TRAINING_MANPOWER_RATIO = 0,15` (`Q = 28–30` divisions ≈ 525k hommes). En juillet, 15 blindées déploient (`Q` passe `30 → 14`), `Act/Wnt = 227/263` (+36 divisions voulues), `Free = 781k` (20,9 % de 3,74 M). Sous `0,20`, le recrutement s'arrête (`Q = 1` en août), `Free` encaisse 776k pertes (juil.–sept.) et `all_adults_serve` ne passe que fin septembre.

**DERIVED** Trajectoire sous **Option 1A (`0,10`)** aux cadences réelles (recrutement quotidien / pulse loi ~2 j / mobilisation ~+0,45 pt/mois ≈ +300–350k hommes/mois) :

| Instant | Scénario A — GER relance `< 14` divs (file `< 250k`) | Scénario B — GER relance `≥ 15` divs (file `≥ 250k`, proche du plafond 15 %) |
|---|---|---|
| **t0 (juil. 1942, J+1..J+14)** | `+407k` recrutables → ~10–13 divs lancées (~200k) + pertes juil. (215k) → `Free` passe sous `374k` (`10 %`). | `+407k` recrutables → ~15–20 divs lancées (`~270–350k` en file) + pertes juil. (215k) → `Free` plonge sous `374k`, mais `queue >= 250k`. |
| **t1 (pulse loi ~2 j après t0)** | `WA_AI_LAW_is_pool_short = yes` ET `queue < 250k` → **`all_adults_serve` passe en juillet (~2 mois plus tôt)** : −20 pts d'IC militaire et fatigue +1/28 j pendant 2 mois supplémentaires. | **Piège inverse** : le chemin scripté est **bloqué** par `queue >= 250k` (`WA_AI_LAW_triggers.txt:1369`) ET le chemin moteur est à `factor = 0` tant que `Free > 300 × MIL` (~90–105k). La loi ne passe PAS malgré `Free < 10 %` ! |
| **t2 (août–sept. 1942, 30–60 j)** | `all_adults_serve` mobilise ~+300k/mois pendant les 251k (août) + 309k (sept.) de pertes : pool tendu mais renforts maintenus au prix de −50 % IC plus tôt. | Tant que les files ne sont pas annulées (`Free < 10 % − 34k` ET remplissage `< 75 %`) ou déployées, les pertes d'août (251k) drainent `Free` jusqu'à ~100k avant que la loi ne se déclenche — **risque aigu de pénurie de renforts** pendant la latence de 1–2 mois. |

**MEASURED** Bande `1,25 M < déployé < 2,50 M` (où `10 % < floor_min 250k < 20 %`) : sur l'ensemble des 26 sauvegardes 1940–1944 scannées (`GER, SOV, ENG, ITA, JAP, USA, HUN, ROM, CAN`), **1 seul mois-pays** tombe dans cette bande avec `< 30 %` libre/déployé (`ENG 1943.12`, déjà à `116/110` divisions → ne recrute plus). Ce risque secondaire est donc **faible en campagne historique**, mais reste possible en partie ahistorique.

---

## 3. Risque #2 (Élevé) — Pertes de pic vs coussin de 10 % et pays sans loi supérieure

| Pays | **MEASURED** Pic de pertes sur 1 mois (1941.6–1942.12) | **DERIVED** % armée déployée | **DERIVED** Réserve 10 % à cette date | **MEASURED** Libre réel à cette date | Exposition à 1A (**DERIVED**) |
|---|---:|---:|---:|---:|---|
| **GER** | 265 102 (1941.11) / 308 845 (1942.09) | **9,7 %** / **8,1 %** | 272k / 380k | 649k (23,9 %) / 413k (10,9 %) | **Élevée** : 1 seul mois de pic consomme ~85–97 % de la réserve de 10 % ; cumul 2–3 mois = 17,5–20,5 %. |
| **SOV** | 594 333 (1941.11) | **8,9 %** | 666k | 970k (14,6 %) | **Modérée-Élevée** : 1 mois = 89 % du tampon 10 %, mais en oct.–nov. 1941 SOV était déjà au-dessus de son objectif (`442/415`, `441/397`). Risque réel en 1942.01 (`441/455`, 18,7 %) et 1944.06 (`10,9 %`). |
| **ENG** | 45 902 (1941.09) | 4,6 % | 99k | 749k (75,6 %) | **Faible** après juillet 1941 (`MAX_AVAILABLE = 0,40` domine). Exposition ponctuelle en juin 1941 (`20,9 %`, `62/91`). |
| **HUN / ROM / CAN** | 59,8k / 97,0k / 25,0k | **11,1 % / 12,1 % / 14,5 %** | 54k / 80k / 17k | 613k / 551k / 208k | **Faible en pratique** (tous > 50 % libre/déployé lors de leur pic, protégés par `0,40 × libre`), **mais élevée** si un mineur tombe déjà sous 25 % en guerre intense. |
| **GER 1944 / pays verrouillés** | — | — | 518k (GER 1944.06) | 571k (`11,0 %`, `scraping_the_barrel`) | **Modérée-Élevée** : sans loi supérieure disponible (ou focus verrouillé sur CAN/AST/SAF/JAP/USA < 1944), 1A laisse l'IA recruter jusqu'à 10 % au lieu de préserver 20 % pour les renforts. |

**MEASURED** Garde-fous déjà actifs dans WA qui limitent l'ampleur d'une fuite brutale :
- `NDefines.NProduction.MIN_FIELD_TO_TRAINING_MANPOWER_RATIO = 0.15` ([05_defines.lua](../../common/defines/05_defines.lua#L238)) borne la file simultanée à 15 % de l'armée déployée (vs 75 % vanilla).
- `1413aba30.c:387-413` refuse d'ajouter une file si le stock d'équipement est inférieur aux demandes de renforts + 1 division.

---

## 4. Risque #3 (Modéré) — Concurrence matériel avec les conversions terrain (`UPGRADES_DEFICIT_LIMIT_DAYS = 90`)

- **MEASURED** ([05_defines.lua](../../common/defines/05_defines.lua#L1453-L1467), `lessons-log.md:2555-2570`) : `[modern-switch-amorce]` note explicitement que `UPGRADES_DEFICIT_LIMIT_DAYS = 90` bloque les conversions de divisions blindées sur le terrain (léger → moyen, moyen → moderne) quand la file d'entraînement consomme le stock de chars.
- **DERIVED** : 1A a un **double effet opposé** sur les conversions terrain :
  - *Négatif (matériel)* : en gardant le recrutement actif entre 10 % et 20 %, davantage de chars en stock partent dans de nouvelles divisions au lieu de financer des conversions terrain sous le plafond de 90 jours.
  - *Positif (manpower)* : `1413af780.c:200-226` lit aussi `14139a1d0` ; les conversions terrain qui demandent plus d'hommes ne sont plus gelées entre 10 % et 20 %.
- **Contrôle obligatoire** : surveiller la ligne `convert:` de `WA_TEST_armor_budget` et le nombre de blindées légères/intermédiaires non converties en 1941–1944.

---

## 5. Synthèse des revues obligatoires (`CONCERNS`, 0 `CONFLICT`)

| Revue | Verdict | Points bloquants à lever avant tout merge de 1A |
|---|---|---|
| **WA Architecture Reviewer** | **CONCERNS** | 1) Enregistrer `engine_wartime_manpower_buffer` dans [constants_registry.json](../../tools/constants_registry.json) (owner `05_defines.lua::DEPLOYED_UNIT_MANPOWER_RATIO_TO_BUFFER_WARTIME` ↔ mirror `wa_ai_law.pool.army_share`, politique `advisory` ou `strict`) + régénérer `registry.md` (`--markdown`) + confirmer 0 nouvelle erreur `check_constants.py` (3 drifts préexistants `production_armor_maintenance_floor` hors périmètre). 2) Ajouter un commentaire `-- [ger-armor-training]` dans `05_defines.lua` (ce qu'il protège, hypothèses `wa_ai_law` / `0.40` / `1413a9020`, signe de rupture). |
| **WA Lessons Reviewer** | **CONCERNS** | Mêmes exigences registre + commentaire, plus : 1) vérifier le dénominateur de `14139a1d0` (**fait** : `140d606b0.c` = armée déployée uniquement, aucun token `ai_strategy`), 2) table `t0/t1/t2` ci-dessus, 3) vérifier en campagne multi-dates : recrutement blindé, dates des lois + fatigue économique, `unit_strength` au front, conversions `convert:` sous `UPGRADES_DEFICIT_LIMIT_DAYS = 90`, et refonte navale en paix. |

---

## 6. Atténuations possibles si les essais confirment un risque

| Si le test en jeu montre… | Ajustement ciblé possible |
|---|---|
| **Escalade anticipée vers `all_adults_serve` en 1942** (Scénario A) ou **fatigue économique trop haute** | Remonter légèrement le define à **`0.12`** (2 pts d'hystérésis au-dessus de `wa_ai_law = 0.10`) OU baisser `wa_ai_law.pool.army_share` à **`0.08`**. |
| **Blocage de `all_adults_serve` par `queue >= 250k`** (Scénario B) + chute de `unit_strength` au front | Revoir la borne fixe `amount_manpower_in_deployment_queue < 250000` dans [WA_AI_LAW_triggers.txt](../../common/scripted_triggers/WA_AI_LAW_triggers.txt#L1369) (une borne absolue de 250k ne représente que 6,7 % d'une armée de 3,7 M contre 15 % autorisés par `MIN_FIELD_TO_TRAINING_MANPOWER_RATIO`). |
| **Conversion blindée gelée** (`convert:` à 0) | Vérifier `UPGRADES_DEFICIT_LIMIT_DAYS = 90` ou le rythme de conversion scriptée (`WA_AI_TEMPLATES_convert_one_light_armor_division`). |
