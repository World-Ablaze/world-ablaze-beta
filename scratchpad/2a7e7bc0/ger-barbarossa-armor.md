# GER Barbarossa Armour Audit — Campaign `2a7e7bc0` (`1940.1`–`1941.9`)

## Verdict

- **DERIVED** Manpower is **no longer** the bottleneck: the `0.0 / 0.9` define test (`d6139865d7`) kept net manpower strongly positive (`+239k` on `1941.6.1`, `dep_mean = 1.000`, `0` cancelled lines).
- **MEASURED / DERIVED** GER missed 30 medium armour divisions for Barbarossa (`18` deployed + `9` training on `1941.6.1`; `19 + 11` on `1941.7.1`; `21 + 10` on `1941.8.1`) because of a **rubber-driven production death spiral on `medium_assault_tank_chassis` (StuG)** from August 1940 to April 1941, compounded by **three secondary bottlenecks**:
  1. **Aug–Nov 1940 (incl. 25 Nov screenshot)**: `−154` to `−238` rubber deficit starved bottom-of-queue `medium_assault_tank_chassis` (`0.0–2.6/day` despite `66 → 225` MILs), holding its stock at `0` with `−138` to `−144` field reinforcement deficit and locking `1413aba30.c:387-413` at `6 deployed + 2 training` for 4 months.
  2. **Dec 1940 – Apr 1941**: `medium_assault_tank_chassis` stole up to **`257` MILs (`384` requested)** while `medium_tank_chassis` crashed to **`32–52` MILs** (`3.9–5.9/day`) and `heavy_anti_air_equipment` starved at **`0/3` MILs** (`0` stock, `−24` to `−135` reinforcement deficit); queuing 7 divisions in Dec–Jan immediately zeroed `medium_tank_chassis` (`−0.5`) and `medium_infantry_support_tank_chassis` (`0`) through April.
  3. **May–Aug 1941**: Once `medium_tank_chassis` recovered to `282` MILs (`40/day`, reaching `7,226` total tanks = `29.3` divisions on `1941.6.1`), GER queued 6 new lines in late May — **too late**, because `GER_barbarossa_preparation` (`training_time_factor = -0.4`) expired ~13 May 1941 and cut training speed in half (`~32%/mo → ~16%/mo`, ~6 months/division).
  4. **2nd half of 1940 target dip (`Nr Wanted = 117–124`, `MA Wanted = 18–19`)**: `WA_AI_PRODUCTION_early_war_army_target_boost` (`+30%`) expired on `1940.7.1` right as France fell, while `armor_budget_1940 = 15%` only rises to `20%` on `1941.1.1`. Not the active ceiling in Nov 1940 (`8 < 18`), but becomes the next ceiling once the rubber/StuG spiral is fixed.

---

## 1. Campaign Identification

| Field | Value | Evidence |
| --- | --- | --- |
| Campaign ID | `2a7e7bc0-de83-4f8c-81fd-59e5ed9d117d` (`2a7e7bc0`) | **MEASURED** `savegame.py` header scan |
| Save range | 104 saves, `1936.2.1.2` (`1936.2_Feb.hoi4`) .. `1944.8.1.2` (`1944.8_Aug.hoi4`), saved `2026-12-20 21:57:15` .. `23:04:01` | **MEASURED** filesystem + headers |
| Audited subset | 18 monthly saves `1940.1_Jan.hoi4`, `1940.3_Mar.hoi4`, `1940.6_Jun.hoi4` .. `1941.9_Sep.hoi4` | **MEASURED** all `HOI4txt` (plain text, readable), monotonic sessions `1187..1923` |
| Version / Checksum | `Operation Postern v1.20.2.1.0f3f (5ad6)`, `mods=world-ablaze-beta` | **MEASURED** all 18 audited monthly saves (`autosave.hoi4` at `23:22:00` is a branched `1941.6.1.2` reload, session `1974`, checksum `f84c`; excluded from series) |
| Local binary match | `Local HOI4 1.20.2.1`, `Ghidra: MATCH compatible=True`, `sha256=d4584fdaf6593ca08696715c8fb773a87bde28727c92b6b7f796c9b01aab16fe` | **MEASURED** `python tools/wa.py engine --campaign-version 1.20.2.1` |
| Unrelated file note | `GER_1941_10_01_01.hoi4` (`2026-10-30`) raises `PermissionError` when scanning the whole save directory | **MEASURED** Python scan |

---

## 2. GER Armour Divisions, Training Queue & Manpower Gates (`1940.6`–`1941.9`)

All division counts, manpower values, template fill ratios and laws are **MEASURED** from `countries/GER/{units,deployment,ai,politics}` and `states/manpower_pool/available`. `Net(0/40)` (`mp_free − 0.40 × mp_free`) and `Net(20/40)` (`mp_free − max(0.20 × dep_mp, 0.40 × mp_free)`) are **DERIVED** from `14139a1d0.c:21-54`. `TrMP/15%` compares `sum(training max_manpower)` against `0.15 × dep_mp` (`NDefines.NProduction.MIN_FIELD_TO_TRAINING_MANPOWER_RATIO = 0.15`).

| Date | Dep / Want | MA (dep+tr / want) | LA | `mp_free` | `dep_mp` | Net (0/40) | Net (old 20/40) | `dep_m` (≥0.9) | `eq_m` (≥0.7) | `TrMP / 15%` (lines) | Law |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `1940.6.1` | 136 / 139 | 4 + 2 / 21 | 4 | 1,022,579 | 2,193,140 | +613,547 | +583,951 | 0.985 | 0.991 | 59.8% (11) | `extensive_conscription` |
| `1940.7.1` | 135 / 163 | 5 + 2 / 24 | 4 | 814,790 | 2,214,343 | +488,874 | +371,921 | 0.981 | 0.988 | **103.2%** (19) | `extensive_conscription` |
| `1940.8.1` | 125 / 119 | 6 + 2 / 18 | 3 | 1,018,702 | 2,110,100 | +611,221 | +596,682 | 1.000 | 0.999 | 16.3% (3) | `extensive_conscription` |
| `1940.9.1` | 133 / 117 | 6 + 2 / 18 | 4 | 999,467 | 2,258,619 | +599,680 | +547,743 | 0.997 | 0.996 | 15.2% (3) | `extensive_conscription` |
| `1940.10.1` | 132 / 121 | 6 + 2 / 18 | 4 | 1,009,371 | 2,241,236 | +605,623 | +561,124 | 0.993 | 0.990 | 15.3% (3) | `extensive_conscription` |
| `1940.11.1` | 134 / 121 | **6 + 2 / 18** | 4 | 1,010,167 | 2,263,206 | +606,100 | +557,526 | 0.992 | 0.989 | 9.8% (2) | `extensive_conscription` |
| `1940.12.1` | 133 / 123 | **8 + 4 / 18** | 3 | 969,663 | 2,269,294 | +581,798 | +515,804 | 0.992 | 0.982 | 19.6% (4) | `extensive_conscription` |
| `1941.1.1` | 133 / 121 | 10 + 6 / 18 | 2 | 898,992 | 2,263,500 | +539,395 | +446,292 | 1.000 | 0.993 | 29.5% (6) | `extensive_conscription` |
| `1941.2.1` | 139 / 149 | 11 + 7 / 30 | 1 | 628,999 | 2,301,500 | +377,399 | +168,699 | 1.000 | 0.993 | **91.9%** (18) | `extensive_conscription` |
| `1941.3.1` | 141 / 152 | 14 + 5 / 30 | 0 | 609,549 | 2,335,700 | +365,729 | +142,409 | 1.000 | 0.993 | **91.4%** (18) | `extensive_conscription` |
| `1941.4.1` | 152 / 151 | 18 + 3 / 30 | 0 | 510,764 | 2,517,700 | +306,458 | +7,224 | 1.000 | 0.999 | 47.0% (10) | `extensive_conscription` |
| `1941.5.1` | 151 / 152 | 18 + 3 / 30 | 0 | 522,614 | 2,523,900 | +313,568 | +17,834 | 1.000 | 0.999 | 42.1% (9) | `extensive_conscription` |
| `1941.6.1` | 163 / 153 | **18 + 9 / 31** | 0 | 398,366 | 2,730,700 | **+239,020** | **−147,774** | 1.000 | 1.000 | 36.7% (9) | `service_by_requirement` |
| `1941.7.1` | 164 / 159 | 19 + 11 / 32 | 0 | 713,153 | 2,686,203 | +427,892 | +175,912 | 0.978 | 0.983 | 45.6% (11) | `service_by_requirement` |
| `1941.8.1` | 167 / 201 | 21 + 10 / 40 | 0 | 636,592 | 2,720,790 | +381,955 | +92,434 | 0.979 | 0.949 | **90.0%** (21) | `service_by_requirement` |
| `1941.9.1` | 167 / 208 | 21 + 10 / 42 | 0 | 772,593 | 2,724,871 | +463,556 | +227,619 | 0.980 | 0.925 | **98.7%** (23) | `service_by_requirement` |

**Comparison with `a7caf9b2` (`scratchpad/a7caf9b2/ger-armor-training.md`):**
- **MEASURED** In `a7caf9b2` (`DEPLOYED_UNIT_MANPOWER_RATIO_TO_BUFFER_WARTIME = 0.20`), GER had `22 + 2` on `1941.6.1` and `24 + 0` on `1941.7.1`–`1941.8.1` after losing 3–4 training lines in May when `Net(20/40)` hit `−207,030`.
- **MEASURED / DERIVED** In `2a7e7bc0` (`DEPLOYED = 0.0`, `MIN_MANPOWER = 0.9`), on `1941.6.1` the old formula would have given `−147,774`, whereas the new formula gave **`+239,020`** and GER queued **6 new** medium armour lines in late May (`18 + 9 = 27`, then `19 + 11 = 30` on `1941.7.1`). Yet deployed armour on `1941.6.1` was **lower** (`18` vs `22`) because of the 1940 H2 equipment/production stall below.

---

## 3. Template Requirements vs Free Stockpile vs Reinforcement Demand & Production

**MEASURED** Active template `Medium Tank template G` (`id=2486`, `role=medium_armor`, `16,700` manpower, `allow_foreign_equipment=yes`) requires 13 equipment families (derived from `division_templates` + `common/units/*.txt`, including `regimental_support` and `support`):

| Equipment family | Need / div |
| --- | ---: |
| `medium_tank_chassis` | 247 |
| `medium_infantry_support_tank_chassis` | 36 |
| `medium_assault_tank_chassis` | 24 |
| `light_tank_destroyer_chassis` | 48 |
| `light_tank_chassis` | 15 |
| `light_spaa_tank_chassis` | 12 |
| `mechanized_equipment` | 150 |
| `motorized_equipment` | 207 |
| `heavy_anti_air_equipment` | 24 |
| `heavy_artillery_equipment` | 6 |
| `infantry_equipment` | 442 |
| `heavy_infantry_equipment` | 160 |
| `support_equipment` | 620 |

### Bottleneck Families Across Time (`1940.6`–`1941.9`)

All values **MEASURED** from `production/equipments` (free stockpile, signed), `units/division/requests/reinforcement/request/need` (field reinforcement demand), `production/military_lines` (active/requested MILs and daily output `speed/cost`), and `resources` (`EFFECTIVE = to_use[0] + to_use[2]`). Non-bottleneck families (`light_tank_chassis`, `light_tank_destroyer_chassis`, `mechanized_equipment`, `motorized_equipment`, `heavy_artillery_equipment`, `heavy_infantry_equipment`) held `14–229` divisions of free stock throughout `1940.6`–`1941.6`.

| Date | `medium_tank` stk / reinf / fac (out/d) | `medium_assault` stk / reinf / fac (out/d) | `medium_inf_sup` stk / reinf / fac (out/d) | `light_spaa` stk / reinf / fac (out/d) | `heavy_anti_air` stk / reinf / af/rf | `support_eq` stk / reinf / af/rf | Rubber Eff | Chrom Eff |
| --- | --- | --- | --- | --- | --- | --- | ---: | ---: |
| `1940.6.1` | 385 / 0 / 75 (7.6) | **0 / 66** / 0 (0.0) | 185 / 0 / 5 (0.4) | **0 / 2** / 0 (0.0) | 26 / 10 / 1/3 | 8,645 / 191 / 23/51 | −16.0 | +1.0 |
| `1940.7.1` | 229 / 0 / 53 (5.9) | **0 / 120** / 0 (0.0) | 152 / 0 / 5 (0.4) | **0 / 73** / 0 (0.0) | **2 / 3** / 1/3 | 1,523 / 302 / 23/49 | −2.0 | +13.0 |
| `1940.8.1` | 306 / 0 / 143 (6.2) | **0 / 144** / 0 (0.0) | 110 / 0 / 5 (0.0) | **0 / 71** / 40 (0.0) | **0 / 0** / 3/3 | 37,028 / 0 / 34/34 | **−154.0** | −15.0 |
| `1940.9.1` | 382 / 0 / 123 (7.3) | **0 / 144** / 66 (0.0) | 120 / 0 / 5 (0.0) | **0 / 81** / 69 (0.0) | 47 / 2 / 3/3 | 35,902 / 190 / 19/19 | **−220.0** | +9.0 |
| `1940.10.1` | 510 / 0 / 80 (8.9) | **0 / 144** / 156 (0.0) | 131 / 0 / 5 (0.4) | **0 / 80** / 75 (0.7) | 72 / 9 / 1/1 | 36,910 / 507 / 4/4 | **−238.0** | +15.0 |
| `1940.11.1` | 746 / 0 / **52** (5.9) | **0 / 138** / **225** (2.6) | 139 / 0 / 5 (0.4) | 180 / 0 / 71 (14.2) | 80 / 10 / 0/0 | 36,448 / 697 / 0/0 | **−221.0** | +6.0 |
| `1940.12.1` | 148 / 0 / **32** (3.9) | **0 / 24** / **257** (8.2) | 41 / 0 / 5 (0.5) | 533 / 0 / 47 (11.7) | **8 / 11** / **0/3** | 34,010 / 749 / 0/0 | **−203.0** | +9.0 |
| `1941.1.1` | **0.5 / 0** / 76 (8.7) | 108 / 0 / **211** (8.9) | **0 / 0** / 6 (0.5) | 798 / 0 / 32 (9.5) | **0 / 0** / **0/3** | 31,945 / 0 / 0/0 | **−163.0** | −4.0 |
| `1941.2.1` | **−0.5 / 22** / 103 (15.8) | 297 / 0 / **164** (21.6) | **0 / 0** / 44 (3.7) | 1,036 / 0 / 17 (6.3) | **0 / 24** / **0/3** | 21,000 / 1 / 0/1 | **−63.0** | +2.7 |
| `1941.3.1` | **−0.5 / 0** / 148 (24.1) | 806 / 0 / **128** (18.0) | **10 / 0** / 34 (3.9) | 1,136 / 0 / 5 (1.9) | **0 / 45** / **0/3** | 15,568 / 20 / 0/6 | −21.0 | **−46.0** |
| `1941.4.1` | **−0.5 / 0** / 218 (30.2) | 1,291 / 0 / **73** (14.3) | 34 / 0 / 32 (4.5) | 1,154 / 0 / 5 (1.9) | **0 / 135** / 3/3 | 14,937 / 11 / 0/8 | −15.0 | **−88.0** |
| `1941.5.1` | 742 / 0 / **282** (40.0) | 1,502 / 0 / 5 (1.0) | 133 / 0 / 32 (4.7) | 1,202 / 0 / 5 (1.9) | **0 / 74** / 7/7 | 4,968 / 10 / 0/46 | 0.0 | **−109.2** |
| `1941.6.1` | 558 / 0 / 237 (39.3) | 1,388 / 0 / 5 (0.9) | 101 / 0 / 31 (4.1) | 1,185 / 0 / 5 (1.7) | **3 / 0** / 5/5 | 2,496 / 0 / **0/105** | +26.0 | −1.7 |
| `1941.7.1` | 878 / 3 / 212 (35.3) | 1,313 / 4 / 5 (0.9) | 117 / 1 / 31 (4.2) | 1,176 / 4 / 5 (1.7) | **0 / 9** / 4/6 | **321 / 1,380** / **0/113** | +30.0 | +13.0 |
| `1941.8.1` | 1,524 / 12 / 164 (27.3) | 1,225 / 7 / 5 (0.9) | 83 / 10 / 31 (4.3) | 1,138 / 7 / 5 (1.7) | **0 / 14** / 4/6 | **0 / 10,551** / **0/99** | +123.0 | +3.0 |
| `1941.9.1` | 1,908 / 32 / 101 (16.8) | 1,077 / 14 / 5 (0.9) | **0 / 82** / 74 (8.0) | 987 / 16 / 5 (1.7) | **0 / 68** / 4/4 | **141 / 16,860** / 2/78 | +182.0 | +24.0 |

### Total Medium Tank Pool (`deployed + training + free stock`)

**MEASURED / DERIVED** from `units`, `deployment` and `production/equipments`:

| Date | Deployed | Training | Free stock | Total MTK | Monthly Δ | Active/Req MILs | Output/day |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `1940.6.1` | 986 | 494 | 385 | 1,865 | — | 75 / 169 | 7.6 |
| `1940.8.1` | 1,482 | 494 | 306 | 2,282 | +417 (2 mo) | 143 / 143 | 6.2 |
| `1940.10.1` | 1,482 | 494 | 510 | 2,486 | +204 (2 mo) | 80 / 80 | 8.9 |
| `1940.11.1` | 1,482 | 494 | 746 | 2,722 | +236 | **52 / 52** | **5.9** |
| `1940.12.1` | 1,754 | 988 | 148 | 2,889 | +167 | **32 / 226** | **3.9** |
| `1941.1.1` | 2,248 | 844 | 0.5 | 3,092 | +203 | 76 / 342 | 8.7 |
| `1941.3.1` | 3,236 | 819 | −0.5 | 4,055 | +963 (2 mo) | 148 / 342 | 24.1 |
| `1941.5.1` | 4,444 | 741 | 742 | 5,928 | +1,873 (2 mo) | **282 / 309** | **40.0** |
| `1941.6.1` | 4,446 | 2,223 | 558 | **7,226** | **+1,298** | 237 / 278 | 39.3 |
| `1941.7.1` | 4,687 | 2,717 | 878 | **8,282** | +1,056 | 212 / 234 | 35.3 |

**DERIVED**: From `1940.6` to `1941.1` (7 months), GER added only **+1,227 medium tanks** (`~175/month`, barely `5` divisions worth) despite holding `529–544` MILs from August onward. Once the StuG rubber spiral unwound, GER added **+4,134 medium tanks in 5 months** (`1941.1`–`1941.6`, peaking at **`+1,298` in May alone = 5.3 divisions/month**), reaching `7,226` total (`29.3` divisions worth) on June 1 and `8,282` (`33.5` divisions worth) on July 1.

---

## 4. Exact Root-Cause Chain (Why Only 2 Lines on 25 Nov 1940 & Only 18 Deployed on 1941.6.1)

### Cause A — Rubber Shortage + Queue-Order Production Death Spiral on `medium_assault_tank_chassis` (`1940.8`–`1941.4`)
1. **MEASURED** (`savegame.py buildings GER`, `savegame.py resources GER`): Between `1940.6.1` and `1940.9.1`, conquered western factories jumped GER's controlled MILs from `398 → 528` (`391 → 531` active), while `synthetic_refinery` levels barely moved (`21 → 23`; `PC` queue had `0` projects across `1940.6`–`1941.1`). Rubber demand jumped `−257 → −468 → −526` while net rubber supply was only `248 → 305`, creating an effective rubber deficit of **`−154` (Aug), `−220` (Sep), `−238` (Oct), `−221` (Nov), `−203` (Dec), `−163` (Jan)**.
2. **MEASURED** (`common/units/equipment/tank_chassis.txt`, `x_tank_chassis.txt`, and `production/military_lines`): Every German tank chassis line (`medium_tank_chassis`, `medium_assault_tank_chassis`, `light_spaa_tank_chassis`, `medium_infantry_support_tank_chassis`, etc.) consumes **1 rubber per active factory**.
3. **MEASURED** (`production/military_lines` priority order on `1940.9`, `1940.11`, `1940.12`): Lines #5–#15 (aircraft `145` MILs, motorized, mech, `medium_tank_chassis` line #14) sat above `light_spaa_tank_chassis` (#21) and `medium_assault_tank_chassis` (#22–#25) and took all `248–305` available rubber.
   - On `1940.9.1`: `light_spaa` (`69/69` MILs) and `medium_assault` (`66/217` MILs) both got **`0` rubber → `0.00/day` output**.
   - On `1940.11.1`: `medium_assault` had **`225` active / `384` requested MILs** across 6 lines (`75/75`, `75/75`, `75/75`, `0/75`, `0/75`, `0/9`), with `212/225` rubber unmet → **`2.62/day` total output** (lines #23–#24 produced `0.00/day`!).
   - On `1940.12.1`: `medium_assault` peaked at **`257` active / `371` requested MILs** (`203` rubber unmet → `8.22/day`) while **`medium_tank_chassis` dropped to `32` active MILs (`3.94/day`)** despite requesting `226` MILs!
   - **DERIVED**: Both `medium_assault_tank_chassis` and `medium_tank_chassis` carry identical AI production weights in script (`equipment_variant_production_factor = 50 + 75 = 125` in `common/ai_strategy/WA_AI_PRODUCTION_DEFAULT_tanks.txt:152,328`, plus `equipment_production_factor id=armor = 100 + 35 = 135` in `WA_AI_PRODUCTION_DEFAULT_tanks.txt:395` & `WA_AI_PRODUCTION_COUNTRY_GER.txt:32`). Because `medium_assault` had `144` field deficit and `0` output, the engine kept piling requested MILs onto it until it swallowed 60–73% of GER's armor factories, and then took **4 months (`1941.1`–`1941.5`: `211 → 164 → 128 → 73 → 5` MILs)** to unwind — overshooting to **`1,502` free StuGs (`62.6` divisions worth!)**.
4. **MEASURED + DERIVED (exact mechanism for the 25 Nov 1940 screenshot — `1413aba30.c:387-413`)**:
   - In HOI4 `1.20.2.1` (`1413aba30.c:393-413`), before queuing a new division of a template, the engine checks every required equipment type: if `available_stock < reinforcement_need + 1_div_need` (`iVar25 < local_100 + iVar23`), it sets `iVar24 = iVar26` (caps desired count at `deployed + training`, **forbidding any new line while preserving existing lines**).
   - Throughout `1940.8`–`1940.11`, `medium_assault_tank_chassis` had **`0` free stock and `138–144` field reinforcement deficit** (`−5.75` to `−6.0` divisions), and both training lines (`3390`, `3411`) were missing `24/24` StuGs. That froze medium armour training at `6 + 2` for 4 months, directly matching the owner's `25 Nov 1940` screenshot (`6 active, 2 being built`).
   - **MEASURED confirmation**: As refineries climbed from `23` (Sep) → `30` (Nov) → `34` (Jan), line #22 cleared the 138-StuG deficit right around **26–28 Nov 1940** (1–3 days after the screenshot). `3411` reached `100%` equipment (`missing={}` on Dec 1), `3390` deployed, and GER **immediately** opened 3 new medium armour lines (`3546`, `3547`, `3548` at `5.3%/4.3%/3.2%` on Dec 1) plus 4 more in December (`3549`–`3553`).

### Cause B — Secondary Stockpile Starvation (`medium_tank_chassis`, `medium_infantry_support`, `heavy_anti_air`) (`1941.1`–`1941.5`)
- **MEASURED**: The Dec 1940 – Jan 1941 burst of 7 new armour lines instantly emptied `medium_tank_chassis` (`0.5` on `1941.1.1`, `−0.5` on `1941.2`–`1941.4`, with lines `3549`–`3553` and `3575` missing `116–247` medium tanks each) and `medium_infantry_support_tank_chassis` (`0` on `1941.1`–`1941.2`).
- **MEASURED**: Simultaneously, `heavy_anti_air_equipment` (`24/div` in `Medium Tank template G`) ran at **`0 / 3` active MILs for 4 months (`1940.12`–`1941.3`)** because its `1 + 2 = 3` maintenance floor (`common/ai_strategy/WA_AI_PRODUCTION_DEFAULT_maintenance.txt:319-331`) sat below the saturated armor/air lines (`538–556` active vs `700+` requested). Its free stock hit `0` with reinforcement deficit rising to **`−24` (Feb) → `−45` (Mar) → `−135` (Apr) → `−74` (May)**; every armour line in training from Jan through May was missing `14–24` heavy AA guns.
- **MEASURED**: In `1941.2`–`1941.3`, `11–13` infantry/mountaineer lines also filled **`91.9%` / `91.4%`** of the `15%` training manpower cap (`MIN_FIELD_TO_TRAINING_MANPOWER_RATIO = 0.15`), and in `1941.4`–`1941.5` a **`−88` / `−109` chromium deficit** clipped the bottom `medium_tank_chassis` line.
- **MEASURED**: Only in mid-May 1941 — once `medium_tank_chassis` reached `282` MILs (`742` free stock on May 1) AND `heavy_anti_air` ramped to `7` MILs (`4.2/day`) and cleared its `74`-gun deficit — did GER queue 6 more medium armour divisions (`3705`–`3725`, `prog = 2.7%..11.8%` on `1941.6.1`).

### Cause C — Training Time Doubled Right as the Late-May Wave Started (`1941.5`–`1941.9`)
- **MEASURED** (`savegame.py ideas GER`, `common/ideas/germany.txt:2609-2630`): `GER_barbarossa_preparation` (which grants **`training_time_factor = -0.4`**) had `12d left` on `1941.5.1` and expired ~13 May 1941, coinciding with GER shifting from `extensive_conscription` to `service_by_requirement`.
- **MEASURED** (`deployment` monthly progress deltas for `Medium Tank template G`):
  - `1941.1 → 1941.2` (`id=3546`): `38.5% → 71.6%` (**`+33.1%/mo`**, ~3.0 months/div)
  - `1941.4 → 1941.5` (`id=3634`): `24.6% → 56.6%` (**`+32.0%/mo`**)
  - `1941.5 → 1941.6` (`id=3634`): `56.6% → 80.2%` (`+23.6%/mo`, split month)
  - `1941.6 → 1941.7` (`id=3705`): `11.8% → 27.9%` (**`+16.1%/mo`**, ~6.2 months/div)
  - `1941.7 → 1941.8` (`id=3705`): `27.9% → 44.4%` (**`+16.5%/mo`**)
  - `1941.8 → 1941.9` (`id=3705`): `44.4% → 61.0%` (**`+16.6%/mo`**)
- **DERIVED**: The 6–8 armour lines queued in late May / June 1941 (`3705`–`3777`) could not deploy until October–November 1941, months after Barbarossa began.

### Cause D — 2nd Half of 1940 `Nr Wanted Divisions = 117–124` (`medium_armor Wanted = 18–19`)
- **MEASURED** (`common/scripted_triggers/WA_AI_PRODUCTION_army_composition.txt:222-225`, `common/ai_strategy/WA_AI_PRODUCTION_DEFAULT_army_composition.txt:175-180`): `WA_AI_PRODUCTION_early_war_army_target_boost` (`ai_wanted_divisions_factor = 30`) terminates hard at `date < 1940.7.1`. Combined with France's fall reducing front length (`From fronts: 109 * 0.08 = 8.72` on 25 Nov 1940), `num_wanted_divisions` drops from **`163` (`1940.7.1`) → `117–124` (`1940.8`–`1941.1`)**, only recovering to `149–152` on `1941.2.1` (Barbarossa front buildup).
- **MEASURED** (`common/script_constants/wa_ai_production.txt:42-43`, `common/scripted_effects/WA_AI_PRODUCTION_armor_budget.txt:160-161`): `armor_budget_1940 = 15` (`15% × 124 = 18.6 → 19`), stepping to `armor_budget_1941 = 20` on `1941.1.1` (`20% × 150 = 30`).
- **MEASURED / DERIVED**: This did **not** block training on 25 Nov 1940 (`6 + 2 = 8 < 18–19`, and `dep > want` (`133 > 123`) did NOT stop GER from queuing 4–6 armour lines in Dec–Jan once StuGs unblocked). However, once the rubber/StuG bottleneck is resolved, `Wanted = 18–19` through Jan 1941 becomes the next binding cap — leaving only 4–5 months (Feb–Jun 1941) to build the remaining 11–12 divisions for Barbarossa.

### Secondary Observation (Post-Barbarossa, `1941.7`–`1941.9`)
- **MEASURED** (`common/ai_strategy/WA_AI_PRODUCTION_DEFAULT_ground.txt:30-53`): `support_equipment` ran at **`0` active MILs for 10 consecutive months (`1940.11`–`1941.8`, despite requesting `46 → 105 → 113 → 99` MILs from May–Aug)** because its stockpile floor blocks are commented out and its line sat below armor/air in the saturated pool. By `1941.8.1`–`1941.9.1`, GER's captured `36k` reserve was gone (`free_stk = 0`), reinforcement demand hit **`10,551 → 16,860`**, and new armour line `3834` sat at `67.7%` equipment (`missing 620/620 support_equipment`).
