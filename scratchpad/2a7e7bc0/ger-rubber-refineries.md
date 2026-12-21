# Campaign `2a7e7bc0` — Lever #2 Investigation: GER Rubber Deficit (`1940.8`–`1940.12`) & Synthetic Refinery / PC Queue Trace

**Campaign:** `2a7e7bc0-de83-4f8c-81fd-59e5ed9d117d` (`World Ablaze BETA LOCAL`, `v1.20.2.1.0f3f (5ad6)`, historical normal)
**Saves analyzed:** `1938.1_Jan.hoi4`–`1939.12_Dec.hoi4` (5 prewar checkpoints) and `1940.1_Jan.hoi4`–`1941.4_Apr.hoi4` (all 16 monthly saves), plus `1941.4_Apr.hoi4` / `1942.6_Jun.hoi4` for ITA/JAP/SOV setup-agnostic checks.

---

## 1. Executive Verdict

- **MEASURED**: GER's `−154` to `−238` rubber deficit in `1940.8`–`1940.12` was **NOT** caused by deactivated refineries (`synthetic_refinery_inactive = 0` in all 16 saves), **NOT** by lagging synthetic rubber tech (GER finished `advanced_rubber_processing` 14 months ahead of time in `1939.11` and `superior_rubber_processing` 24 months ahead in `1941.1`, plus `GER_monowitz_buna_werke` and `ig_farben`), and **NOT** by PC being disabled in 1940.
- **MEASURED**: GER had **0 PC projects** throughout `1940.1`–`1941.1` because `WA_AI_CONFIG_PC_is_disabled` (`common/scripted_triggers/WA_AI_CONFIG.txt:1615-1619`, commit `79555793`) explicitly shuts off all of PC for historical GER until `1941.1.1`.
- **MEASURED / DERIVED**: Enabling PC in 1940 would have **worsened** GER's rubber deficit. When PC unlocked on `1941.1.1`, it seized `91–96` civs for **77 railways + 1 air base + 0 refineries** (`1941.2`–`1941.4`), slashing GER's vanilla `synthetic_refinery` build civs from **`202` (`1941.1`) → `138` (`1941.2`)**, while PC's own `synth_refinery(8)` project stalled at **`1%` (`17851/18000`, `0` civs)** behind priority-`1100`/`1000`/`500` railways and `350`/`300` air bases.
- **MEASURED**: The real root cause is a **3-way squeeze** whose primary mod-script lever is **GER's scripted build order in `events/WA_AI_construction.txt:1247-1365`** (`WA_AI_C.1` / `WA_AI_C.2`):
  1. **Queue-order bottleneck (`WA_AI_C.1`/`C.2`, `events/WA_AI_construction.txt:1272-1359`)**: `WA_AI_C.1` queued only **3** `synthetic_refinery` lines before **16 `fuel_silo`s**; `WA_AI_C.2` then queued **47** more `synthetic_refinery` levels, of which **39** landed **behind all 16 fuel silos**. From `1940.1` to `1940.6`, `fuel_silo`s absorbed **51–80 civs/month** (`391` civ-months total), leaving only `19–60` civs for refineries (only **+3** refineries completed in 6 months: `18 → 21`). Once silos cleared in `1940.7`–`1940.8`, GER put `104 → 204` civs onto refineries — but at `18,000 IC` (~3.5–4 months per level), that wave did not land until `1940.10`–`1941.3`.
  2. **Import shock + post-France MIL surge**: Fall Gelb cut overland `HOL` rubber imports (`160 → 0` in `1940.5`, dropping total imports `167 → 42`; a Vichy sea deal in `1940.8`–`1940.11` delivered `0` net rubber in Sep–Nov). Simultaneously, occupied Western MILs pushed active military lines from `391` (`1940.6`) → `529` (`1940.8`) → `542` (`1940.12`), nearly doubling rubber demand (`−252` in Jul → `−407` in Aug → `−526` in Nov), with **100% of the shortfall hitting armored-vehicle lines** (`medium_chassis_assault_2`, `light_chassis_aa_2`, `medium_chassis_2_3`).
  3. **Structural PC refinery defects (setup-agnostic)**: Even when PC is active (GER `1941.2+`, JAP `1941.4`, ahistorical majors), `WA_AI_priority_queue_synthetic_refinery` (`WA_AI_CONSTRUCTION_queue_functions.txt:999-1028`) is hard-capped at `_project_queue_max = 1` and priority `250` (`strategic`), starving indefinitely behind railways/airbases — and the 12-week overtake lane resets `stall_weeks = 0` after 1 week (~6% progress), taking **DERIVED ~4 years** to finish one starved 18,000-IC refinery.

---

## 2. Monthly Timeline (`1940.1`–`1941.4`, GER)

All values **MEASURED** from `savegame.py resources/buildings/pc/var/tlm` and direct streaming parse of `production/general_lines`, `production/military_lines`, `resources/export`, and `technology/technologies` in `1940.1_Jan.hoi4`–`1941.4_Apr.hoi4`.

| Date | Rub Prod | Rub Imp (Suppliers) | Rub Net | Rub Dem | **Rub Eff** | To Exp (Exp'd) | Active Refs (Inact) | Vanilla Q: Silo civs / lvls | Vanilla Q: Ref civs / lvls | PC Q / Civs / Ref | Active MILs | Key Event / Tech |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- | ---: | --- |
| `1940.1` | 221 | 167 (`HOL 160, ITA 7`) | 333 | −293 | **+40** | 55 (43) | 18 (0) | 60c / 14 | 43c / 45 | 0 / 0 / 0 | 336 | `adv_rubber` done `1939.11`; `ig_farben`+`buna` live |
| `1940.2` | 221 | 150 (`HOL 150`) | 316 | −320 | **−4** | 55 (54) | 18 (0) | 51c / 11 | 60c / 45 | 0 / 0 / 0 | 345 | Silos top of queue (`p=0..2`) |
| `1940.3` | 242 | 140 (`HOL 140`) | 322 | −310 | **+12** | 60 (56) | 20 (0) | 80c / 11 | 32c / 43 | 0 / 0 / 0 | 348 | Silos jump to 80 civs (4 lines) |
| `1940.4` | 253 | 80 (`HOL 80`) | 270 | −263 | **+7** | 63 (56) | 21 (0) | 80c / 8 | 19c / 42 | 0 / 0 / 0 | 354 | Only 19 civs on refs (1 line!) |
| `1940.5` | 253 | 51 (`SOV 44, ITA 7`) | 241 | −262 | **−21** | 63 (63) | 21 (0) | 60c / 5 | 51c / 42 | 0 / 0 / 0 | 372 | **Fall Gelb: `HOL` import drops to 0** |
| `1940.6` | 253 | 51 (`SOV 44, ITA 7`) | 241 | −257 | **−16** | 63 (10) | 21 (0) | 60c / 4 | 47c / 42 | 0 / 0 / 0 | 391 | Still 60 civs on silos; 0 refs finished Apr–Jun |
| `1940.7` | 264 | 52 (`SOV 44, ITA 8`) | 250 | −252 | **−2** | 66 (32) | 22 (0) | 20c / 2 | 104c / 41 | 0 / 0 / 0 | 416 | Silos almost done; 6 ref lines funded |
| `1940.8` | 275 | 47 (`SOV 34, ITA 8, VIC*`) | 253 | −407 | **−154** | 69 (21) | 23 (0) | 20c / 1 | 154c / 40 | 0 / 0 / 0 | 529 | **MIL surge (+113 active); dem +155** |
| `1940.9` | 275 | 42 (`SOV 34, ITA 8`) | 248 | −468 | **−220** | 69 (54) | 23 (0) | 0c / 0 | 189c / 40 | 0 / 0 / 0 | 531 | All 16 silos done; 10 ref lines funded |
| `1940.10` | 296 | 42 (`SOV 34, ITA 8`) | 264 | −502 | **−238** | 74 (43) | 25 (0) | 0c / 0 | 192c / 38 | 0 / 0 / 0 | 533 | **Peak deficit −238** (100% on armor lines) |
| `1940.11` | 350 | 42 (`SOV 34, ITA 8`) | 305 | −526 | **−221** | 87 (33) | 30 (0) | 0c / 0 | 200c / 33 | 0 / 0 / 0 | 538 | First post-silo ref wave lands (+5) |
| `1940.12` | 361 | 39 (`SOV 34, ITA 8`) | 310 | −513 | **−203** | 90 (33) | 31 (0) | 0c / 0 | 204c / 32 | 0 / 0 / 0 | 542 | Peak vanilla ref effort: 204 civs / 11 lines |
| `1941.1` | 394 | 39 (`SOV 34, ITA 8`) | 335 | −498 | **−163** | 98 (43) | 34 (0) | 0c / 0 | 202c / 29 | 0 / 0 / 0 | 544 | `WA_AI_CONFIG_PC_is_disabled` lifts today |
| `1941.2` | 536 | 39 (`SOV 34, ITA 8`) | 441 | −504 | **−63** | 134 (63) | 37 (0) | 0c / 0 | **138c** / 26 | **33 / 91c / 1 (1%)** | 556 | **`sup_rubber` (+2/ref) done**; PC steals 91c |
| `1941.3` | 578 | 45 (`SOV 40, ITA 8`) | 479 | −500 | **−21** | 144 (52) | 40 (0) | 0c / 0 | **132c** / 23 | **30 / 96c / 1 (1%)** | 556 | PC ref stalled (`0` civs, `stall=4`) |
| `1941.4` | 605 | 45 (`SOV 40, ITA 8`) | 499 | −514 | **−15** | 151 (148) | 42 (0) | 0c / 0 | **142c** / 21 | **28 / 96c / 1 (1%)** | 569 | PC built 77 rails + 1 air + **0 refs** |

*\*Note on `VIC` (`1940.8`–`1940.11`):* **MEASURED** in exporter `VIC`'s `resources/export` block: a 5-civ `50.0` rubber deal to GER exists in `1940.8`–`1940.11`, while GER's `resources.imported.rubber` equals `47` in `1940.8` and `42` (`= SOV 34 + ITA 8`) in `1940.9`–`1940.11`. **DERIVED**: overseas Indochina rubber delivered only `5` in Aug and `0` in Sep–Nov (Allied sea interdiction/route loss), disappearing entirely by `1940.12`.

---

## 3. Detailed Cause-by-Cause Evidence

### 3.1 Ruled-Out Hypotheses (All **MEASURED**)

1. **Refinery deactivation (`_economy_fatigue.txt`)**: **NOT a cause.**
   - `savegame.py buildings GER --match synthetic_refinery` across all 16 saves shows `synthetic_refinery_inactive` absent (`0`) in every month.
   - `savegame.py decisions GER` shows `coal_shortage_ai count=1` (unchanged across `1940.1`–`1941.4`), consistent with GER's `+10,247` coal surplus (`1940.1`).
2. **Rubber tech / focus / industrial concern lag**: **NOT a cause.**
   - By `1940.1.1`, GER had completed `GER_four_year_plan`, `GER_autarky`, `GER_nationalize_synthetic_industries` (+10 instant refineries), `GER_invest_in_ig_farben`, `GER_coal_liquidization`, `GER_monowitz_buna_werke` (+1 rubber/refinery), and `GER_synthetic_breakthroughs`, and had `ig_farben` active in `politics/ideas`.
   - Tech completions (**MEASURED**): `synth_oil_experiments` (`1936.1`), `rubber_processing` (`1937.3`), `improved_rubber_processing` (`1939.4`), `advanced_rubber_processing` (`1939.11` — 14 months ahead of its 1941 `start_year`), and `superior_rubber_processing` (`1941.1` — 24 months ahead of its 1943 `start_year`, adding `+2` rubber/refinery and jumping rubber production from `394` → `536` in one month).
3. **Lack of vanilla refinery queueing (`WA_AI_C.2`)**: **NOT a lack of queued levels — it was queue ORDER.**
   - `wa_tlm_sq_adds_by_type` (**MEASURED**): `[1] = 60` (MIC), `[3] = 50` (REF), `[8] = 16` (SILO), all added by `wa_tlm_sq_last_t = 24` (`1938.1`). GER ALREADY had `45` synthetic refinery levels sitting in `production/general_lines` on `1940.1.1`!

### 3.2 Primary Cause #1: `WA_AI_C.1` / `WA_AI_C.2` Placed 16 Fuel Silos Ahead of 39 Synthetic Refineries

- **MEASURED (`events/WA_AI_construction.txt:1247-1365`, `common/scripted_effects/WA_KDE_AI_effects.txt:31,60`)**:
  - `WA_AI_C.0` (`1936.1.1`): queues `50 MIC`.
  - `WA_AI_C.1` (`1937.1.1`): queues `10 MIC`, then **only 3 `WA_AI_queue_REF`** (lines `1272-1274`), then **16 `WA_AI_queue_SILO`** (lines `1277-1292`).
  - `WA_AI_C.2` (`1938.1.1`): queues `12 + 35 = 47 WA_AI_queue_REF` (lines `1312-1359`), then `2 AA` per core state.
- **MEASURED (prewar saves `1938.1`–`1939.12` + `1940.1`–`1940.9`)**:
  - Because `WA_AI_queue_REF` (`common/scripted_effects/WA_AI_CONSTRUCTION_queue_functions.txt:403-436`) spreads lines breadth-first, `WA_AI_C.1`'s 3 REF calls opened only **3 state lines** (`st=42, 51, 799`).
  - When `WA_AI_C.2` ran on `1938.1.1`, 8 of its 47 calls merged onto those 3 existing `1937.1.1` lines (`st=42 amt=3, st=51 amt=4, st=799 amt=4` = 11 pre-silo levels), while the remaining **39 refinery levels** opened 13 new lines (`st=804, 810, 800, 55, 60, 802, 803, 996, 50, 57, 65, 801, 59`) **behind all 5 `fuel_silo` lines** (`st=42, 51, 799, 800, 55`).
  - Through `1939.1`–`1939.9`, GER only had `36–66` available construction civs (`1939.1`: 66c; `1939.6`: 37c; `1939.9`: 36c), completing only 5 of those 11 pre-silo refineries (`50 → 45` queued).
  - When available civs expanded to `99–125` in `1939.12`–`1940.6`, the remaining 3 pre-silo refinery lines capped out at `60` civs (dropping to `40` by `1940.4`), and the engine reordered the **5 `fuel_silo` lines to `p=0..3`** ahead of `synthetic_refinery`.
  - Result: from `1940.1` to `1940.6`, GER spent **`60 + 51 + 80 + 80 + 60 + 60 = 391` civ-months on `fuel_silo`s** vs only `252` civ-months on refineries, completing **only 3 refineries in 6 months** (`18 → 21`).
  - Only in `1940.7`–`1940.9`, as silos finished (`2 → 1 → 0`) and Western European conquests expanded available civs (`107 → 189 → 204`), did GER commit `104 → 154 → 189 → 204` civs to 6–11 refinery lines. At `18,000 IC` per refinery (`common/buildings/00_buildings.txt:292`, ~100–120 days at 20 civs), those lines only began finishing in `1940.10`–`1941.3`.
- **DERIVED (counterfactual capacity)**: The `16` fuel silos cost `16 × 8,000 = 128,000` base IC = **7.1 synthetic refineries** (`18,000 IC` each). More importantly, shifting silos behind the first ~25–30 refineries would have avoided the `3`-line parallelism cap in `1940.1`–`1940.6`, starting 5–6 parallel refinery lines in `1940.1` instead of `1940.7` (~7–10 extra refineries online by `1940.8`–`1940.10`, worth **+63 to +90 base rubber / +85 to +120 produced / +64 to +90 net rubber** after `limited_exports`).

### 3.3 Primary Cause #2: Fall Gelb Import Loss + Post-France Armored MIL Surge

- **MEASURED (rubber trade)**:
  - `1940.1`–`1940.4`: GER imported `160 → 150 → 140 → 80` rubber overland from **HOL** (at 100% efficiency), keeping net rubber positive (`+40` to `+7`).
  - `1940.5`: Fall Gelb terminated HOL trade (`160 → 0`); GER fell back to overland `SOV (44 → 34)` + `ITA (7 → 8)` = **`51 → 42` rubber/month** (−125 rubber/month vs Jan 1940).
- **MEASURED (demand surge in `production/military_lines`)**:
  - `1940.7`: `416` active MILs (`252` rubber-using MILs, demand `−252`, deficit `−2`).
  - `1940.8`: `529` active MILs (**+113 in one month** after French capitulation/occupation), pushing rubber demand to **`−407` (+155)** and deficit to **`−154`**. Major additions: `tank_ger_medium_chassis_2_3` (`53 → 143` MILs, `93` short) and `tank_ger_light_chassis_aa_2` (`0 → 40` MILs, `40` short).
  - `1940.10`: `533` active MILs, rubber demand **`−502`**, deficit **`−238`**:
    - `tank_ger_medium_chassis_assault_2`: `156` MILs (`0` supplied / `156` deficit)
    - `tank_ger_light_chassis_aa_2`: `75` MILs (`0` supplied / `75` deficit)
    - `tank_ger_medium_chassis_2_3`: `80` MILs (`73` supplied / `7` deficit)
    - Aircraft lines (`Bf 109` 75, `Ju 87` 25, `Ju 88` 14, `He 111` 14, `Do 17` 12) sat above armor in production priority and received 100% rubber; **100% of the `−238` rubber deficit hit GER's armored vehicle production**.
  - `1941.1`: `544` active MILs, rubber demand `−498`, deficit `−163` — all `163` on `tank_ger_medium_chassis_assault_2` (`211` MILs, only `48` supplied).

### 3.4 Amplifying Factor: `limited_exports` 25% Export Drain

- **MEASURED**: GER remained on `limited_exports` throughout `1940.1`–`1941.4`, sending **`25%` of domestic rubber (`69 → 98` rubber/month in `1940.8`–`1941.1`)** into `to_export` (`21–54` actually exported to ITA/HUN/ROM/FIN) while suffering `−154` to `−238` deficits.
- **MEASURED (`common/scripted_triggers/WA_AI_LAW_triggers.txt:2092-2129`)**: `WA_AI_can_take_closed_economy` blocks GER from `closed_economy` unless `has_completed_focus = GER_death_before_defeat` AND `surrender_progress > 0` (late-war defensive collapse). Note: keeping GER on `limited_exports` intentionally supplies Axis minors (ITA/HUN/ROM/FIN bought `21–148` GER rubber across `1940.8`–`1941.4`), so changing this law is a faction-wide trade-off.

### 3.5 Why PC Had 0 Projects in 1940 — And Why PC's Refinery System Is Structurally Broken When Active

1. **Exact 1940 PC disable gate — MEASURED (`common/scripted_triggers/WA_AI_CONFIG.txt:1589-1620`, lines `1615-1619`)**:
   ```pdx
   AND = {
       tag = GER
       is_historical_focus_on = yes
       date < 1941.1.1
   }
   ```
   - Read by BOTH `events/WA_AI_misc.txt:140` (`WA_AI_background.1`, MTTH 2 days, gates `WA_AI_priority_construction_strategies` -> `WA_AI_build_refinery_resource_shortage_rubber`) AND `common/on_actions/WA_AI_misc_on_actions.txt:134` (`on_weekly`, gates `WA_AI_PC_assign_factories`, `WA_AI_PC_update_project_progress`, `WA_AI_PC_railway`).
   - Added intentionally in commit `79555793` ("GER AI build improvements: Disable PC until 1941") to keep PC from siphoning GER's pre-1941 build queue.
   - Because `WA_AI_priority_construction_strategies` never ran before `1941.1.1`, `wa_ai_resource_rubber_shortage_months` was absent in all `1940.1`–`1941.1` saves and jumped to `3` within ~6 days of `1941.1.1` (`WA_AI_background.1` fires with `MTTH = 2 days`, so despite its `_months` suffix the counter reaches `3` in ~6 days, not 3 months).

2. **What happened when PC unlocked on `1941.1.1` — MEASURED (`savegame.py pc/tlm GER` + `general_lines`)**:
   - PC immediately queued 33 projects (`1941.2`: 23 railways, 3 air bases, 3 radars, 2 infra, 1 naval base, **1 `synth_refinery(8)`** in state 62) and seized **`91–96` civs** (`wa_tlm_pc_avail_share_pct = 39.7%–42.1%`).
   - This **cut GER's vanilla `synthetic_refinery` active civs from `202` (`1941.1`) → `138` (`1941.2`) → `132` (`1941.3`) → `142` (`1941.4`)** — a **`−64` civ (−32%) loss** in actual refinery build rate!
   - Meanwhile, through `1941.4.1`, PC completed **78 projects: 77 railways + 1 air base + `0` synthetic refineries** (`wa_tlm_pc_built_by_type`: `[13]=77, [2]=1`).
   - GER's single PC `synth_refinery(8)` (id=6, state 62, cost `18,000`) got 20 civs for ~1 day in `1941.2` (`17851/18000` = **`1%`** done), and then sat at **`0` civs** in `1941.3` (`stall=4`) and `1941.4` (`stall=3`), stuck at **`1%`** for 3 months!

3. **Three structural bottlenecks in PC's refinery path (`WA_AI_CONSTRUCTION_PRIORITY_strategies.txt:159-220`, `WA_AI_CONSTRUCTION_queue_functions.txt:999-1028`, `WA_AI_CONSTRUCTION_PRIORITY_core.txt:259-269,438-544,973-1010`, `common/script_constants/wa_ai_pc.txt:65-97`)**:
   - **Bottleneck 1 — Priority starvation (`prio.strategic = 250`)**: `wa_ai_pc.txt:65-97` ranks `strategic (250)` **below** `rail_connect (1100)`, `rail_war (1000)`, `rail_prewar (500)`, `air_front (350)`, and `air_basing (300)`. Any country actively building Barbarossa/frontline railways + theatre airbases fills its entire 90–100 civ PC budget before reaching priority `250`.
   - **Bottleneck 2 — Overtake-lane reset bug for expensive (`18,000 IC`) buildings**: The 12-week anti-starvation overtake lane (`WA_AI_CONSTRUCTION_PRIORITY_core.txt:438-544`) grants 20 civs for **one week** (~`1,050 IC` ≈ **6%** of an 18,000-IC refinery), and then `WA_AI_PC_update_project_progress` (`core.txt:1000`) unconditionally executes `set_variable = { WA_AI_PC_stall_weeks^_project_id = 0 }`, forcing another 12 weeks of starvation before the next 1-week grant. **DERIVED**: A starved refinery relying on the overtake lane needs `~17 grants × 13 weeks ≈ 221 weeks (~4.2 years)` to complete ONE level!
   - **Bottleneck 3 — `_project_queue_max = 1` (`WA_AI_CONSTRUCTION_queue_functions.txt:1009`)**: Hard-caps PC to **1** concurrent synthetic refinery (max 20 civs = ~3 refineries/year even if 100% funded), regardless of deficit severity (`−20` vs `−240`).

---

## 4. Setup-Agnostic Check (ITA / JAP / SOV / Ahistorical Majors)

| Country / Scenario | Evidence | Behaviour of `WA_AI_build_refinery_resource_shortage_rubber` & PC |
| --- | --- | --- |
| **Ahistorical GER** (`is_historical_focus_on = no`) | **DERIVED** from `WA_AI_CONFIG.txt:1615-1619` | `PC_is_disabled` does **not** hold once GER is at war (`has_war = yes`), so PC turns on immediately at war start and siphons `40%` of available civs from `WA_AI_C.1/C.2` refineries into railways/radar/airbases while PC's own refinery starves at prio `250` / `qmax = 1`. |
| **JAP** (`1941.4`, `1942.6`) | **MEASURED** (`savegame.py pc/resources JAP`) | Coal surplus (`+697`, `0` imported), so PC refinery fired — and sat in JAP's PC queue for **`13` months** (`age_m = 13`, `74%` done, `stall = 6`, `0` civs) behind 5 `rail-war` railways! JAP only stayed rubber-positive via scripted `WA_AI_C.11` (20 vanilla REFs) and SEA conquest (`+2877` rubber by `1942.6`). |
| **ITA** (`1941.4`, `1942.6`) | **MEASURED** (`savegame.py pc/resources ITA`) | Rubber effective `−30.6` in `1942.6`, but coal is `−599` domestic / `1778` imported -> deliberately blocked by `resource_imported@coal < 20` (`strategies.txt:207`). Sound design: building 60-coal refineries on imported coal worsens blockade drag. |
| **SOV** (`1941.4`, `1942.6`) | **MEASURED** (`savegame.py pc/resources SOV`) | `queue = 0` in `1941.4` (pre-Barb) — and **incidental observation**: `queue = 0` STILL in `1942.6` during Barbarossa because `WA_AI_CONFIG_PC_is_disabled` (`WA_AI_CONFIG.txt:1601-1609`) has `any_enemy_country = { is_major = no }`, which is TRUE whenever Axis minors (ROM/HUN/FIN) are in the war alongside GER! (Separate subject; do not fold into this fix.) |
| **Any coal-rich unscripted / ahistorical major** (e.g., ENG/USA/ahistorical GER without `WA_AI_C.2`) | **DERIVED** from `strategies.txt:159-220` + `queue_functions.txt:999-1028` | Has **no** vanilla `WA_AI_queue_REF` fallback (only scripted `WA_AI_C.1/C.2/C.5/C.11` and `WA_AI_overext_substitute_MIC` exist), so it depends wholly on PC's `synth_refinery(8)` — which is capped at `qmax = 1` and starved at prio `250`. |

---

## 5. Concrete Fix Options & Trade-offs

### Option A — Reorder GER's `WA_AI_C.1` / `WA_AI_C.2` Build Queue (Fastest, Highest Impact for Historical GER)
- **Where**: `events/WA_AI_construction.txt:1247-1365` (`WA_AI_C.1` and `WA_AI_C.2`).
- **Change**: Move at least 12–18 `WA_AI_queue_REF` calls **ahead of** the `16 WA_AI_queue_SILO` calls (or split silos: e.g. `15 REFs → 8 SILOs → 35 REFs → 8 SILOs`, or put all 16 silos after the first 25 REFs so `WA_AI_queue_REF` opens 6–8 parallel lines in `1939`–`1940.1` instead of being bottlenecked to 3 lines behind 5 silo lines).
- **Expected effect (DERIVED)**: Eliminates the `1940.1`–`1940.6` `391` civ-month silo block on refineries; puts **~7–10 extra synthetic refineries online by `1940.8`–`1940.10`** (`+64` to `+90` net rubber) and brings the full 50-refinery build forward by ~4–5 months, cutting the `1940.8`–`1940.12` deficit roughly in half (and shortening its duration by ~2–3 months) without touching PC or Axis minor exports.
- **Trade-offs / risks**: GER's fuel storage cap rises more slowly in `1940.1`–`1940.8` (less fuel stockpiled before Fall Gelb/Barbarossa; verify GER fuel reserves in `1940.5`–`1941.6` before choosing how many silos to defer). Country-specific (historical GER only; does not solve the generic PC refinery starvation).

### Option B — Fix PC Refinery Starvation & Throughput (Setup-Agnostic, Helps JAP, Ahistorical GER, & Late-War Majors)
- **Where**:
  1. `common/scripted_effects/WA_AI_CONSTRUCTION_PRIORITY_core.txt:438-544` (or `common/script_constants/wa_ai_pc.txt:96`): Either give severe shortage-driven refineries (`resource@rubber < -50` or deficit `> 20%`) a dedicated **reservation lane** (like the existing `WA_AI_PC_air_basing_reserve` 20-civ lane in `core.txt:547-662`) OR latch an overtaken project in the aging lane until completion (or N weeks) instead of resetting `stall_weeks = 0` after 1 week.
  2. `common/scripted_effects/WA_AI_CONSTRUCTION_queue_functions.txt:1009`: Scale `_project_queue_max` for `WA_AI_priority_queue_synthetic_refinery` from `1` to `2`–`3` when severe rubber deficit holds (e.g., `resource@rubber < -80` and `num_of_civilian_factories > 150`).
- **Expected effect (DERIVED)**: Stops PC refineries from stalling at `1%` (GER `1941.2`–`1941.4`) or taking 13+ months (JAP `1941.4`); gives any coal-rich ahistorical or late-war major a real ~40–60 civ synthetic rubber response (~6–9 refineries/year).
- **Trade-offs / risks**:
  - **Does NOT fix historical GER in `1940.8`–`1940.12` by itself**, because `WA_AI_CONFIG_PC_is_disabled` disables PC for GER until `1941.1.1` (and lifting that disable in 1940 would still let Barbarossa/Western railways siphon civs from GER's vanilla refinery queue unless railways are also gated!).
  - Adds a 20–40 civ reservation ahead of `rail_war` during severe rubber shortages — must be gated narrowly (e.g. deficit > 20% AND coal surplus > 150) so it does not starve critical Barbarossa/corridor railways on small economies.

### Option C — Vanilla-Queue Reactive Fallback (Setup-Agnostic Complement to Option A)
- **Where**: `common/scripted_effects/WA_AI_CONSTRUCTION_PRIORITY_strategies.txt:159-220` or a separate `WA_AI_background.1` / monthly construction hook OUTSIDE `WA_AI_CONFIG_PC_is_disabled`.
- **Change**: When a country has a severe rubber deficit (`WA_AI_rubber_resource_shortage = 3`, `resource@rubber < -50`), domestic coal (`resource@coal > 50`, `resource_imported@coal < 20`), and `has_tech = synth_oil_experiments`, trigger a bounded vanilla `WA_AI_queue_REF` burst (if not already covered by `WA_AI_committed_REF`), independent of PC enablement.
- **Expected effect (DERIVED)**: Gives even PC-disabled countries (historical GER 1940, pre-war USA, SOV) a setup-agnostic refinery response without enabling PC railways.
- **Trade-offs / risks**: Vanilla `add_building_construction` appends to the **BOTTOM** of `general_lines`, so for GER in `1940` (which ALREADY had `45` REF levels in `general_lines` ahead of `52` AA), appending more REFs at the bottom does **zero** until the existing queue finishes! Useful only for countries with empty/short queues (not GER 1940).

### Option D — Address Demand Side (Companion to Lever #1 / Armor MIL Allocation)
- **MEASURED**: `100%` of GER's `−238` rubber deficit in `1940.10` (`156` `medium_chassis_assault_2` + `75` `light_chassis_aa_2` + `7` `medium_chassis_2_3`) came from dumping `+113` conquered MILs into rubber-using tank chassis lines right after Fall of France.
- **Interaction**: If Lever #1 / production balance moderates GER's sudden `1940.8`–`1940.10` spike of `311` MILs on rubber-consuming tank lines (or pairs with Option A's earlier refinery build), the `1940.8`–`1940.12` rubber crunch closes from BOTH supply and demand sides simultaneously.

### Recommended Combination
1. **Option A** (`events/WA_AI_construction.txt:1272-1359`) for **immediate historical GER relief** (re-order `WA_AI_C.1`/`C.2` so refineries are not trapped behind 16 fuel silos in `1940.1`–`1940.6` — verify fuel stockpile impact first).
2. **Option B** (`WA_AI_CONSTRUCTION_PRIORITY_core.txt` overtake/reservation lane + `WA_AI_CONSTRUCTION_queue_functions.txt:1009` severe-shortage `qmax`) for **setup-agnostic PC refinery viability** (fixes GER `1941+`, JAP, and ahistorical majors).
3. **Do NOT simply remove GER from `WA_AI_CONFIG_PC_is_disabled` for 1940** — **MEASURED** in `1941.1` → `1941.2`, turning PC on without fixing PC's railway-vs-refinery priority **cuts** GER's refinery civs (`202 → 138`) while delivering `0` PC refineries!
