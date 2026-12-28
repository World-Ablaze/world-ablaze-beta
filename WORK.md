# WORK — subjects

One SUBJECT = one intended behaviour, named by a stable slug. Everything attaches to it:
commits, code comments (`# [slug] ...`), console harness, campaign probe. Rules:
`AGENTS.md § Subjects and sessions`. Enforced by `python tools/check_worklist.py`.

- **Admission**: a subject enters only if (a) the owner asked for it, or (b) it rests on a
  MEASURED symptom (save, playthrough report) about MOD behaviour. Meta-work (tooling, docs,
  checker, skills): never without an explicit owner request. Default = do not add; mention
  in one line at end of session.
- **One session = one subject.** At most **4** subjects in OPEN (WIP-LIMIT).
- **States**: `OPEN` → `SHIPPED-UNTESTED` → `TESTED` → `CAMPAIGN-OK` → `CLOSED`; or `PARKED`.
  A criterion met once = closed; a regression reopens from the symptom. The FUNDAMENTAL items
  (`.claude/skills/wa-campaign-checklist/references/checklist.md`; F2/F5/F6/F8/F9 since the
  2026-08-27 pruning) remain the safety net.
- `SHIPPED-UNTESTED` means: code committed, the owner has NOT run the console harness.
  Older than 3 days = checker ERROR (`UNTESTED-STALE`). Paste the harness output here to
  move to `TESTED`.
- Heading format (parsed by the checker): `### <slug> — <STATE> (<YYYY-MM-DD>)`.
- Detailed probes of subsumed R-items: `documentation/archive/CHECKLIST_R_ARCHIVE.md`
  (frozen copy, not checked).

## OPEN

### capital-refits — OPEN (2026-12-22)
- 2026-12-23 · `64f1aa8d` · **NOT CHECKED** — **DERIVED** The [optimization sample](scratchpad/optimization-live-64f1aa8d.md) reconciles Italian ship losses through October 1940. It does not verify refit substitutions or charges.
- Owner request (2026-12-22): test 1936 British capital ship refits by name on historical completion dates.
- **MEASURED** `WA_AI_Capitals.301–330` in `events/WA_AI_Capitals.txt` use the yearly calendar and the capital system's historical AI gate. See [evidence and test plan](scratchpad/wa-capital-refits.md).
- **DERIVED** Script simulation passed 540 isolated cases. Reversed fallback order replaces a sister, making live verification essential.
- **MEASURED** Owner console results from `game.log`, 2026-12-22, 1936.1.1.12. Same six results for the original Haiti launch (722752df) and direct AIU launch (08682e7f). Both runs had scopes 1 1 1 1 0 and queue 0/1. The second run overwrote the first set of saves.
  ```text
  .5 Missing   refit : stage=2 removed=0 billed=0 before=300 after=300 AIU=0 HAI=0
  .7 Wrong     refit : stage=2 removed=0 billed=0 before=300 after=300 AIU=0 HAI=0
  .6 Warspite  refit : stage=2 removed=1 billed=1 before=300 after=300 AIU=0 HAI=0
  .6 Repulse   refit : stage=2 removed=1 billed=1 before=300 after=300 AIU=0 HAI=0
  .6 Kent      refit : stage=2 removed=1 billed=1 before=300 after=300 AIU=0 HAI=0
  .6 Furious   refit : stage=2 removed=1 billed=1 before=300 after=300 AIU=0 HAI=0
  ```
- **MEASURED** `refit_test_5.hoi4` and `refit_test_7.hoi4` retain all 300 IDs. Nelson changed fleet (accepted). `refit_test_6.hoi4` has four replacements, all 50 modules, and 113 penalty days. Britain lost 3,901 available manpower, Furious's 30 aircraft moved ashore. Owner accepts the British crew cost. No refund or manpower recovery test required.
- **MEASURED** Direct AIU launch retest (08682e7f). All five saves show the level 1 AIU port, empty helpers and 300 UK ships. All four marker designs have matching hulls in .6. No refit-related errors in the current `error.log`. At 1936.1.2.08, 20 hours after .6, `refit_test_6_next_day.hoi4` retains all four replacements in reserve, 112 penalty days and 0/50 aircraft on Furious. All 30 aircraft remain ashore. Scheduled wartime selection is still untested.
- **MEASURED** `refit_test_6_next_weeks.hoi4` (1936.1.20.07) has 18 fighters and two naval bombers on Furious in reserve. All 60 carrier close-support aircraft are ashore in Gloucestershire, including the fleet-wide reduction of 10 on Furious.
- **MEASURED** Owner correction to `WA_AI_Capital_Ship_effects.txt` retains the base hull's three 40.6 cm batteries on Nelson and Rodney. **DERIVED** The refit estimate is now 3,187 IC per ship, verified offline in both ship orders. This class was outside the live positive probe.
- **MEASURED** Owner-requested split (2026-12-22). The 30 ship-specific sequences now live in `events/WA_AI_Capitals.txt`. Six shared classes have one helper each in `WA_AI_Capital_Ship_effects.txt`. Four single-ship designs are in their own events. The previous live results predate the split.
- **DERIVED** All 540 offline scenarios passed. **ASSUMED** Owner retest pending. On a fresh disposable 1936 start with historical AI and Britain AI-controlled, run `event wa_test_capital_queue.5 ENG`, .7 and .6 from separate reloads. Paste the results here. Expect two safe rejections and four named success reports. Reload after .6 because it fires real one-shot events.
- **MEASURED** [Observer campaign 321be3c4](scratchpad/wa-capital-refits.md#observer-campaign-through-june-1941), 65 monthly saves. On 1936-04-30, `error.log:86-87` records two rejected moves for HMS Repulse. `game.log:31` reports Britain 316 to 315. All 62 subsequent snapshots through June 1941 show Repulse #109 stranded in AIU and marker #3028 in Haiti. All 18 due events fired, with no replacements.
- **DERIVED** The occupied helpers block the next 17 exchanges in `WA_AI_Capital_Ship_begin_refit`. Reproduce from the April 1936 save with Repulse at sea. The [matched engine and map checks](scratchpad/wa-capital-refits.md#why-the-repulse-transfer-failed) show neutral strait rules cut off AIU's route home. Compare the same pre-event position with only St George's Channel opened to verify the incident.
- **MEASURED** Owner ran `event wa_test_capital_queue.8 ENG` in campaign 321be3c4, 1941-06-01 02:00. `game.log:1092-1099` and one refused Repulse move in `error.log:1961`.
  ```text
  who   : THIS = United Kingdom   ROOT = United Kingdom   FROM = United Kingdom
  scope : always=1  I-am-ROOT=1  I-am-THIS=1  ROOT-scope-usable=1  control-false=0
  STOP if the scope line differs from 1 1 1 1 0. Check scope with event wa_iso.3.
  Repulse start  AIU=1 HAI=1
  Repulse control  access=0 AIU=1 HAI=1
  Repulse retry  access=1 AIU=0 HAI=2
  Repulse PASS  Transfer succeeded with British access. Verify HMS Repulse in Haiti.
  Repulse cleanup  Military access cleared. Reload without saving.
  ```
- **DERIVED** Immediate British access was sufficient for this stranded ship. Scheduled refits, fallback recovery and a second event with clear helpers still need a live test.
- **MEASURED** [Temporary access](scratchpad/wa-capital-refits.md#temporary-access-during-scheduled-refits) added to all four marker paths and cleanup in `WA_AI_Capital_Ship_effects.txt`. **DERIVED** All 7,680 access combinations and 540 prior offline cases passed. **ASSUMED** Live verification of the scheduled exchange and Haiti recovery remains pending.
- **MEASURED** [Observer campaign fd72133a](scratchpad/wa-capital-refits.md#access-fix-observer-campaign-fd72133a) through July 1, 1938. All nine due replacements match name, date, hull and 128 modules. All 29 helper checks show empty navies and no access left. **DERIVED** The Repulse and Cumberland sequence passed. Monthly snapshots cannot isolate every charge. Wartime rejection and recovery remain open.
- **MEASURED** [June 1941 check](scratchpad/wa-capital-refits.md#june-1941-follow-up) of fd72133a. All 18 events fired. Seventeen replacements matched all 237 fitted slots. Queen Elizabeth sank on July 13, 1940. Her February 1941 event staged without replacing any sister. Exeter completed afterward. The 36 monthly snapshots since July 1938 show both helpers clear of ships and British permissions. **DERIVED** No charge for the sunk ship. Recovery after a refused transfer remains unverified.
- Owner request (2026-12-23): extend the capital refits to USA, JAP and ITA from the old master designs.
- **MEASURED** [Schedule, sources and console checks](scratchpad/wa-capital-refits-usa-jap-ita.md) for 88 one-shot events in `WA_AI_Capitals.txt`, .401-442, .501-533 and .601-613. No new hulls. The same two helpers and dockyard calculation serve all four countries.
- **DERIVED** All 47 fits passed module and slot checks. All 88 calendar calls have matching ship, country and offset. Offline simulation passed 1,584 isolated cases and 22,528 access combinations plus the British regression tests.
- **MEASURED** [Observer campaign fde73f3c](scratchpad/wa-capital-refits-usa-jap-ita.md#observer-campaign-fde73f3c), 1940-11-01. All 40 scheduled names, dates, hulls and 541 installed modules matched. AIU and Haiti empty without residual access in 58 monthly observations. Five Italian ships replaced together. Individual charges not all isolated. Owner console retest still pending.
- **MEASURED** Yorktown 1/90 and Akagi 22/90 in November with original wings ashore. Furious recovered aircraft before sinking in June. **DERIVED** Carrier refits risk prolonged air group disruption. Queen Elizabeth, Royal Sovereign and Ramillies are sunk ahead of their 1941 refits. Check sister IDs and penalties.
- **MEASURED** Owner follow-up (2026-12-23). [Launch names and helper checks](scratchpad/wa-capital-refits-usa-jap-ita.md#aiz-helper-and-launch-checks). `WA_AI_Capitals.txt` now names the designs for Hiei and 50 Casablanca launches. This version used AIU and DOM (state 319). **ASSUMED** Live checks of both launches, rejected transfers and access cleanup are pending.
- **MEASURED** Owner request (2026-12-23). [Historical Hard pairs](scratchpad/wa-capital-refits-usa-jap-ita.md#historical-hard-pairs) in `WA_AI_Capitals.txt` and `WA_AI_Capital_Ship_effects.txt`. New launches double on Historical Hard. Each eligible refit targets surviving ships by name and charges once for the pair. **ASSUMED** Owner verification with `event wa_test_capital_queue.8 USA` is pending.
- **MEASURED** Owner request (2026-12-24). [AIZ replaces DOM](scratchpad/wa-capital-refits-usa-jap-ita.md#aiz-helper-and-launch-checks) in all 118 refit events, shared effects and console checks. **ASSUMED** AIZ console retests remain pending.
- **DERIVED** [Observer 51da9a0a](scratchpad/wa-capital-refits-usa-jap-ita.md#observer-campaign-51da9a0a), Historical Normal through March 1, 1939. All 22 refits and 21 scheduled launches matched. **MEASURED** AIU and AIZ empty with no residual access in 38 monthly saves. Akagi remained empty for six months after refit. Its former wing was ashore.
- **DERIVED** [May 1940 follow-up](scratchpad/wa-capital-refits-usa-jap-ita.md#may-1940-follow-up). All 33 refits, 34 calendar launches and Hiei matched. **MEASURED** Both helpers clear across 52 saves. Akagi had five aircraft on May 1, Furious had 35.
- **DERIVED** [July 1943 follow-up](scratchpad/wa-capital-refits-usa-jap-ita.md#july-1943-follow-up). All 68 surviving targets refitted. Nine sunk targets skipped without a sister disappearing. **MEASURED** Both helpers empty in 90 saves. All 76 fired launches produced ships. Four Essex-class carriers lacked two anti-aircraft mounts each. No US conversion decisions recorded.
- **MEASURED** Corrected both Essex anti-aircraft defaults in `ship_hull_carrier.txt` lines 4379-4380. **DERIVED** All 12 fitted defaults match their slots and `usa_carrier_6` unlocks both corrected mounts. **ASSUMED** A fresh in-game Essex launch remains unverified.
- Closed when: the owner confirms no substitution or cost for absent names or wrong hulls, one replacement per eligible survivor, one penalty per successful event including paired launches and refits on Historical Hard, both helpers empty, safe recovery after a refused transfer at sea with the next scheduled refit still working, and a dated wartime test with a sunk target leaves its sister intact.
### italian-sub-raiding — SHIPPED-UNTESTED (2026-12-22)
- Owner request after the Atlantic raiding report from 156. Keep Italian submarines in the
  Mediterranean until Italy's side takes Gibraltar or Suez.
- **MEASURED** `map/adjacency_rules.txt` links the AI decision to both Gibraltar crossings.
  At enemy Gibraltar the only permitted traffic is submarines. The new decision disables that
  passage for an Italian homeland AI at war until its side holds 118 or 923. See military spec §27.
- **DERIVED** The two-way rule can strand submarines already outside. Neutral passage stays
  open to avoid blocking trade. Libya and the existing German restriction are independent.
- **ASSUMED** Actual route selection and the time until a changed strait is used need observation.
  Cold boot in observer mode, run `event wa_nid.1 ITA` and paste the Strait line with scope 1 1 1 1 0.
  Check both exits, the last loss and existing Atlantic boats. Compare a non-Italian AI via `event wa_nid.2`.
- Closed when: enemy Gibraltar stops new Italian submarine crossings while neither exit is held,
  either friendly capture lifts the extra restriction, losing both restores it, and unrelated traffic
  keeps its original access. Verify the map and submarine missions alongside the decision.

### libya-sea-access — SHIPPED-UNTESTED (2026-12-22)
- **MEASURED** Playthrough report from 156, screenshot at 11:04. The player reported zones 29
  and 269 blocked and no supply reaching Libya in late 1940. No campaign save or build supplied.
- **MEASURED** The generated lost-sea decision (+500) and the separate Axis precaution (+100)
  now exempt 29 while an Italian homeland power or its subject controls a playable Libyan tile.
  See `documentation/WA_AI_MILITARY_SYSTEM.md` §27. No change to 269 or raiding.
- **DERIVED** From the map and subject setup, the request “if they own any tiles in libya”
  includes the starting subject and a last province in a contested state. Mine covers it because
  control of any of the 61 playable provinces qualifies. Paper ownership alone does not.
- **MEASURED** Map adjacency from `map/provinces.bmp` and strategic regions 29/269 puts the
  level-4 Tripoli port (1149) on 29 via 14028 and the level-1 port (9980) on 269 via 5733.
  The sea-control, home-defense and landing-support generators all pass `--check`.
- **ASSUMED** Convoy recovery and fleet exposure need a campaign check. Cold boot, use
  `event wa_nid.1 ITA` after a monthly pulse and paste the Libya line here. Require scope 1 1 1 1 0.
  Check direct and subject control with inferior=lost29=Axis=1, then last loss and a non-Italian
  control via `event wa_nid.2`. Inspect the supply route to a working Tripoli port in observer mode.
- Closed when: both avoid29 and Axis29 read 0 under protection, revert to their original conditions
  on loss, avoid269 still follows inferior AND lost269, and a convoy delivers supply through 29
  with 269 avoided. A missing port or convoy pool makes the traffic check inconclusive.

### competitive-ai-setup — SHIPPED-UNTESTED (2026-12-21)
- 2026-12-23 · `64f1aa8d` · **MEASURED** June 1941 active/requested Soviet T-50 factories were 5/5 versus 359/359 in `227f963b`. Support equipment was 28/28 versus 2/2. **DERIVED** [Different campaigns](scratchpad/optimization-live-64f1aa8d.md) show the intended direction. The matched replay and console checks remain open.
- Owner experiment (2026-12-23, pending campaign verification). This supersedes the original cancellation values recorded below.
  - **MEASURED** The two WA_AI_PRODUCTION_DEFAULT files for tanks and air now use −100 for the 34 tank and eight aircraft variant penalties introduced as −1000 by 8776ec0d0f, including the scout. Earlier cancellations retain their values.
  - **MEASURED** SOV campaign 227f963b, January 1944, 434 active and 438 requested T-50 factories, 205,729 stored light support tanks, one support equipment factory. Screenshot 3 shows the light support cancellation active.
  - **DERIVED** HOI4 1.20.2.1, 141c31d80 and 141c317e0. A net −100 gives zero demand. Lower totals can reverse a land surplus. Check ordinary light tanks separately for a possible −35 heavy focus overlap.
  - Replay the same July 1940 save twice per version after a cold start. In observer mode compare August and September light support need, requested and active factories, and support equipment. With cancellation active alone, expect zero light support need and no runaway requests. Check closed aircraft and allowed carrier lines alongside the console tests below.
- Owner request (2026-12-21): initial Competitive difficulty AI rules (`WA_AI_DIFFICULTY_is_competitive`, `difficulty` 3–4):
  1. ENG & SOV: no tanks before 1942, heavy tanks ONLY from 1942 (`date > 1941.12.31`, 100% of armor budget on heavy); heavy armor + heavy variants + mechanized + maintenance research stays active before 1942.
  2. JAP, ITA, and all minors: no tanks ever (templates, role_ratio, research, maintenance floors). Disband 1936 OOB tank templates and purge starting tank production lines at `on_startup`.
  3. No AI researches or produces heavy fighters (`medium_fighter_airframe`) or twin-engine attackers (`medium_fighter_multirole_airframe`).
  4. ENG & SOV produce ONLY land fighters until 1942 (carrier planes and air research stay active).
  5. Motorized support for every major AI (adds GER, ITA, JAP), every Commonwealth AI (adds MAL), and every Allied AI (one-way latch without the `> 20` MIL bar).
- Pre-existing bug fixed, **MEASURED** (`WA_AI_CONFIG.txt:573-590`, `PDXSCRIPT_LANGUAGE_NOTES.md:340`): `WA_AI_CONFIG_DIVISIONS_use_armored_divisions` had a vacuous-true `if` inside `OR`, making it TRUE for every country on Competitive. Replaced with explicit `AND` branches.
- Change:
  1. Layer 1 (`WA_AI_CONFIG.txt`): `WA_AI_CONFIG_from_1942` (`date > 1941.12.31`), `WA_AI_CONFIG_DIVISIONS_no_armored_divisions`, `WA_AI_CONFIG_DIVISIONS_heavy_armor_only`, `WA_AI_CONFIG_AIRFORCE_fighters_only` (SOV + ENG before 1942); updated `use_armored_divisions`, `focus_on_light_armor`, `focus_on_medium_armor`, `TEMPLATES_admits_medium_armor`.
  2. Layer 2/3 & Research (`WA_AI_TEMPLATES_triggers.txt`, `WA_AI_PRODUCTION_army_composition.txt`, `WA_AI_PRODUCTION_tanks.txt`, `WA_AI_PRODUCTION_maintenance_triggers.txt`, `WA_AI_RESEARCH_tanks.txt`, `WA_AI_RESEARCH_support.txt`, `WA_AI_PRODUCTION_air.txt`, `WA_AI_RESEARCH_air.txt`): blocked armor bypasses (`>150 MIL` / `mobile_warfare_drive_tech`), added `WA_AI_RESEARCH_plans_armored_divisions`, gated tank chassis maintenance floors (keeping scout/combat cars untouched), added `WA_AI_PRODUCTION_is_heavy_fighter_allowed` (Layer 2), gated land non-fighter `wants_*` (CV lines exempt), and added `heavy_armor_only` to `WA_AI_TEMPLATES_has_motorized_hq` (no 1942 SOV HQ flip).
  3. Layer 4 (`WA_AI_PRODUCTION_DEFAULT_tanks.txt`, `WA_AI_PRODUCTION_DEFAULT_air.txt`, `WA_AI_TEMPLATES_effects.txt`, `WA_production_strategy_effects.txt`, `WA_AI_startup_on_actions.txt`): added `suppress_armor` / `suppress_non_heavy_armor` (`-1000`), added missing air `_CANCEL` blocks (`cas`, `heavy_fighter`, `strategic_bomber`, `transport`), extended one-way `WA_AI_TEMPLATES_update_motorized_support_latch` (called in `on_startup` + `on_monthly`), added `WA_AI_TEMPLATES_disband_competitive_starting_armor` and `WA_AI_PRODUCTION_purge_competitive_starting_lines` after `WA_AI_CAS_start_history_production`.
  4. Focus deadlocks avoided (`australia.txt`, `japan.txt`): added AI-Competitive bypass on `AST_nationalize_daf`, `AST_develop_the_ran_airforce` (attacker tech gate) and `JAP_modernize_the_snlf` (light TD/SPG gate); pure armor leaf focuses on ITA/ENG/CAN/HUN are intentionally skipped by non-armored/heavy-only Competitive AI.
  5. Follow-up audit fixes (2026-12-21, owner-approved Option B + motorized research + Competitive Hard alignment):
     - **Option B (heavy-template support chassis)**: ENG/SOV heavy templates mount `engineer_med_tank` (12), `maintenance_med_tank` (10), and `recon_light_tank` (15) as `essential` equipment. `WA_AI_RESEARCH_needs_{light,medium}_armor` now allow `heavy_armor_only` ONLY while `NOT has_{light,medium}_armor_unlocked` (stop after first unlock: ENG gets `eng_medium_tank_chassis_1` in 1938, SOV gets `sov_medium_tank_chassis_1` in 1938; both already start with light chassis); `sov_light_tank_chassis_2` (BT-7) is hard-gated via `allow = { NOT = { WA_AI_RESEARCH_should_block_bt_medium_branch = yes } }` so Competitive SOV skips BT-7/A-20; `SOV_tank.txt` `tank_sov_medium_chassis_1` (and 3 twins regenerated via `gen_grade_pairs.py`) gets `factor = 10` (`0.1 -> 1.0`, outranking BT-5 `0.144`) on `heavy_armor_only` and fixes `enable` to `has_tech = sov_medium_tank_chassis_1`. Production lifts `-1000` on `light_tank_chassis`/`medium_tank_chassis`, re-enables `build_light_armor` (`+45 - 35 = +10` net in 1942+), and adds `WA_AI_PRODUCTION_should_build_medium_armor_support` (`+20`); maintenance floors stay on `can_maintain_non_heavy_tank_chassis` so frozen support chassis don't pin 10 permanent need-blind MILs.
     - **Motorized support research**: added `WA_AI_CONFIG_DIVISIONS_can_motorize_support = yes` to `WA_AI_RESEARCH_needs_maintenance_company` (`WA_AI_RESEARCH_support.txt`, fixes JAP/ITA `1006`) and `WA_AI_RESEARCH_needs_heavy_artillery` (`WA_AI_RESEARCH_army.txt`, fixes Commonwealth/Allied minor `1005`/`1006`).
     - **Competitive Hard (`difficulty = 4`) parity with Historical Hard (`difficulty = 1`)**: aligned `diff_very_hard_ai` (`00_static_modifiers.txt`) with `diff_easy_ai` (replacing `-0.24`/`-0.72` maluses with full Hard AI bonuses), and switched 6 `WA_AI_DIFFICULTY_is_historical_hard` sites to `WA_AI_DIFFICULTY_has_cheats_enabled` (`WA_AI_PRODUCTION_DEFAULT_army_composition.txt`, `WA_AI_startup_on_actions.txt`, `WA_AI_misc_on_actions.txt`, `100_wa_on_actions.txt`, `WA_reserves_effects.txt`, `_reserves.txt`).
  6. Architecture unification (2026-12-21, owner request "les 5 points"; supersedes the `suppress_armor` / `suppress_non_heavy_armor` / `can_maintain_non_heavy_tank_chassis` / `plans_armored_divisions` names used above):
     - One class decision, `WA_AI_TEMPLATES_can_field_{light,medium,heavy,modern}_armor`, read by templates, `WA_AI_RESEARCH_plans_<class>_armor`, `WA_AI_PRODUCTION_can_maintain_<class>_tank_chassis` and the cancels.
     - 34 per-chassis `WA_AI_PRODUCTION_tank_line_<chassis>_CANCEL` blocks (-1000) replace the `id = armor` category block, which also denied `scout_car_chassis` / `combat_car_chassis` (both `type = armor`, **MEASURED** `tank_chassis.txt`). The old light-support `line_off` (-100) is folded into them.
     - Air: `_CANCEL` added for `small_fighter_interceptor_airframe` and `cv_small_naval_bomber_airframe`; scout `-500` -> `-1000`.
     - Designs opened by a technology that does not unlock them: GER Hummel (non-NSB tech, never opened), POL 40TP-A (TD tech), ENG Crusader CS (plus its turret tech), USA M52 (declared on the M44 type). `check_ai_equipment_names.py` rule `U1-UNLOCK` now guards this.
     - Heavy-only gap closed: 12 component triggers (`WA_AI_TEMPLATES_use_{light,medium,modern}_<variant>_armor`) now read `can_field_<class>_armor`. Before, ENG/SOV from 1942 could fund light / medium tank destroyers and assault guns no heavy template mounts. Medium SPG, medium SPAA and modern SPAA keep their template and production gates open: the heavy template mounts them (**MEASURED** `WA_AI_TEMPLATES_armored_heavy.txt`). Their research stays barred with the class on Competitive ENG/SOV, so they appear only if a focus grants the tech; the template falls back without them.
     - Light-support cap vs floor: the `_CANCEL` stops growth at the 10000 fielded cap, the 5-factory maintenance floor stays armed through it while divisions require the chassis (intended, stated in both headers).
  7. Harness: `common/scripted_effects/WA_TEST_competitive.txt` + `events/wa_test_competitive.txt` (`harness-contract: v1`, `wa_comp.1` / `wa_comp.2`, updated to also verify Option B unlock-gated research, `r_mnt`/`r_hart`, and Competitive Hard `cheats`/`h_out`).
- Regression risk, **DERIVED**:
  - Historical mode (`difficulty < 3`) is NOT unchanged (an earlier note here claimed it was). No Competitive ban fires there, but these shared changes do:
    - air `_CANCEL` at -1000 on any line not kept: CAS, heavy fighter, strategic, transport, interceptor, carrier naval bomber; scout goes from -500 to -1000. Exception, owner ruling 2026-12-22: a country that wants CAS, heavy fighters or transports with 49 MIL or fewer, or interceptors with 20 or fewer, is not cancelled (`WA_AI_PRODUCTION_should_cancel_{cas,heavy_fighter,transport,interceptor}_line`); it gets no reserved factory, as before this subject;
    - USA carrier torpedo bomber, **DERIVED**: the 1-factory 1936 line (`USA_bg_airframe`, `usa_cv_naval_bomber_ad_tech_0`) is cancelled until `usa_cv_naval_bomber_ad_tech_1` (1937), because the USA rung starts there. Same rule as the carrier fighters; to keep the BG-1 line, add `_ad_tech_0` to `tools/air_tech_registry.json`;
    - interceptor at its cap while another land fighter line is open: cancelled instead of left to the engine, like `small_fighter` and `multirole`. Timeline, **DERIVED** (triggers) with the deletion delay **MEASURED** on `[air-budget]`: t0 park >= cap, need goes to -1000; t1 <= 1 month, line gone, the open sibling line still feeds the fighter role; t2 park < 90 % of cap, line reopens at the efficiency base. If no fighter line is open the interceptor is maintained, but only above 20 MIL with a worthwhile interceptor tech; at 20 MIL or fewer it is left to the engine, without the tech it is cancelled;
    - light-support chassis stop goes from -100 to -1000 (past its fielded cap or role end);
    - maintenance company and heavy artillery research open for every `can_motorize_support` country;
    - T-28 design opens on its 1938 chassis tech instead of the 1934 infantry-support tech; the GER / POL / ENG / USA designs above open on their own tech.
  - Competitive mid-war Allied joiners under 20 MIL trigger one infantry template decommission pass when `WA_AI_TEMPLATES_update_motorized_support_latch` sets (one-way latch, accepted design trade-off for Allied motorized support; micro-minors `<= 5` MIL stay on 20w light infantry `1000`).
  - `on_startup` disband/purge runs on new games only (loaded saves rely on `-1000` strategies and disabled maintenance floors).
  - Frozen 1934/1938 light/medium support chassis on 1942+ Competitive ENG/SOV run demand-driven (`+10`/`+20` + `armor +100`, no 5-MIL need-blind floors); if a 1942+ Competitive save shows heavy divisions stalled on light/medium support tanks while heavy tanks are stocked, revisit a capped/small floor.
- Reviews (2026-12-21): initial pass (`wa-architecture-reviewer` CONFLICT + `wa-lessons-reviewer` CONCERNS) and follow-up pass (`wa-lessons-reviewer` initial CONFLICT on SOV T-28 priority / BT-7 leak / 10-MIL floor) — all resolved; final re-check **CLEAR** from both `wa-architecture-reviewer` and `wa-lessons-reviewer`. That CLEAR covers items 1-5 only. Item 6: CONCERNS from both, no CONFLICT; heavy-only variant gap and harness blind spots fixed, USA BG-1 / interceptor-at-cap / light-support floor recorded above as accepted behaviour; second architecture pass found no code defect, only wording in this entry (corrected).
- Verification (owner console, cold boot from a neutral tag e.g. `SWI`, do NOT run after script reload):
  1. New Competitive Normal (`difficulty = 3`) 1936 game: run `event wa_comp.2`, verify `0` `error.log` errors, `scope : 1 1 1 1 0` and `PASS? : arm=1 air=1 mot=1 hard=1` on all 9 tags (`ENG/SOV/GER/ITA/JAP/USA/CAN/MAL/HUN`); confirm ENG/SOV show `has(l=1 m=0) res(l=0 m=1 h=1)`, JAP/ITA/CAN/MAL show `r_mnt=1 r_hart=1`, `ENG` shows `cvf=1/cvn=1` with `f_only=1`, and starting armor templates/lines are disbanded/cancelled after day 2.
  2. New Competitive Hard (`difficulty = 4`) 1936 game: run `event wa_comp.2`, verify `chard=1 cheats=1 h_out=1` and `PASS? : arm=1 air=1 mot=1 hard=1` on all AI tags, plus Hard AI static bonuses in tooltip and `reserves_equipment = 1.0`.
  3. Competitive 1942.1.1+ (or `set_date`/campaign): re-run `event wa_comp.2`, confirm ENG & SOV flip to `no=0 f_only=0 sup_nh=1 medsup=1` with `heavy_armor` role open, `class : cancel(l=0 m=0 ... ltd=1 mtd=1)`, `r_med=0` once `eng_medium_tank_chassis_1` / `sov_medium_tank_chassis_1` is researched, and `PASS? : 1 1 1 1`.
  4. Historical Normal control: run `event wa_comp.2`, confirm `no=0 hvyonly=0 allow_hf=1 f_only=0`, `class : field(1 1 1 1) cancel(0 0 0 0)` and `PASS? : 1 1 1 1`. Then compare the `keep` row with the air lines in production: a line reading `0` must hold no factories, and no line the country needs may read `0`.
- Closed when: owner pastes the `COMPETITIVE AI SETUP TEST` log passing all 4 runs above AND a Competitive campaign confirms 0 heavy fighters/attackers, 0 JAP/ITA/minor tanks, ENG/SOV fighters-only (CV exempt) + 0 tanks pre-42 then heavy-only from 42 with support light/medium chassis supplied (no template deadlock), motorized support + maintenance/heavy arty research on majors + Commonwealth + Allies, and full Hard bonuses active on Competitive Hard (`difficulty = 4`).

### naval-home-defense — SHIPPED-UNTESTED (2026-12-21)
- Owner request (2026-12-21): generic, country-agnostic naval home defense prototype following the 4-save GER July 1940 Sealion diagnosis (`60714160-b9e0-476c-aced-43619546a783`, `.cache/sealion-defence/diagnostic.md`), working for any coastal AI (ENG, JAP, USA, ITA, etc.). Phase 1 minimal prototype per `documentation/WA_AI_NAVAL_HOME_DEFENSE.md`: select at most one contested home sea region per eligible warring AI (`naval_dominance = 100`) without yet altering air or external Mediterranean/overseas priorities.
- Symptom, **MEASURED** (4 saves `1940.7.17`..`1940.7.28`): GER held `95.0%`–`97.2%` naval dominance in Southern Bight (`365`) with WA's `WA_AI_NAVAL_lost_sea_365` flag already set on `1940.7.1`, while ENG had no preventive `naval_dominance` request on `365`; ENG's 59-ship Liverpool force never reached battle in time and 26 GER divisions landed uncontested (`89` convoys intact on `7.20`, `16`/`57` provinces lost on `7.23`/`7.28`).
- Change:
  1. Generator `tools/gen/gen_naval_home_defense.py` (run before `gen_ai_landing_support.py`) emits 150 coastal sea regions from `gen_naval_sea_control.build()`: Layer 2 `PREV`-relative homeland triggers (`WA_AI_NAVAL_HOME_has_lost_coast_<R>`, `WA_AI_NAVAL_HOME_has_incoming_order_<R>`), Layer 3 decisions (`WA_AI_NAVAL_HOME_should_yield_<R>`, `WA_AI_NAVAL_HOME_can_contest_<R>`, `WA_AI_NAVAL_HOME_should_concentrate_<R>`), `WA_AI_NAVAL_HOME_scan`, `WA_AI_NAVAL_DEFAULT_home_defense_<R>` (`naval_dominance = 100`, `abort_when_not_enabled = yes`), `WA_TEST_explain_naval_home_defense` (harness-contract v1), and `WA_AI_CONFIG_NAVAL_is_avoid_owner_*` aliases in `WA_AI_CONFIG.txt`.
  2. Hand-written `WA_AI_NAVAL_HOME_can_respond` (`common/scripted_triggers/WA_AI_NAVAL_HOME_triggers.txt`: `exists`, `is_ai`, `has_war`, `has_capitulated = no`, `num_ships_with_type@screen > 0`) and `WA_AI_NAVAL_HOME_update` (`common/scripted_effects/WA_AI_NAVAL_HOME_effects.txt`, called daily in `common/on_actions/WA_AI_misc_on_actions.txt` before `is_ai = yes` so human takeover clears `WA_AI_NAVAL_HOME_region`).
  3. Coexistence: `gen_ai_landing_support.py --write` added `NOT = { AND = { WA_AI_NAVAL_HOME_should_concentrate_<R> = yes } }` to 48 `WA_AI_LANDING_should_prioritize_naval_<R>` gates (acyclic because `should_yield_<R>` reads `WA_AI_LANDING_has_naval_request_<R>`).
  4. Tooling: `events/wa_test_naval_home_defense.txt` (`wa_nhd.1`), `interpret_naval_home_defense` in `tools/read_harness_log.py`, `tools/tests/test_naval_home_defense.py` (6/6 OK), `tools/equipment_evaluator/pdx.py` (`@` inside dynamic var tokens), and `tools/validation_plan.py` registration.
- Regression risk, **DERIVED**:
  - `WA_AI_NAVAL_HOME_update` scans 150 seas daily for every warring AI with screens; runtime tick cost is **ASSUMED** negligible until measured in-game.
  - Existing `naval_avoid_region` / `naval_dominance` / landing-support requests always veto home defense via `should_yield_<R>`, including `WA_AI_NAVAL_should_avoid_lost_sea_<R>` (navally inferior AIs still avoid lost seas in Phase 1). Legacy abort-based strategies (`ALLIES_neutral_china_seas` on 76/77, `ALLIES_uninvaded_australia_new_zealand` on 178, GER/JAP/USA/ENG country avoids) are mirrored conservatively via `NOT = { abort }` (same contract as `gen_ai_landing_support.py`) so home defense never fights an armed avoid; 76/77/178 only match `WA_AI_MILITARY_is_allied_naval_corridor_user` (not CHI/PRC/JAP).
  - Whether `naval_dominance = 100` alone moves distant task forces (e.g. Liverpool/Malta to 365) without Phase 2 (P0-B external reduction / P0-C air) is **ASSUMED** and is the exact empirical question of this prototype.
- Reviews (2026-12-21): `wa-architecture-reviewer` CONCERNS + `wa-lessons-reviewer` CONFLICT — all findings resolved (removed wrong-namespace `clear_variable` on `_nhd_first`/`_nhd_incoming` temps and separated temp/perm namespaces in tests; renamed `has_conflict_<R>` -> `should_yield_<R>` to eliminate Layer 2->3 inversion; registered `interpret_naval_home_defense` with marker `"EXPLAIN NAVAL HOME DEFENSE"` in `read_harness_log.py`; added §5.3 strategy headers, `WA_AI_NAVAL_HOME_scan` scope/temp header, legacy abort mirror justification, and `AGENT_REFERENCE.md` rows).
- Verification (owner console, cold boot from a real country — NOT `observe`, keep target AI in control): load a wartime save with a lost home sea (e.g. GER July 1940 saves or JAP/USA/ITA wartime save), let at least 1 daily pulse pass, run `event wa_nhd.1 ENG` (and another AI tag / human control), then run `python tools/read_harness_log.py --marker "EXPLAIN NAVAL HOME DEFENSE" --interpret naval_home_defense --errors`. Expect `scope : 1 1 1 1 0`, `0` parse/runtime errors in `error.log`, `ELIGIBILITY READY`, `SELECTION SEA 365` (when `365` is lost and not vetoed), `0` armed seas for human/peacetime controls, and compare against actual fleet base/orders in the save.
- Closed when: the owner pastes the `EXPLAIN NAVAL HOME DEFENSE` run confirming clean cold-boot execution (`0` errors, `1 1 1 1 0`, expected selection and human-takeover cleanup) AND a replay test measures whether `naval_dominance = 100` repositions task forces into the contested home sea (informing whether Phase 2 P0-B/P0-C is needed).

### regimental-scout-cars — SHIPPED-UNTESTED (2026-12-20)
- Owner request: retire both garrison vehicle companies and the line scout car. Add five regimental scout car companies to a third suppression target.
- Check both 1936 equipment setups. Player Soviet cavalry should have three combat car battalions and two scout companies. French cavalry and mechanized divisions, Italian fast divisions, the French camel upgrade and both German motorized scripts should each have one scout company. Verify German artillery retains anti-air alongside the scout company.
- Research check: scout-only equipment names use the scout policy in generated armour weights. Compare an eligible scout unlock and a combat unlock with only the scout policy enabled. Check both equipment setups.
- Closed when the owner pastes `event wa_test_tmpl.3 <AI_TAG>` output here for eligible AI with an existing full target and military police. Check 14001 without scout research or with a production ban before promotion, 14002 with scout production unlocked even at zero stock and after issuing cars, and verify 25 cavalry, horse military police and five regimental scout companies in the designer.

### hard-output — SHIPPED-UNTESTED (2026-12-20)
- Owner request: Historical Hard AI only. Sample total factory and dockyard output at startup and monthly, excluding this modifier. Raise positive totals by 50% and 25% respectively. Halve negative totals for both industries. Zero stays zero.
- **ASSUMED** The sampled country modifiers include the previous bonus. Temporary penalties (including capital ship launches) affect the calculation until the next sample.
- Closed when the owner pastes `event wa_hard_output.1` game.log results here (scope 1 1 1 1 0) at startup and two monthly refreshes. Check expected vs attached including human, other difficulty and newly released countries. With stable inputs totals stay fixed. At refresh, positive totals equal 3 times the factory bonus and 5 times the dockyard bonus within rounding. Verify a negative modifier, a negative total (-20% becomes -10% in both industries), a transition through zero, and a changed launch penalty against unboosted output.
### frontline-exercise — SHIPPED-UNTESTED (2026-12-20)
- Tester report, human GER. French divisions appear to exercise on the Maginot line when Fall Gelb starts. Goal is to keep AI defenders ready when a neutral border opens into an active front.
- **MEASURED** Pre-click save `60714160`, 1940.4.17.04, WA 1.20.2.1 (4fde). Of 104 deployed FRA divisions, 30 face GER directly, none under an army exercise order. Of 51 facing BEL including Metz, 34 have that order and 12 record `training=24` with zero organisation, including 6/12 at Sedan. No French participant in the nine land battles. Source and follow-up IDs in `scratchpad/60714160/frontline-exercise.md`.
- **MEASURED** 4-save sequence (`before.hoi4` `1940.5.10.21`, `while_bug.hoi4` `1940.5.11.05`, `while_bug2.hoi4` `1940.5.11.06`, `after_bug.hoi4` `1940.5.11.14`; GER vs BEL/LUX from `1940.5.10.17`, FRA vs GER from `1939.9.20.23`, 0/108 FRA divs in combat): before LUX capitulates, Maginot `FMG 335` (`TR=0`, armies `50, 1683`) holds 17 divisions at full org (`28.7–61.1`) and dig-in (`10.4–37.5`), while Belgian-border `FMG 5443` (`front=84` `BEL`) has `TR=1 smax=0` (31/60 divs at `org=0`). When LUX falls (`1940.5.11.04`), AI deletes `FMG 335` and merges armies `50, 1683, 5854` into `FMG 5443` on `front=83` (`GER`). By `05:00`, all three armies flip `TR=1 smax=0`; by `06:00` (one hourly tick, `TRAINING_ORG = 0`), 13/17 of the exact same Maginot divisions (`exp <= 5421`) collapse on site to `org=0.0` and `dig_in=0.0` (4/17 with `exp >= 8344` spared). By `14:00`, `FMG 5443` flips `TR=0`, but all 13 divisions remain at `org=0.0, dig_in=0.0`.
- **MEASURED** Local HOI4 1.20.2.1 engine (`1418e32b0.c:19–33`, `140c44150.c:32–36`, `141124850.c:18–33`, `140d9e5b0.c:159–208`, `1402c2640.c`, `1403ef040.c:41–54`): when all armies in an FMG train, `COrderSetTrainingCommand::Execute` sets `FMG.training = 1`; `CArmyGroup::AddArmy` then unconditionally copies `training = 1` onto any newly merged army before the next AI training tick (`FUN_141af1830`). Global halt only fires on `surrender_progress > 0`, `active_combat_ratio > STOP_TRAINING_ACTIVE_COMBAT_RATIO` (strict `>`), or an imminent-war signal (`4 = BY_STRATEGY_WAR_PREP`, `9/10 = focus`). `BY_STRATEGY_WAR_PREP` (`prepare_for_war > 0`) is skipped for countries already at war with self (`140d9e5b0.c:159`), evaluated BEFORE `ignore`, and `any_home_area_neighbor_country` reads live home-theatre border controllers.
- **PROTOTYPE IMPLEMENTED (owner-approved surgical window, 2026-12-20):** Layer 1 `WA_AI_CONFIG_is_benelux_buffer` (`WA_AI_CONFIG.txt`), Layer 2 `WA_AI_MILITARY_has_imminent_buffer_expansion` (`WA_AI_MILITARY_triggers.txt`: generic enemy wargoal/justify on non-enemy home-area neighbor + `GER_western_war_plans` focus lead-time while Benelux neutral + post-click `GER_gelb`/`GER_gelb_ai` transition window), Layer 3 gates (`WA_AI_MILITARY_DIPLOMACY_gate_triggers.txt`, `WA_AI_MILITARY_INVASION_gate_triggers.txt`), Layer 4 `WA_AI_MILITARY_DEFAULT_DIPLOMACY.txt` (`prepare_for_war = 1` + `ignore = 1000` on `AIU`) and `WA_AI_MILITARY_DEFAULT_INVASION.txt` (`invade = -1000` on `AIU` for `is_ai = yes`). Ready for owner replay test on `GER_1940_04_17_04.hoi4` and `before.hoi4`.
- Closed when: compare the same division IDs on both sides of the declaration and at first contact. On replay, no exercising or exercise-depleted French defender is exposed at contact on either front. Verify that safe rear armies can still exercise and neutral borders without an imminent attack retain normal behaviour.

### ger-armor-training — SHIPPED-UNTESTED (2026-12-20)
- Owner order 2026-12-20 ("applique 1a") following diagnosis of GER 1941.6.1 (`a7caf9b2`). Intended behaviour: close the 10–20% wartime manpower dead zone so warring AIs with stockpiled equipment can continue recruiting divisions down to the 10% conscription-law floor instead of stalling between 10% and 20%.
- Symptom, **MEASURED** (`a7caf9b2`, `1941.3_Mar.hoi4`..`1941.9_Sep.hoi4`, `scratchpad/a7caf9b2/ger-armor-training.md`): GER on 1941.6.1 had 22 active / 30 wanted medium armour divisions, only 2 in training (left over from before May; 3 vanished in May), 1,066 free medium tanks and 201 medium support tanks (covering 4 more divisions), 357,630 free manpower vs 2,823,300 deployed (12.7%), and stayed frozen May–August (0 in training Jul–Aug). SOV (1941.7, 11.4%, 26 queued) and ENG (1941.6, 20.9%, 62/91) hit the same band.
- Cause, **MEASURED** (1.20.2.1 decompilation `14139a1d0.c`, `1413aba30.c`, `140d606b0.c`; `00_defines.lua:3114`; `wa_ai_law.txt:24`): vanilla `DEPLOYED_UNIT_MANPOWER_RATIO_TO_BUFFER_WARTIME = 0.20` was unoverridden, requiring a 20% deployed-army buffer (564,660 on GER 1941.6.1 → net −207,030), while `WA_AI_LAW_is_pool_short` waits for `max(250k, 10% × deployed army)` (282k).
- Change: initially `DEPLOYED_UNIT_MANPOWER_RATIO_TO_BUFFER_WARTIME = 0.10` (`613df02253`), then `0.0` + `MIN_MANPOWER_TO_BUILD_UNITS = 0.9` (`d6139865d7`). Campaign `2a7e7bc0` (**MEASURED**, `scratchpad/2a7e7bc0/ger-barbarossa-armor.md`, `ger-rubber-refineries.md`) confirmed manpower was unblocked (`+239k` net on `1941.6.1`, `0` cancellations), but exposed a `−154` to `−238` GER rubber deficit (`1940.8`–`1940.12`) after `WA_AI_C.1`'s 3 pre-silo REF lines (60-civ cap, 11 merged REFs) let 16 fuel silos consume 391 civ-months in `1940.1`–`1940.6`, starving `medium_assault_tank_chassis` to `0/day` and freezing GER armour training at `6+2` Aug–Nov 1940. Follow-up owner orders 2026-12-21 (`a8db760ad0` + `f6a6730066`): (1) `WA_AI_C.1`/`C.2` reordered to `6 SILO (1 state) → 5 REF → 10 SILO / 45 REF` (totals identical: `10 MIC`, `50 REF`, `16 SILO`, `2 AA/core`); (2) `WA_reserves_should_deploy_after_major_capitulation` (`WA_reserves_triggers.txt`, `_reserves.txt`) opens the undersized-dumper bank once a major enemy capitulates while still at war; (3) generic `URGENT_AHEAD2_CATEGORIES` (`generator.py`, `add_research_bonus_exemption.py`, `WA_AI_RESEARCH_industry.txt`, `industry.txt`) opens `synth_rubber` `4` months early (`1940.9.1`) with `factor = 5` during sustained wartime rubber famine (`< -25`). Campaign `f365f06f` (**MEASURED**, `86` saves `1936.2`–`1943.3`, `scratchpad/f365f06f/ger-impact-report.md`, `0` `error.log` errors) validated all 3 changes: `fuel(s51×6)` landed ahead of `16` pre-silo REFs (`31` REFs by Nov 1940, `100%` fuel `2.65/2.65M` Mar–Jun 1941), `40` deployed reserves converted to `Infantry template A` (`176` non-rubber MILs in Oct vs `31`, rubber `−13` in Oct / `+5` in Nov vs `−238/−221`, `21+12` medium armour on `1941.6.1` vs `18+9`), and `superior_rubber_processing` finished `1941.1.9` (`−22d`), but `40` reserves dropped `mp_free` to `283k` vs `2.99M` (`9.5% < 10%`) in Nov 1940, triggering `service_by_requirement` (`−30%` factory output) 6 months early and dipping `medium_tank_chassis` to `6` MILs in Nov. Fourth owner follow-up 2026-12-21 (Option 2B, historical AI only): capped `GER_realization_of_the_wehrmacht` (`common/national_focus/germany.txt`) at `30` reserves inside `hidden_effect` when `is_ai = yes`, `WA_AI_DIFFICULTY_is_historical = yes`, `WA_AI_DIFFICULTY_is_historical_hard = no` (human, Competitive, and Historical Hard keep `40` + clean `set_reserves_40` tooltip). Capped at grant rather than deploy so `reserves` still hits `0` after 3 batches and `finish_recruitment_of_reserves` unlocks `"Reserve Divisíon"` for conversion to `Infantry template A` without keeping a partial bank locked. No `WA_AI_*` scripted-effect change, so no `WA_TEST_*` console harness is owed.
- Regression risk, **DERIVED** (`scratchpad/a7caf9b2/option-1a-risks.md`, `scratchpad/2a7e7bc0/ger-rubber-refineries.md`, `141397080.c`): (1) `0.0 / 0.9` manpower defines: earlier `all_adults_serve` (−50% IC) / `scraping_the_barrel` (−75% IC), mobilization ramp troughs under peak attrition or law locks, `MIN_MANPOWER_TO_BUILD_UNITS = 0.9` pauses new lines when deployed mean `< 90%`, and fuller training queues compete with field conversions under `UPGRADES_DEFICIT_LIMIT_DAYS = 90`; (2) `WA_AI_C.1`/`C.2` `6 SILO (1 state) → 5 REF → 10 SILO / 45 REF`: relies on `fuel_silo.level_cap.state_max = 6` (`@WA_AI_SILO_STATE_MAX`); fallback degrades safely if no state has 6 free slots; `C.2` may merge `~18–22` REFs before the last 10 silos; (3) `WA_reserves_should_deploy_after_major_capitulation`: draining `reserves = 40` in Jul 1940 deducts `600k` free manpower (`1.02M → 419k`), risks triggering `service_by_requirement` (`−30%` factory output vs `−15%`) in Jan 1941, empties the Barbarossa strategic reserve (`e6b364d857`), and pushes GER to `~165/119` divisions; (4) `URGENT_AHEAD2_CATEGORIES` (`synth_rubber`): spends ~38 extra slot-days (~68d vs 30d) to finish `superior_rubber_processing` ~2 months early (~`1940.11.25`); requires cold-boot `error.log` check for `@WA_AI_RUBBER_RUSH_MIN_DEFICIT` inside `check_variable`.
- Reviews: 2026-12-20 `wa-architecture-reviewer` CONCERNS + `wa-lessons-reviewer` CONCERNS (0 CONFLICT) on `0.10`; 2026-12-21 `wa-architecture-reviewer` CONCERNS + `wa-lessons-reviewer` CONCERNS (0 CONFLICT) on `6 SILO → 5 REF → 10 SILO` and on `WA_reserves_should_deploy_after_major_capitulation`; 2026-12-21 `wa-architecture-reviewer` **OK** on `URGENT_AHEAD2_CATEGORIES`, `wa-lessons-reviewer` initial CONFLICT on `05_defines.lua` (`BASE_YEAR_AHEAD_PENALTY_FACTOR=7`, `MAX_AHEAD_RESEARCH_PENALTY=2`) resolved via `hoi4.exe 1.20.2.1` lookup (`140f57820.c`, `140b23d60.c`) and `extra_months = 4` (`1940.9.1`) + idempotent `add_research_bonus_exemption.py --apply` ×2 + `--check` (0 pending) + `test_research_profile_lift.py` (12/12 OK).
- Verification (owner cold boot, paired against a same-build unedited baseline across multiple dates spanning the ~quarter factory-reassignment lag): (a) cold boot: verify `0` `error.log` entries on `WA_AI_RESEARCH_industry.txt` and `common/technologies/industry.txt`; (b) reserve-dump + urgent rubber-rush test (can start from `1940.7_Jul.hoi4` or fresh 1936): check `1940.8`, `1940.10`, `1940.12`, `1941.6` for `reserves=0`, `superior_rubber_processing` started ~`1940.9.19` and completed ~`1940.11.25–12.1`, ground non-rubber MIL share, effective rubber, StuG/Flakpanzer output, `service_by_requirement` switch date, and GER deployed/training armour; (c) fresh pre-1937 campaign for `6 SILO → 5 REF → 10 SILO`: on `1937.1`/`1938.1` verify 6 silos on 1 state + `~18–22` pre-silo REFs, and at `1940.1`/`1940.6`/`1940.10`/`1941.1`/`1941.6` compare `synthetic_refinery`/`fuel_silo` levels, fuel cap/fill (~97–100% Barbarossa), and rubber balance; (d) full 1941–1944 campaign checks on conscription-law dates, economic fatigue, front-line `unit_strength`, and `WA_TEST_armor_budget` `convert:` progress.
- Closed when: a fresh pre-1937 campaign confirms GER's `1940.8`–`1940.12` rubber deficit no longer freezes medium armour training (`2a7e7bc0` baseline vs multi-date comparison) with Barbarossa fuel intact, and one full 1941–1944 campaign confirms no crippling premature conscription spiral, front-line manpower starvation, or stalled armour field conversions.

### heavy-aa-at-company — SHIPPED-UNTESTED (2026-12-19)
- Owner request: give German armour tree users a heavy AA anti-tank company in place of divisional medium infantry support on the 324 eligible mechanized medium designs.
- **MEASURED** `tools/armor_templates_registry.json` and the generated medium calculator add 22352–22783. The original codes and modern designs remain in place. The normal AA company and all line battalions stay.
- **MEASURED** Offline verification on 2026-12-19: 84 armour tests passed, generator check clean. Parsed all 2,784 medium codes against the generated designs. The 432 new codes resolve to 324 designs. The modern branch and all previous manifest rows match the original.
- **DERIVED** An offline walk of the emitted calculator matched the manifest for 13,140 cases (2,352 ordinary medium and 276 modern codes, with all four requirements true or each individually false). This checks selection arithmetic with supplied trigger outcomes. In-game adoption remains unverified.
- Wider checks still fail on the four HQ slot suffixes, the worklist, engine docs, constants, AI layers, naval sea control and research bonus tracking. No baseline changes.
- **DERIVED** From `armor_infantry_support.txt` and `land_anti-air.txt`, each swap saves six infantry support tanks, loses the company's defence and breakthrough bonuses, and needs 24 extra heavy AA guns and 24 trucks. Check equipment fill and piercing against early Allied and Soviet heavies. A modern design restoring the company needs those six tanks again.
- Verification (owner console, pending): cold boot, observe an AI Germany with mechanized medium infantry support tanks and light tank destroyers. After a monthly pass run `event wa_test_tmpl.1 GER`, then `event wa_test_tmpl.2 GER` on a disposable save. Expect scope 1 1 1 1 0, eligible=1 and med_set=1. Check HAAT in the designer and the code in the save. Repeat with an adopter, a non-member, a medium tank destroyer design and after modern takeover. Only the eligible adopter also gets HAAT.
- Closed when: owner output confirms the eligible and control cases, a campaign shows deployed divisions with the intended swap and equipment fill, piercing is measured against early heavy divisions, and modern adoption and tier progression are verified.

### lend-lease-export-block — SHIPPED-UNTESTED (2026-12-19)
- Owner order 2026-12-19: "une config qui bloque les pays qui matchent, et on va mettre SOV entre 1940 et 1944 en historique".
- Intended behaviour: a single `WA_AI_CONFIG` trigger declares countries/windows whose AI must not export equipment via lend-lease across all four channels (native outgoing offers, native incoming requests, WA overland surplus relief, WA convoy relief). Initial entry: `original_tag = SOV`, `is_historical_focus_on = yes`, `date > 1939.12.31` and `date < 1944.1.1` (`[1940.1.1, 1944.1.1)`). Human players as donor are never blocked.
- Mechanism, **MEASURED** (`hoi4.exe` 1.20.2.1): `CLendLeaseAction::GetAIDesire` (`FUN_1415a1f80:42-44`) calls slot 39 → `DIPLOMACY_LEND_LEASE_ENABLE_TRIGGER` (`ROOT` = donor) before reading `send_lend_lease_desire` and returns `0` when false; `FUN_141384c50:69-84` then switches any existing native deal to cancel mode (`FUN_141388a30`), which cancels once deal age ≥ `min(NAI.DIPLOMACY_REJECTED_WAIT_MONTHS_BASE, NAI.DIPLOMACY_LEND_LEASE_MONTHS_TO_CANCEL)` = `min(4, 6)` = **4 months** (`00_defines.lua:2382`, `05_defines.lua:1068`). `CIncomingLendLeaseAction` reads `DIPLOMACY_INCOMING_LEND_LEASE_ENABLE_TRIGGER` (`FROM` = donor).
- Change:
  1. Layer 1 declaration `WA_AI_CONFIG_LEND_LEASE_is_export_blocked` (`common/scripted_triggers/WA_AI_CONFIG.txt`): extensible `OR` block; initial branch = `original_tag = SOV` + `is_historical_focus_on = yes` + `1940.1.1`..`1943.12.31`.
  2. Layer 3 decision `WA_AI_LEND_LEASE_should_block_outgoing` (`common/scripted_triggers/WA_AI_LEND_LEASE_triggers.txt`): `is_ai = yes` + `WA_AI_CONFIG_LEND_LEASE_is_export_blocked = yes`.
  3. Layer 4 consumers: `DIPLOMACY_LEND_LEASE_ENABLE_TRIGGER` (`NOT = { WA_AI_LEND_LEASE_should_block_outgoing = yes }`) and `DIPLOMACY_INCOMING_LEND_LEASE_ENABLE_TRIGGER` (`FROM = { WA_AI_LEND_LEASE_should_block_outgoing = yes }` → `always = no` with tooltip `WA_AI_LEND_LEASE_EXPORT_BLOCKED_TT` in `localisation/replace/afo_other_l_english.yml`); `WA_AI_LEND_LEASE_relief_pair_is_valid`, `WA_AI_LEND_LEASE_convoy_pair_is_valid`, and `WA_AI_lend_lease` (donor scope `NOT = { WA_AI_LEND_LEASE_should_block_outgoing = yes }`).
  4. Console harness: `common/scripted_effects/WA_TEST_lend_lease_block.txt` + `events/wa_test_lend_lease_block.txt` (`harness-contract: v1`, `wa_llb.1` / `wa_llb.2` / `wa_llb.3`).
- Regression risk, **DERIVED**:
  - Historical path (`is_historical_focus_on = yes`, both Historical and Competitive WA difficulties): AI SOV sends zero new native lend-lease and zero WA overland/convoy relief during 1940–1943 (affects PRC, CHI, MON, TAN, ENG, etc.), and human players cannot request lend-lease from AI SOV during that window (tooltip explains why). 1936–1939 SCW/China aid and 1944+ exports are unaffected.
  - Ahistorical path (`is_historical_focus_on = no`): trigger is false, zero behaviour change.
  - Player-coordinated branch (`WA_AI_lend_lease_effects.txt:10-34`) can still stamp `WA_AI_lend_lease_from_SOV`, harmless because all four export consumers block directly.
  - Telemetry honesty preserved: `WA_AI_LEND_LEASE_is_starving_any` untouched; blocking sits on pair validity.
- Residual timeline (pre-1940 active native lend-lease deals, e.g. `SOV_lend_lease_prc` opened in 1937–1939), **DERIVED** from real cadences (engine AI diplomacy pass cadence **ASSUMED** daily/periodic, `WA_AI_update_lend_lease_targets` ~2d MTTH / 7d perf mode, WA relief 7d `on_weekly`):

  | t | Event | New offers / requests / WA relief | Pre-1940 native deal | `WA_AI_lend_lease_from_SOV` |
  | --- | --- | --- | --- | --- |
  | `t0 = 1940.1.1` | Window opens (`L1=1`, `L3=1`) | Blocked immediately (0 new offers, 0 requests, 0 relief pulls) | Desire drops to 0; deals aged ≥ 4 months eligible for cancel on next AI diplo pass | Still set until next background pulse |
  | `t0 + ≤2d` (≤7d perf) | `WA_AI_update_lend_lease_targets` runs | Blocked | Deals opened ≤ 1939.9.1 cancelled; deals opened Sep–Dec 1939 wait for 4-month age | Cleared on normal path |
  | `t0 + ≤4 months` | Late-1939 deal reaches `min(4, 6)` months | Blocked | Cancelled by `FUN_141388a30` | Clear |
  | `t1 = 1944.1.1` | Window closes (`L1=0`, `L3=0`) | Normal eligibility restored | N/A | Re-evaluated on next pulse |

- Reviews 2026-12-19: `wa-lessons-reviewer` CONCERNS (4 items, all applied: gate headers, `NOT = { ... }` in tooltip-less outgoing trigger, BOM verified, cadence table with measured define `DIPLOMACY_REJECTED_WAIT_MONTHS_BASE = 4`); `wa-architecture-reviewer` CONCERNS (3 items, all applied: cadence table, no raw `date` literals in `WA_TEST_lend_lease_block.txt` so 0 new `DATE-LEAK`, headers + BOM verified).
- Console verification (owner, cold boot, from any non-SOV tag, e.g. `observe` or `GER`):
  - On a historical 1940–1943 save: `event wa_llb.2` → every block prints `scope : always=1 I-am-ROOT=1 I-am-THIS=1 ROOT-scope-usable=1 control-false=0`; SOV shows `L1_cfg=1 L3_block=1 diplo_out=0 wa_relief_n=0 wa_convoy_n=0 wa_ll_n=0 PASS? indep_match=1 channels_blocked_if_L3=1` and `incom` line `FROM_L3_block=1 diplo_in_enabled=0 PASS?=1`; controls GER/ENG/USA show `L1_cfg=0 L3_block=0`.
  - On a historical 1936–1939 or 1944.2+ save: `event wa_llb.1 SOV` → `L1_cfg=0 L3_block=0`.
- Closed when: the console run above passes on a historical 1940–1943 save AND one historical campaign shows zero SOV outgoing lend-lease agreements and zero SOV `llr_sent_n` transfers during 1940.5–1943.12.

### aifc-fortress-line — SHIPPED-UNTESTED (2026-12-19)
- Owner reports 2026-12-19 "testé en local" (console run on the local build); the
  `AIFC SECTOR TEST` log is not pasted here yet - paste it to move this subject to TESTED.
- Owner order 2026-12-19 ("ok, corrige", after the `fra_test_offensive` diagnosis). Intended
  behaviour: no AI anchors its AIFC schwerpunkt (the weekly scripted offensive axis) on a
  MANNED fortress line, and the French Saar rail actually stops French pokes into the Westwall.
- Symptom, **MEASURED** (campaign `753b1a53`, cloud monthly saves + local `fra_test_offensive`
  1940.5.9): FRA loses 244 258 men to GER's 4 868 before Fall Gelb (+34k/+54k/+51k/+53k per month
  1939.11-1940.2). All 24 logged battles 1940.4.4-5.7 are FRA attacks on province 11531
  (Saarbruecken, bunker 12), ~600-3 000 French dead to 0-8 German each, all defensive victories.
  Every save 1939.11-1940.5 holds the FRA AIFC sector anchor 42 Moselland, corridor 42/801/800/55/
  51/799, and an engine push 28 -> 800 then 55 (`aifc.py`). `WA_AI_AIFC_score_state` had no
  fortification term. The rail `WA_AI_MILITARY_FRA_no_saar_offensive` listed 901 (Hatay) for
  Baden 801, and its state-targeted `front_control` entries left `manual_attack` at the engine
  default `yes` (manual pokes; install `common/ai_strategy/_documentation.md:298`).
- Bunker data, **MEASURED** map-wide on `753b1a53` (1940.5, 1941.6, 1944.6, 1945.3): every
  province <= 10 except Westwall 12-13 (42, 801, 51, 800) and Maginot 15 (28); Leningrad 10 by
  1944. The Westwall never decays (still 12-13 in 1945.3, GER 22/33 provinces held).
- Change: (1) OBSERVATION `WA_AI_AIFC_is_held_fortress_line` (`WA_AI_AIFC_triggers.txt`): any
  province bunker > 10 AND the controller's own divisions in the state > 2. (2)
  `WA_AI_AIFC_select_sector` §1c: such a candidate's pad is 0 (no vote in §1d, not anchorable);
  §3 corridor skips such neighbours. (3) `WA_AI_AIFC_check_sector_valid`: a sector whose anchor
  became a held fortress line is invalid (lockstep with selection). (4) FRA rail: 901 -> 801,
  `manual_attack = no` on the 42/800/55 entries, and the rail's gate is now
  `WA_AI_MILITARY_should_fra_no_saar_offensive` = old negation AND one of 42/800/801 is a held
  fortress line (enemy-side exit; before, the rail stayed on for the whole war incl. 1944-45).
  (5) Harness `WA_TEST_aifc.txt`: re-typed `fortress=` column per candidate (with the shipped
  trigger beside it), fortress excluded from `anchor-eligible`, stored-corridor fortress count.
- Regression risk, **DERIVED**: FRA 1939-40 gets no sector (all its German contacts are held
  fortress lines) - Layer 4 inert, engine falls back to its own scoring under the rail's -100.
  GER 1940 loses Alsace-Lorraine as an anchor (it anchored Picardy anyway). USA/ENG 1944-45 cannot
  anchor on 42/801/51/800 while GER keeps 3+ divisions there (USA held a 42 Moselland sector
  1944.12-1945.3 and lost 418k men in that quarter, all fronts); they anchor elsewhere (ENG
  Schleswig-Holstein 1945.3) or hold no sector. Not addressed: engine-chosen pushes OUTSIDE the
  WA sector (GER 1940.6 pushed 28 from 801 while its sector was Picardy). A line manned by the
  controller's allies/subjects reads as released (pre-change behaviour, documented in the header).
  Literal bars: `level > 10` (single declaration, `level` takes no variable - **ASSUMED**),
  `size > 2` mirrors `score_state`'s `size < 3`.
- Residual timeline, **DERIVED** from the cadences (weekly `on_weekly` selection, engine AIFC
  re-evaluation `AIFC_UPDATE_FREQUENCY_DAYS` = 5, assaults every ~1.4 days at ~1.4k men):

  | t | event | sector | French bleed |
  | --- | --- | --- | --- |
  | t0 | weekly tick: garrison <= 2 (or resumed save with an old sector) | may anchor the fortress | - |
  | t0+1..7 d | garrison back to 3+ | still live | <= 5 assaults |
  | t1 = next tick | validity: anchor is a held fortress -> re-select | dropped / moved | - |
  | t1+<=5 d | engine re-reads Layer 4 | push loses +50 | <= 4 assaults |

  Worst case per episode <= 12 days, ~9 assaults, ~12k men. A garrison flickering 2<->3 every
  week re-selects at most once per tick; for a country with no other anchor each drop retires
  its armour book once (FRA ~5 tracked enemies -> ~10 type-83 entries per episode). A NON-anchor
  corridor state re-garrisoned after selection keeps its +50 until the sector ages out: age 1 at
  selection, +1 per weekly tick, re-select at age > 4 -> at most 4 ticks (28 days) + 5 engine days.
  Cost: a country whose only strong native contacts are manned fortress lines now runs the 1b
  expeditionary walk every week (FIX-56 walk; FRA 1939-40), bounded by its allies' states.
- Reviews 2026-12-19: lessons CONCERNS (4 items, all applied: rail exit, validity lockstep +
  timeline, ally-manned lines documented, verification split); architecture CONCERNS (4 items,
  all applied: thin-seam bar written once per site and held by registry group
  `aifc_thin_seam_garrison`, fortress zeroing in the 1b prepass + harness `native-maxpad`,
  `WA_AI_MILITARY_DEFAULT_FRONT_aifc.txt` header, engine claim labelled + falsifier line).
  Uncommitted: `WA_AI_MILITARY_COUNTRY_FRA_FRONT.txt` also carries the unrelated
  `[sov-hub-defense]` hunk - commit the two subjects separately.
- Console verification (owner, cold boot, from any tag, after one weekly tick): on
  `fra_test_offensive` `event wa_aifc.1 FRA` -> `scope` 1 1 1 1 0; `cand` Moselland/Saarland/Baden
  `fortress=1(shipped 1)` `anchor-eligible=0`; `no enemy elected`; next week `stored: NO sector`.
  Then `event wa_aifc.2` -> every `stored: manned-fortress states in corridor = 0` and no
  `fortress` value differing from `shipped`.
- Save probe (separate lever: pokes + rail): play `fra_test_offensive` 30 days, save, run
  `losses.py FRA` and a streaming scan of the top-level `combat_data_entry` blocks (player-tag battle log: date, province, attacker/defender `manpower_lost`; no `savegame.py` command yet): no FRA
  attack on provinces of 42/800/801 after the first week; FRA-vs-GER delta < 5k. One run cannot
  split sector removal from `manual_attack = no`; attribution stays **ASSUMED** unless the owner
  wants an A/B.
- Closed when: the console run above passes AND one campaign shows FRA monthly losses to GER
  < 5k before Fall Gelb with no FRA sector anchored on 42/800/801 while manned.

### scripted-landing-support — TESTED (2026-12-11)
- Owner order 2026-12-10. Intended behaviour: from 28 days before each scripted invasion of the KDE
  calendar (74 direct events + the drawn D-Day variant), every AI country that lands a wave asks
  `naval_dominance` 100 on the sea regions touching its beaches and `strategic_air_importance`
  +100 000 on the strategic regions of its targets, so fleets and escorted bombers are in place
  before the first wave; the request ends when the attempt executes, fails without retry, or expires.
- Spec + implementation table: `documentation/WA_AI_SCRIPTED_LANDING_SUPPORT_SPEC.md` §7; per-operation
  IDs: `documentation/WA_AI_SCRIPTED_LANDING_SUPPORT_CATALOGUE.md`; generator
  `tools/gen/gen_ai_landing_support.py --check`.
- Also fixed (wave data): Weserübung 3145 under state 878; Legazpi 4337 -> 4377 (ASSUMED intent);
  Sumatra para 10502 -> 10522 (ASSUMED intent); Timor wave 2 under state 1108.
- Regression risk, DERIVED: every invasion event now records its retry date (`WA_AI_LANDING_retry`)
  instead of a bare `country_event` - same delay, same event; the air lifts cancel existing negative
  Allied/Axis air writers on the requested regions for the beneficiary only, while it prepares;
  home-only (small Allied air force) writers are never lifted; the 102 naval lifts (54 strategy + 48
  `avoid_lost_sea`) cancel positive `naval_avoid_region` writers to net `<= 0` for the beneficiary
  only while it prepares (including seas already owned by an existing `naval_dominance` rule), while
  respecting `ENG_med_is_lost` (refuses ENG's request and lifts on 29/68/218 without affecting USA).
- Boot 1 (owner, 2026-12-10): error.log showed `Invalid effect 'OP'` - HOI4 scripted effects take no
  `$PARAM$`; replaced by generated per-operation effects.
- Harness run 1 (owner, 2026-12-11, `1943.7_Jul.hoi4` from `42afa6db`, `event wa_explain_landing.2`):
  **MEASURED** — ENG (`op=47`) and USA (`op=5`) both printed `scope: 1 1 1 1 0`, `can_provide_naval=1
  can_provide_air=1`, `window op=47/5 due=709384 today=709376`, `eligible armed=1`, yet BOTH printed
  `REQUESTS NONE`. Root cause **MEASURED** in save (`1943.7_Jul.hoi4:758987-758991`):
  `WA_AI_LANDING_claim_47_0` / `_5_0` serialized with `value=0 days=5` because
  `gen_ai_landing_support.py:244` emitted `set_country_flag = { flag = ... days = 8 }` without
  `value = 1`, making `has_country_flag` evaluate FALSE (100% of landing support silently disabled).
  Also fixed `wa_explain_landing.1/.2` missing `option = {}` (`Spawned event without any allowed
  options` in `error.log`) and added the naval `naval_avoid_region` lift generator (102 blocks) so
  positive avoid walls (`italian_coastal_seas` +2000 on 169, `try_to_avoid_the_med` +2000 on 218,
  `german_bight` +2000 on 242, `DONT_GET_TRAPPED_HERE` +2000 on 310, `avoid_lost_sea` +500, etc.)
  do not block the `naval_dominance` objectives.
- Existing-save recovery cadence (`value = 0` claims stamped by the old build; 7-day `on_weekly_<TAG>` pulse vs `days = 8` claim TTL):

  | t (`1943.7_Jul.hoi4` example) | State of `WA_AI_LANDING_claim_47_0` / `_5_0` | Notes |
  | --- | --- | --- |
  | t0 = `1943-07-01` (`today=709376`, `due=709384`) | `value=0 days=5` (last weekly tick ran 3d ago at `709373`) | `has_country_flag` FALSE → `REQUESTS NONE` |
  | t1 = `1943-07-05` (`today=709380`, t0 + 4d) | Weekly pulse fires → `clr` + `set_country_flag` with `value=1 days=8` | Requests + naval/air lifts arm immediately |
  | t2 = `1943-07-06..07` (t0 + 5..6d) | `value=1 days=6..7`, before Husky launches | Safe window to run `event wa_explain_landing.2` |
  | t3 = `1943-07-09` (`today=709384`, t0 + 8d) | Husky `.47`/`.5` launches → `finish` clears claims | Unpausing 8 days overshoots launch! |

  Edge case not recovered on an old save: an operation whose `due - today < 7` AND whose next weekly pulse falls on/after `due` misses its preparation window on that save; every later operation recovers automatically.
- Harness run 2 (owner, 2026-12-11, cold boot `v1.20.2.0 (82af)`, `1943.7_Jul.hoi4` advanced to `1943.07.06.07`, `event wa_explain_landing.2`): **PASS** (**MEASURED** in `logs/game.log` & `error.log`): 0 `error.log` lines from `WA_AI_LANDING_*` / `wa_explain_landing`; `scope: 1 1 1 1 0` on all 4 subjects (`GER`, `ENG`, `AST`, `USA`); `ENG` `op 47` (`due=709384 today=709381`) WINDOW + ELIGIBLE, `air 238 ARMED` (`lifted: allies_air_italian_blackout +150000`, `allies_air_avoid_italy_no_foothold +20000`), `naval 29 REFUSED` (Med corridor), `naval 218 ARMED`; `USA` `op 5` WINDOW + ELIGIBLE, `air 238 ARMED` (`lifted: +150000`, `+20000`), `naval 29 REFUSED`, `naval 169 ARMED` + `lift naval region=169 armed=1 against=allies_italian_coastal_seas value=-2000`; `GER` / `AST` controls: `REQUESTS NONE`.
- Husky trial from `1943.6_Jun.hoi4` (owner, 2026-12-11, `v1.20.2.0 (82af)`): **PASS** (**MEASURED**):
  - `1943.7.1.2` (`autosave.hoi4`, D−8, Sicily `24/24` ITA, 0 Allied troops ashore): `ENG Fleet 15` (`68` ships, `12H`, patrol+strike) in **`218`** (was `0` before fix); `USA USS Navy Group 23` (`76` ships, `12H`, patrol+strike) in **`169`** (was `0` before fix); `ENG` `20` wings (`air_superiority` + `strategic_bomber`) and `USA` `12` wings (`air_superiority` + `strategic_bomber` + `attack_logistics`) over **`238`** (was `0` before fix).
  - `1943.7.9.2` (`ENG_1943_07_09_02.hoi4`, H+1): `ENG` `2 097` planes executing (`597` air sup + `1 500` strat bomb, `0` CAS) + `USA` `1 800` planes executing (`300` air sup + `1 300` strat bomb + `200` attack log, `0` CAS) over `238` vs `0` Axis planes; `ENG` `per_region_access` open on `218` (63.5% dominance), `USA` open on `169`; all Husky `claim_*` and `offers_*` flags cleared at `1943.7.9.1`.
- Verification (campaign): one full fresh campaign on this build confirms Husky + D-Day fleets and air missions in place before the first wave, and clean flag removal after landing.
- Closed when: one full fresh campaign meets the Verification line above (console harness and Husky reload trial already PASS).

### sov-surface-navy — PARKED (2026-11-20)
- State: code in the working tree on `ai-rework`, not committed; PARKED at creation because OPEN is over its four-subject WIP limit. No harness owed (CONFIG archetype lists, one production trigger, `ai_navy` templates; < 40 lines of `WA_AI_*` triggers, no on_action effect).
- Owner report 2026-11-20: "le SOV ne défend pas la mer noire avec sa flotte". Owner orders: "faire un build normal de surface, et adapter la taille des flottes SOV pour permettre un meilleur dispatch des navires"; SOV tag allowed in `ai_navy` files; submarine share 25; capital ships left to the default gate.
- Cause, **MEASURED** (campaign `9de14b93`, saves 1938.10.30-1940.7.1; owner `imgui show ai_navy` at 1940.7): SOV holds 5 `coast_defense` objectives at equal score 465.43 (Gulf of Finland, Barents/Kara, Caspian/Azov/Black Sea, Okhotsk/Bering, Baltic) and only the first has a fleet (2-ja, the one 20-destroyer `PatrolReconForce_1`); 40 of 41 Black Sea Fleet ships sit at Leningrad from 1938.10 in raiding / escort / invasion-support groups with mission none. SOV was a submarine navy (`WA_AI_CONFIG_is_submarine_navy` + `focus_on_cruiser_submarines` → `cruiser_submarine` 100, screens 0, no capitals; 130 of 182 ships are submarines at 1940.7). **DERIVED**: the generic patrol group (5-20 destroyers) folds SOV's 23 destroyers into one group, and cruisers have no patrol group (CA/BC patrol templates commented out, `StrikeForce_1` needs 2 carriers), so one coast gets a fleet.
- Change: SOV out of `WA_AI_CONFIG_is_submarine_navy`, into `WA_AI_CONFIG_is_battleship_navy` (surface research + capital doctrine line; with no archetype it would pick no tier-1 capital doctrine on Historical); new `WA_AI_PRODUCTION_should_route_submarines_to_cruiser_submarines` + block `WA_DEFAULT_production_navy_surface_cruiser_submarines` (naval_submarine −25, cruiser_submarine +25, so the Malyutka stays out); legacy `SOV_unit_production` loses its `unit_ratio submarine 30`; new `common/ai_navy/taskforce/SOV_taskforce_templates.txt` (patrol 3-5 DD, cruiser patrol 2-3 CL + 1 CA, strike 1-2 BB + escorts) and `common/ai_navy/fleet/SOV_fleet_templates.txt` (at most 2 groups per fleet); generic `PatrolReconForce_1` and `NavalInvasionSupport_1` exclude SOV.
- Resulting SOV production shares, **DERIVED** from the role_ratio blocks: screen 100, light cruiser 10, cruiser submarine 25, naval_submarine 0, and while `WA_AI_PRODUCTION_should_build_capitals` holds BB 7 / CA 7. The BC 3 share is wasted: no `common/ai_equipment` group carries `naval_capital_bc` (SOV's battlecruiser hulls sit under `naval_capital_bb`) - pre-existing, every major, out of scope.
- Regression risk, **DERIVED** from the readers: every `is_submarine_navy` reader flips for SOV (sub doctrines, marines template now possible above 50 MIL + 50 dockyards, sub theorist bonus, enemies' ASW research priority); every `is_battleship_navy` reader turns on (frigate/destroyer/cruiser/capital research, fleet_in_being / decisive / convoy_sailing / solitary_hunter doctrines, its theorist trait, electronics); SOV no longer forms an invasion-support group (cruisers patrol instead); a resumed save that already took `capital_ship_raiders` continues on the fleet-in-being line from the next tier. Other navies spread over several seas still get one generic 5-20 destroyer group (known gap, generic templates not changed). **ASSUMED**: the engine prefers the SOV templates once the generic ones exclude it; `coast_defense` takes `naval_patrol` fleets; small groups lose more fights; the engine's soft fleet merge (`NAVY_PREFERED_MAX_SIZE` 25, `05_defines.lua:1222`) or a shortage of admirals may re-merge or leave small fleets without a region (check: fleets with no region in `imgui show ai_navy`); `naval_submarine` 0 also stops the Malyutka lines SOV starts with.
- Verification (owner, cold boot, `-debug`): no `error.log` line from `common/ai_navy`; `observe`, then `imgui show ai_navy` on SOV a few months in: Taskforces tab shows `SOV_*` groups, and more than one `coast_defense` objective carries a fleet.
- Verification (save): `navy --fleets` SOV at 1938 and 1940 — several patrol fleets with distinct home bases, at least one with a mission (`patrol`) whose regions include 30 (Black Sea); production lines on destroyers / light cruisers, none on `naval_submarine` from 1938.
- Closed when: one campaign's 1940-41 saves show an SOV fleet on a mission in region 30 and every SOV `coast_defense` objective but at most one carrying a fleet (owner window), with SOV's submarine output only cruiser submarines.

### decision-remove-reactivation — PARKED (2026-09-27)
- State: code committed on `ai-rework`; PARKED at creation because OPEN is over its four-subject WIP limit. No harness owed (decisions + one event, not a `WA_AI_*` effect).
- Owner report: silent crash around 1941.12, "annexing Japan fixes it". Crash: `C0000005` in `CDecisionStatus::UpdateDecisionsToRemove` (hourly per-country decision update).
- Cause, **MEASURED** (owner-run bisection of save `1faa475b` 1941.12.27.19, each variant differing by one `decision_to_remove` block): crash at 20:00 whatever JAP holds. It stops if any one of the USA's six entries is deleted: `USA_provide_emergency_food_SOV` (days=1, the one expiring), `USA_execute_war_plan_orange` or the unrelated `USA_public_fireside_chat_war_support`. **DERIVED**: what matters is the list's size, not which entry sits in it; the only JAP link is war plan orange (its `targeted_modifier` on JAP/MAN/MEN) occupying a slot. **ASSUMED** (engine): the expiring decision's `remove_effect` does `activate_decision = USA_food_lend_lease` (a `days_remove` decision), which pushes into the container the engine is iterating; a full container reallocates under the loop.
- Change: both `remove_effect` sites that re-armed `USA_food_lend_lease` (`USA_provide_emergency_food_SOV`, and `USA_food_lend_lease` renewing itself) now fire hidden event `wa_usa_decisions.1` `hours = 1`, which does the `activate_decision` outside the removal pass (`events/wa_usa_events.txt`). Tooltip kept via `effect_tooltip`.
- Engine: **MEASURED** crash on `Operation Postern v1.19.3.0` (exception.txt and save header), not the 1.19.2 install AGENTS.md names. The closing reload must run on 1.19.3.
- Regression risk, **DERIVED** from the code: the only change is the time of the re-arm; old and new both re-arm with no condition.

  | t | old | new |
  | --- | --- | --- |
  | t0 removal pass | `remove_effect` runs, `activate_decision` inside the pass (the crash) | `remove_effect` runs, event queued |
  | t0+1h | re-armed decision already in the list; its `cancel_trigger` is checked on the engine's usual cadence | event fires, `activate_decision`; `cancel_trigger` is checked from here on |

  If `SOV_food_lend_lease` has ended or the `cancel_trigger` is already true at t0+1h, the new code re-arms and the next check cancels it, which is exactly what the old code did one hour earlier. No guard was added, so no behaviour was removed.
- Siblings: `GER_atlantik_wall_*` (7, `common/decisions/GER.txt`) re-arm themselves with `activate_decision` in `remove_effect`, on the human-player path only. Same pattern, not changed here. The `remove_effect` calls to own-country `activate_mission` (`JAP_military_offensive` → `JAP_military_offensive_ongoing`, `JAP.txt:778`; `SOV_operation_iskra`, `SOV.txt:8433`) are not treated as the same hazard. **MEASURED** (save): missions live in `active_timed_decision`, a list apart from `decision_to_remove`, and this campaign already holds a live `JAP_military_offensive_ongoing` (29 days left), so that path has run here without crashing. **ASSUMED**: the engine iterates the two lists separately.
- Closed when: the owner loads the original crash save on this build and it runs past 1941.12.28 with `USA_food_lend_lease` in the USA's `decision_to_remove` list on the next save (`decisions USA <save> --match food_lend_lease`).

### espionage-priorities — PARKED (2026-09-27)
- Owner follow-up 2026-12-17, local changes pending console and campaign checks. All AI countries,
  independent of the Soviet build. Give army infiltration first access to operatives after rescue.
  Prioritize defensive cipher strength and postpone optional naval work in a low-stakes land war.
- Verification on a test copy in observe mode, before and during a minor war, then during a major war:
  record agents, network strength, target, running operations, army token and upgrade sequence before
  `event wa_it.1 SOV`. Repeat with a maritime power. Check the context header and ranking in game.log.
  For this follow-up, require army infiltration first when available, no dropped rescue, defensive
  encryption ahead of optional diplomatic training, and naval work still available at sea.
- Campaign `44bfcf29` (`07621f079e`, 2026-12-17): **PARTIAL (2 new defects measured)**.
  PASS: defensive cipher build order maxed (`PD4/FD1/CS1:2/CS2:6/TC1/SP1` by 1939.6 on all 4 majors; SOV `diplo=0` through 1944.6); army-first window armed `1940.9.27` on SOV and launched `infil_army->GER` first (`1940.10.6`).
  DEFECT 1 (naval deprioritisation bypassed on GER): conquered Europe gave GER **57 dockyards** (`>= 30` `oceanic_dockyards`), triggering `WA_AI_ESPIONAGE_is_naval_profile` on target GER — SOV therefore upgraded `naval_department` 1→4 (`1940.7–1941.6`) and launched `infil_navy->GER` (`10.26`) ahead of `infil_air` (`11.2`).
  DEFECT 2 (agency defense cap): universal `PD4` + 1 CI op pushes major `defense` to `7.05–7.3`, capping 2-op `sub_network_strength_target` at `48.5–49.5 < 50` (ENG 0 infiltrations/ciphers on GER until 1944.4; GER 0 on SOV through 1944.6; SOV broke through GER only during GER's Oct 1940 0-CI lapse).
- Follow-up fix (2026-12-19, pending console + next campaign):
  1. `WA_AI_ESPIONAGE_triggers.txt`, `WA_AI_espionage_strategies.txt`, `wa_ai_espionage.txt`, `WA_TEST_intel_targets.txt`: **MEASURED** in campaign `753b1a53` (16/16 cells across FRA/GER/ENG/ITA/SOV) that `num_operatives = 3` on `WA_AI_intel_network_primary_build` caused the engine to skip `target_1` whenever a country had `< 3` available operatives, locking 1–2 op FRA (`1936.2`–`1940.6`, plus early-game majors/minors) onto `target_2` (ITA) and home CI with 0 agents on `target_1` (GER). Split primary build into mutually exclusive 3/2/1-op tiers (`WA_AI_ESPIONAGE_should_build_primary_network_3/2/1`, guarded by `_esp_ops > 0` on tier 1, backed by `wa_ai_espionage.operations.primary_build_operatives = 3` and `primary_build_operatives_mid = 2`, both registered `strict` in `tools/constants_registry.json`). Sibling audit: `WA_AI_boost_resistance_mission_1` (`num_operatives = 2`) is guarded at setter level by `operatives > 1`; `WA_AI_rescue_mission_2` (`num_operatives = 2`) only arms at `network >= 30` while not already running rescue (rescue needs 1 op at `network >= 20`). Console harness `WA_TEST_intel_targets.txt` adds a `build:` tier PASS? line (`sum<=1`, `tier=min(ops,3)` while building).
  2. `common/ideas/france.txt`: owner balance adjustment on `FRA_static_command` and `FRA_static_command_radios` (`army_intel_to_others` `-10.0` -> `-25.0`, `encryption_factor` `0.2` -> `0.25`, consecutive lines).
  3. `WA_AI_ESPIONAGE_triggers.txt`, `intelligence_agency_upgrades.txt`, `WA_TEST_intel_targets.txt`: generic continental-war override (`WA_AI_ESPIONAGE_should_prioritise_army_department_first`: `has_war = yes`, `NOT = { has_done_agency_upgrade = upgrade_army_department }`, `any_home_area_neighbor_country = { has_war_with = PREV is_major = yes has_capitulated = no }`) raises `upgrade_army_department` to `50000` (`factor = 500`, inside observed ceiling) and zeroes the 6 higher upgrades (`passive_defense`, `anti_partisan`, `training_centers`, `form_department`, `crypto_strength`, `crypto_strength_2`, `99.7%` draw probability) until lv 4 completes. Covers late-starting FRA in 1940, CHI vs JAP, ITA vs FRA, and ahistorical major continental wars without country tags; `WA_TEST_intel_targets.txt` prints `army_first=` and effective weights.
- Follow-up fix (2026-12-17, pending next campaign):
  1. `common/ai_strategy/WA_AI_espionage_strategies.txt`: raised `WA_AI_intel_network_primary_build` from `num_operatives = 2` to `3` (AI-only, no define touched: 3 ops in the same top-VP state reach `62-64.5 >= 50` against maxed WA `passive_defense` 6.0 + 1 CI op `7.05-7.3`, fitting the 5-op slate `3 build + 1 secondary + 1 CI`, then releasing to `2 op + 1 keep + 1 secondary + 1 CI` once `>= 50`).
  2. `WA_AI_ESPIONAGE_is_naval_profile` + `wa_ai_espionage.txt` + `WA_TEST_intel_targets.txt`: dropped `oceanic_dockyards = 30` and replaced it with `WA_AI_CONFIG_is_oceanic_naval_power` (`ENG/USA/JAP`) + `>= 8%` dockyard share so conquered-Europe `GER` (57–91 yards, `5.8–6.9%`) stays continental.
  3. `common/intelligence_agency_upgrades/intelligence_agency_upgrades.txt`: raised `upgrade_invisible_ink` and `upgrade_interrogation_techniques` from `0.1` to `50` (alongside `upgrade_suicide_pills`, right after `upgrade_army_department` `100`, global for all AI nations).
- State: code committed on `ai-rework`, SHIPPED-UNTESTED (owner console run owed, harness shared with `intel-adversary-targeting`); PARKED at creation because OPEN is over its four-subject WIP limit.
- Owner orders 2026-09-27: "Il faut des opérations pour libérer les agents capturés. Il faut que l'IA fasse les améliorations de cryptage et décryptage, avec les opérations de capture de cipher. Seulement après l'IA doit faire la résistance." Owner choices: resistance only lower priority (no hard gate); capture_cipher on the primary intel target only. Owner order 2026-09-27 (supersedes "only the crypto department jumps to the head"): agency upgrade build order "tous les niveaux de défense, puis création département crypto, puis les suicide pills, puis renseignement terrestre, puis naval, puis aérien, puis les améliorations du département crypto, et le reste"; operation order "rescue operative > infiltration operations > capture cipher > resistance" (owner: the infiltrate civilian / armed forces operations; blueprint stealing stays at 0; training centers — the only extra operative slot — right after defense; re-infiltrate a target whose token a steal-tech operation consumed); then "Anti partisan doit être sélectionné seulement si le pays occupe des territoires qui ont une résistance notable" and "réduit d'un ordre de grandeur les poids numériques".
- Cause, **MEASURED** (code): the WA rescue chain (`WA_AI_rescue_*`, 50 000 / 100 000) was dead — its setter `WA_AI_set_rescue_operative_target` was commented out in `events/WA_AI_misc.txt` and nothing else sets the variable; no strategy ran `operation_capture_cipher`; `upgrade_form_department` had `ai_will_do` factor 2 against 100-1000 for army/naval intel, passive defense, interrogation and suicide pills (`intelligence_agency_upgrades.txt`); resistance network missions sat at 50 000, level with the intel networks.
- Change: rescue setter rewritten on the vanilla `every_operative` / `operative_captor` idiom (`operation_strat_effects.txt`) and called again from the background pulse, with three exits (captor releases/loses the operative, captor no longer exists, 180-day window `WA_AI_rescue_window` runs out → 180-day `WA_AI_rescue_cooldown`); agency upgrade `ai_will_do` ladder in owner order (passive defense 50 000 > training centers 5 000 > crypto department 500 > suicide pills 50 > army intel 5 > naval 1 > air 0.5 > four crypto improvements 0.25 > the rest 0.1; ×10 steps at the head, ×2-×5 in the tail so no weight goes under 0.1 — owner choice after the lessons review flagged 0.001-0.05 weights near the **ASSUMED** fixed-point step; blueprint stealing 0; sum ≈ 106 k); anti-partisan sits at the defense rank (50 000) only while the country controls a state with `has_resistance` and resistance > 25 (`@ANTI_PARTISAN_MIN_RESISTANCE`, vanilla 0-100 state scale as in `LaR_historical_operations.txt` capture_tito), else factor 0, and the four `intelligence_agency_branch_desire_factor` strategies of `default_agency.txt` (+100 % to +2 000 % per branch) removed so nothing rescales a rank; four new infiltration strategies on `WA_AI_intel_target_1` (army 70 000 > navy 68 000 > airforce 66 000 > civilian 64 000), each once (its token), a running one kept armed, gated by `WA_AI_ESPIONAGE_can_infiltrate_primary_*`; new `WA_AI_capture_cipher_operation` (45 000) on `WA_AI_intel_target_1`, gated by the new decision trigger `WA_AI_ESPIONAGE_can_capture_cipher_on_primary` (`WA_AI_ESPIONAGE_triggers.txt`), which mirrors the operation's own requirements (department, `mechanical_computing`, network ≥ 50, target not fully decrypted) and yields to a rescue at start, but keeps an operation already running armed (`is_running_operation`) through network decay or a rescue; the build/keep switch of the primary network reads the decision triggers `WA_AI_ESPIONAGE_should_build/keep_primary_network` (over the observation `WA_AI_ESPIONAGE_is_primary_network_built`), so the 50 has one `@` (`@INTEL_CAPTURE_CIPHER_NETWORK`), registered as a mirror of `operation_capture_cipher` in `tools/constants_registry.json`; resistance network missions 50 000 → 25 000 (operations stay 20 000). Resulting operation order: rescue 100 000 > infiltrations 70 000-64 000 > capture_cipher 45 000 > resistance 20 000 (network missions: rescue / primary 50 000, secondary 40 000, resistance 25 000).
- Regression risk, **DERIVED** from the code: (a) while any operative is captured, the rescue gate switches off every WA intel, capture-start and resistance strategy (existing design of the `NOT = { has_variable = WA_AI_rescue_operative_target }` terms, now live). Bound, at the real cadences (background pulse MTTH 2 days; rescue op 35 days after network 20 + national coverage > 0; network build time **ASSUMED**):

  | t | event | gate |
  | --- | --- | --- |
  | t0 | operative captured | open |
  | t0 + ≤ 2 d | pulse names the captor, window flag 180 d | closed (running capture_cipher and counter-intelligence keep going) |
  | t1 | rescue network reaches 20 → 35-day operation | closed |
  | t2 success | operative freed → next pulse clears the target (≤ 2 d) | open |
  | t2 failure / captor dead | retries while the window lasts; a dead captor clears at the next pulse | closed / open |
  | t0 + 180 d (+ ≤ 2 d) | window runs out → target cleared, 180-day cooldown | open for ≥ 180 d |

  So one captor closes the gate at most ~182 days, then leaves it open at least 180 days (worst case ≈ half the time while operatives keep being captured); (b) every AI agency now follows one build order: passive defense first (4 levels at 60 days; anti-partisan's 2 levels too, only for an occupier with notable resistance), then training centers, then the crypto department; **ASSUMED**: `ai_will_do` of an agency upgrade is evaluated in the owner's country scope (the engine doc example uses `is_major`); interrogation (200 before) drops to the tail; `default_agency.txt` branch weights no longer favour crypto for Bletchley/MI6/OSS/SS holders; **ASSUMED**: whether the engine takes the top weight or draws by weight (the ×10 steps hold for both, not strictly for a weighted draw); (h) the civilian infiltration waits for network 50 (it needs 35) — one threshold for all primary operations; (i) the vanilla weekly `run_generic_operation` (900) can still pick an infiltration on its own target; (j) an infiltration re-arms whenever a steal-tech operation consumes its token (owner-accepted); (c) capture_cipher needs 3 free operatives — a country with fewer never runs it; (d) **ASSUMED**: `is_fully_decrypted` accepts a `var:` target, `every_operative` / `operative_captor` behave as in the vanilla weekly effect, and a strategy dropping out of `enable` does not cancel an operation already running — the harness prints the gate terms.
- Verification (save): the agency upgrade list of an AI major around 1940 reads defense levels, then training centers, then the crypto department, then suicide pills, then army / naval / air intel; anti-partisan only on a country occupying a state with resistance > 25.
- Verification (owner): cold boot with `-debug` and no new `error.log` line from the removed `default_agency.txt` strategies or the new files; then console `event wa_it.2` on a 1940+ save with an agency that has captured operatives or the crypto department: "INTEL TARGETS" lines `rescue: ... PASS?=1` and `cipher:` terms consistent with the game UI (agency screen: department built, network on target_1, decryption state).
- Closed when: console PASS, and one campaign shows an AI major with the crypto department before its second upgrade, at least one finished `operation_capture_cipher`, and a captured operative freed by `operation_rescue_operative`.

### intel-adversary-targeting — PARKED (2026-09-27)
- Owner follow-up 2026-12-17, local and unverified. Keep a threatening major on the land frontier
  eligible during a secondary war. Compare the stored and independently ranked targets with
  `event wa_it.1 SOV` during the Winter War and after peace. Repeat with an allied Germany.
  A hostile major sharing the frontier must outrank a distant peacetime rival. An ally must never
  be picked. Check both targets are distinct and compare the selected target with the actual network.
- Campaign `44bfcf29` (`07621f079e`, 2026-12-17): **CAMPAIGN-OK (console still owed)**.
  **MEASURED**: SOV held `JAP(c3)/GER(c3)` throughout the Winter War (`1940.1–.2`, never pivoting to FIN `c2`), then `T1=GER(c3)/T2=JAP(c3)` continuously from `1940.7`→`1941.6` (`c4` at war). GER pivoted cleanly `FRA(c4)/SOV(c3)` → `SOV(c3)/ENG(c2)` on France's fall. ENG/JAP kept `c1` power order.
- State: code committed on `ai-rework`, SHIPPED-UNTESTED (owner console run owed); PARKED at creation because OPEN is over its four-subject WIP limit.
- Owner report: "GER currently spies on POL and then BEL. Would prefer if they spy on ENG and then SOV." Owner ruling 2026-09-27: keep a generic system; the inherited Expert-AI collaboration logic is wrong for WA, where collaboration is worth little; countries spy on their adversaries, priority on the most powerful. Owner choices: at peace the adversaries are the majors `WA_AI_THIS_is_threat_to_PREV` names; power = factories + 5 × divisions; remove every collaboration strategy.
- Cause, **MEASURED** (code): `WA_AI_set_collaboration_target` (`WA_AI_espionage_effects.txt`, GER only, fascist only) walked a fixed list POL → FRA → BEL → HOL → YUG → SOV and put intel network + `operation_collaboration_government` on the first valid one at weight 50 000, drowning the engine scorer (majors/enemies at 100-300, `scorers/country/operative_mission_scorer.txt`). ENG was never a candidate. The filter skips a target already under a running collaboration operation, which moves the target down the list (POL → BEL is that shape; **ASSUMED** which filter term skipped FRA). The effect also leaked `break = 1` into `WA_AI_set_boost_resistance_target`'s default-break loop in the same event (lessons-log "The shared `break` temp variable leaks").
- Change: `WA_AI_set_intel_network_targets` (every AI, every background pulse, ≥ 1 operative) ranks candidates by the new shared `WA_AI_MATH_country_power_score` (factories + 5 × divisions; the railway enemy ranker now calls it too, same formula, no behaviour change there) — at war the living enemies, at peace the majors that are threats — with a ×1.2 bonus for the current targets (`@INTEL_INCUMBENT_FACTOR`, against rank swaps between 2-day pulses), and stores the two best in `WA_AI_intel_target_1/2`. Strategies: 2 operatives on target 1 while its network < 50 then 1, weight 50 000; 1 operative on target 2, weight 40 000. Removed: the GER collaboration target setter, its three WA strategies (collaboration network ×2 + operation) and `GER_collaboration_on_NOR`. Kept: counter-intelligence, boost-resistance, rescue, `GER_rescue_mussolini`.
- Regression risk, **DERIVED** from the code: (a) every AI with an operative now gets WA-weighted network strategies, not only GER — minors spend their operatives on the strongest adversary instead of the engine's default spread; (b) GER no longer runs collaboration on POL/FRA/BEL/HOL/YUG/SOV/NOR, so any capitulation speed-up it gave is gone (owner-accepted); (c) at war against a minor only, the target is that minor even if a major threat exists; (d) the rescue gate `WA_AI_rescue_operative_target` is never set (its setter is commented out), unchanged; (e) the removed effect leaked `break = 1` into `WA_AI_set_boost_resistance_target` whenever GER had a collaboration target, so GER's boost-resistance targeting (weight 50 000, 2 operatives, competing for the same operatives) now runs again; its uninitialised `owned_states_controlled_by_enemies` temp is now set to 0 at its head; (f) a capitulated enemy that still fights is not a candidate (`has_capitulated = no`), by design; (g) **ASSUMED**: `operatives` is a live engine variable (only precedent is the boost-resistance gate) — the harness prints it.
- Verification (owner console): `event wa_it.2` on a 1937 save and on a 1939.10+ save; `logs/game.log` "INTEL TARGETS": header 1 1 1 1 0, `operatives` > 0 and target names that resolve, `PASS? match_1=1 match_2=1` for every AI major, peace candidates > 0 (1936-37 USA/SOV/ENG as threats to GER); GER at war reads its top targets among ENG/FRA/POL in 1939, SOV and ENG in score order after 1941.6.
- Closed when: console PASS on both saves, and one campaign's monthly saves show GER's intel networks on ENG from war entry and on SOV from 1941.7 (network strength read from the save).

### fra-reserve-war-dump — PARKED (2026-09-27)
- State: code committed on `ai-rework`, not yet campaign-checked; PARKED at creation because OPEN is over its four-subject WIP limit. No harness owed (`WA_reserves_*` + one CONFIG trigger, < 40 lines, no `WA_TEST_reserves`).
- Owner orders 2026-09-27: "L'IA française doit tout déployer si en guerre"; then "Il faut tout déployer si les réserves sont équipées à 75%".
- Cause, **MEASURED** (code): `deploy_reserves_infantry` `ai_will_do` (`common/decisions/_reserves.txt`) has base 4000 and three factor-0 vetoes; for FRA the reachable one is `[reserve-capacity]` `WA_reserves_is_over_capacity` (≤ 24 MIL and > 20 divisions, ≤ 49 MIL and > 40, or ≤ 99 MIL and > 80). The other two need the ENG or GER archetype.
- Change: new CONFIG archetype `WA_AI_CONFIG_is_reserve_war_dumper` (FRA); new decision trigger `WA_reserves_should_deploy_at_war` (archetype AND `has_war` AND `reserves_equipment` ≥ 0.75, file-scoped `@RESERVES_WAR_DUMP_MIN_EQUIPMENT`; the only writer of 0.75 is `FRA_levee_en_masse`, `national_focus/france.txt`; `recruit_more_reserves` only raises it to 0.5, never lowers it); each of the three vetoes now also needs `WA_reserves_should_deploy_at_war = no`. Peace (early mobilization) keeps every veto. The `available` block (`WA_reserves_can_deploy`: manpower > 150 499, significant enemy, no war with VIC, surrender ≤ 0.8) is unchanged, so "all" means all the bank the decision can pay for.
- Regression risk, **DERIVED** from the code: an at-war FRA over its MIL tier that has taken `FRA_levee_en_masse` now fields its whole bank (20 at start, +10 per focus/recruit) at 0.75 spawn equipment in batches of 10, one per day, throttled only by 150 k manpower per batch; without the focus (0.1 default, 0.5 after a recruit) every veto holds as before. 0.75 is spawn equipment, not field fill: the MIL-tier assumption of `[reserve-capacity]` (industry cannot keep the extra divisions supplied) still applies to the dumped army. Measured precedents of under-equipped dumps: `eng-reserve-wave` (ENG 40 divisions at 0.3 eq over 1945.2.1-5, zero alive a month later) and `reserve-capacity` (ROM `wa_ai_fielded_eq_ratio` 0.55–0.68, reserve waves at org 5.6). "At war" is any war passing `WA_reserves_can_deploy` (a major or ≥ 0.25 IC-ratio enemy), overseas included. Also reaches an exiled FRA (Free France) or a post-civil-war FRA splinter at war while it controls a state and has the manpower. **ASSUMED**: FRA's MIL/division count at war entry (no measured cell in this file).
- Closed when: a campaign on this build shows FRA `reserves` = 0 within the first month of its first war against a major (bank ≥ 10 at entry, manpower > 150 k) AND most of those reserve divisions still in `army FRA` one month after the wave (the outcome, not only the order); probes `var FRA "^reserves="`, `army FRA`, `buildings FRA --match arms_factory`, `var FRA "^wa_ai_fielded_eq_ratio="`.

### italian-light-infantry-retirement — PARKED (2026-09-25)
- State: code shipped, SHIPPED-UNTESTED; parked because WORK.md already exceeds its four-subject WIP limit. Owner console run and campaign verification remain owed.
- Owner request: all Italian AI `Light Infantry template A` through `Z` divisions, as well as the starting `Divisione Coloniale`, must be disbanded in 1940.
- Symptom, **MEASURED**: campaign `02795c2d` has five `Divisione Coloniale` and one `Light Infantry template F` in June 1940. The F division stays on its light template through February 1941; one colonial division is still light in June 1945. Campaign `73c03fd3` retains five colonials in June 1940; their IDs never convert before disappearing across 59 monthly saves.
- Change: Italy-AI-only monthly retirement from the first 1940 pulse; remove the named colonial and every lettered Light Infantry template with `delete_unit_template_and_units` and `disband = yes` so equipment and manpower are returned. No war-entry flag or historical-faction gate. Mixed Ascari divisions are outside the requested light-template set.
- Regression risk, **DERIVED**: Italy loses five or six fielded divisions in the 1940 sample saves, and an ahistorical Italy could need those divisions immediately. The removal is the owner's explicit outcome; retaining its heavy infantry target and refunding the disbanded resources limits the loss. **ASSUMED**: a fresh campaign may give lettered designs different compositions; the exact requested A–Z name set still retires. Unconditional name-specific delete calls on an absent template need the console no-op/idempotence check; `has_template` cannot guard this because it misses decommissioned copies that still field divisions.
- Verification (owner console): cold boot; load an ITA-AI save from just before and from after 1940.1.1; under `observe`, run `event wa_test_tmpl.5 ITA`. Read the `ITALIAN LIGHT INFANTRY RETIREMENT` pre/post/re-run lines in `logs/game.log`: pre-1940 gate 0 and no change; post-1940 gate 1, light-majority count falls by the targeted divisions seen in the pre-save, second pass unchanged and no errors for absent template names. The named-template counts are diagnostic only: `has_template` misses decommissioned copies; save division IDs decide the result. Check a non-ITA AI under `observe`; use a separate player-ITA save for the human negative control (never `tag` into the AI).
- Verification (campaign): `plans.py ITA <1940.1/2 monthly save> --templates` shows zero `Divisione Coloniale` and zero `Light Infantry template A`–`Z` divisions; `savegame.py army ITA` closes the deployed total. The heavy `Infantry template C` remains. Check 1940.6 and 1941.1 for recurrence.
- Closed when: console PASS and one new campaign's monthly saves meet the 1940.1/2, 1940.6 and 1941.1 checks.

> **Campaign `1ac7e4ea` scored 2026-08-27** (cloud, `dlcs=257535`, BHU observer, 120 monthly saves
> 1936.2-1946.1, unbranched, build = HEAD `cd234cc51` — DERIVED from commit 13:49:54 / first save
> 13:52, MEASURED by `wa_tlm_version = 32` first and last save + live `wa_tlm_llr_recv_*` arrays).
> F1-F4/F7 PASSED near-historical (war 1939.9.13, France 1940.6.23, Barbarossa exact 1941.6.22.13,
> Pearl Harbor 1941.12.4, Franco 1939.7.24). **F5 FAILED — stalemate, not collapse**: GER 51/53 own
> states, 307 divisions in monotone GROWTH, holds Paris (liberated 1944.6.19, re-lost by 1946.1);
> East a stalled grind (only Kiev fell, 1942.7.29); West HALF-alive — Torch 1942.10.1, D-Day
> 1944.6.9 on schedule, Normandy front manned (USA AG5 49 div, created 1944.6.13), North Africa
> French ground at 1945.6 (32/36 provinces) — but no Rhine crossing, ever. **The
> allied-invasion-foothold-deadlock candidate is FALSIFIED as a cause on this run**: France was
> never fully occupied (FRA keeps 12-19 metropolitan states all war → continuous land front, no
> landing needed), and the zero-type-3 census reproduces on a HEALTHY western arc — invasion
> orders live < 1 month (Torch orders present 1942.9-10, gone 1942.12; D-Day consumed inside
> 1944.6) so a monthly type-3 census cannot discriminate deadlock from health. If re-proposed, the
> candidate needs an OUTCOME metric (far-shore provinces over time), not an order count.
> **[reserve-quality] v2 verdicts**: conversion **PASS** twice (USA bank −20 → deployed +19 in
> Dec 1941; RAJ −30 → +37 at 1942.1-3), tier veto **PASS** on its real cell (RAJ 1939.10: 22 MIL /
> 30 div / bank 30 held; ≤24-MIL-at-40+-div cell empty this run), timing **FAIL** (USA's residual
> 10 banked frozen 1942.1→~1942.7 at 345-493 MILs — the veto is FALSE there; suspect upstream
> `WA_reserves_can_deploy` bars, e.g. `has_manpower > 150499`, not the tier rule — SAF 10 banked /
> 34 MIL / 4 div and AST/NZL never banking point the same way), ENG leg **FAIL** (bank 40 → 0 over
> 1945.2.1-5 with the British Isles INTACT — MEASURED zero home provinces lost; DERIVED suspect:
> IRQ at war with ENG since 1945.1.14 tripping `any_home_area_neighbor_country`, i.e. the Middle
> East counts as "home area"; console/live check needed, not save-decidable).
> **Candidate validation pass 2026-08-27 (owner doubt, three subagents, six-boxed each):**
> **(1) eng-reserve-wave — REAL, re-stated.** MEASURED: the release dumped 4 batches = 40
> unequipped divisions (create_unit 0.3 eq / 0.3 xp) into London over 1945.2.1-5
> (`days_remove = 1`, no throttle) and **ZERO survive to 1945.3** — the "1 survivor" first
> reported was pre-existing div 107628 (byte-identical strength both saves); killing closure:
> `post_mortem` records +41 in the month vs +1/0 in adjacent months, and 20 + 40 − 41 = 19
> exact. The `:206` unconditional-debit suspicion is KILLED as the cause (spawn fired; the
> hazard stays latent). Mechanism: the ENG brake `WA_reserves_is_expeditionary_only`
> (`WA_reserves_triggers.txt:287-292`) is defeated by its own AND-preconditions exactly when
> ENG is losing — IRQ at war 1945.1.14 (home-neighbour term) or `surrender_progress > 0` (22
> states lost); which term = not save-decidable, one console read settles it. Where the 40
> died (Tunisia front vs sea transit) is the engine boundary, ASSUMED.
> **(2) can-transit-attrition — REAL; the OWNER's mechanism CONFIRMED, the first verdict's
> "empty request set" REFUTED by his objection.** Owner: "CAN construit, mais perd ses divs à
> cause du convoy raiding" — tested on the 61-monthly-save conveyor-reset series (the
> discriminator snapshots cannot give): CAN builds CONTINUOUSLY — **16 divisions deployed
> 1941-1946, training queue occupied 59/61 months** (~3.1/year, one at a time, ~5 months and
> ~18.5k manpower each) — and **≈15 leave the OOB (±5)**. Not lent (0 `expeditionary_owner`,
> whole-file scan), and essentially NEVER in land combat (`last_combat_date` null in 47/61
> months, 3 episodes in 10 years): deaths cluster the month AFTER a high at-sea reading on
> transatlantic runs (1943.8: 4/4 divisions embarked, one sea province → 1943.9: 3 lost;
> destinations Dorset/Sussex/Algiers/Gabès), `efficiency_due_to_lost_convoys` 0.875-0.93 on
> live routes. "Sunk in transit" is DERIVED (a country's own convoy/at-sea division losses
> are not serialised; failed-invasion residual for the minority under front orders). The
> first verdict's snapshot read one-at-a-time building as an idle queue — its residue that
> STANDS: the build rate is also LOW in absolute (1-2 conveyors, never a backlog; ~3/year on
> 100 MILs while 153k own rifles bank and CAN→SOV runs 206k IC) — CAN builds slowly AND
> loses what it builds; both levers are real. Method note for future probes:
> `division_names_tracker`/`post_mortem` is a freed-NAME pool (consumed on reuse, count can
> FALL), never a cumulative death ledger — the conveyor-reset series is the valid counter.
> **(3) eng-zero-armour — KILLED, TELEMETRY-ARTIFACT, do not admit.** Ground truth
> (`plans.py --templates`, 4 dates): ENG held 3-5 armour + 1 mech divisions CONTINUOUSLY, on
> front orders, 72 factories on tank chassis at 1943.6, ~2 340 own-built hulls in stock.
> `wa_tlm_comp_armor/mech`'s lowest band is `size > 4` (`WA_TLM_core.txt:659/:675`) so the
> gauge floors to 0 below 5 divisions; the hist "spikes" are the band crossing exactly 5
> (5/34 = 14.7059, 5/43 = 11.6 — both reconcile to printed precision). Meta-defect recorded
> in F8: the comp gauges are unusable below ~5 armour divisions (band index over real count) —
> a WA_TLM fix is its own candidate (meta, owner request required). The real residue folds
> into F8's ENG attrition 43 → 19 (active losses at the last save, `num_armies_for_training`
> 24.5 vs 19 tell). Candidates (1) and (2) admissible; none admitted this session (WIP limit;
> owner decision).

> **Campaign `24933fb9` scored 2026-08-27** (cloud, `dlcs=257535`, BHU observer, 118 monthly saves
> 1936.2-1945.11, unbranched, build = HEAD `2f16ec583` — DERIVED from push 03:46 / run 04:05, and
> MEASURED by two fingerprints: CAN's 10 `Reserve Divisíon` deployed 1939.11 (`eb7338da4`) and ITA's
> 5-state AOI buffer (`4044dea78`). `wa_tlm_version = 31`, no bump in the batch). F1-F9 in the
> checklist. **Headline: first campaign of six where Germany actually COLLAPSES** (controlled states
> 115→72 over 1943.6→1945.11, fill 0.71, SOV on German soil, HUN/ROM flipped) — but won from the
> East alone. **The Western arc inverted after Torch**: landings (1942.11) took Algeria only, GER
> seized Tunisia (Case Anton), El Alamein fell 1943.1-2, Cairo 1943.5 (ITA), Suez 1943.7, and the
> Allies held zero Libyan provinces to the end; Tunis is still German at 1945.11. **Root MEASURED
> for the invasion half: ENG/USA/FRA hold ZERO type-3 orders anywhere on the map for 30 months
> (1942.12→1945.6).** Six-box diagnosis (2026-08-27): the closed loop
> `WA_AI_MILITARY_ALLIES_invasion_cap_without_foothold`
> (`WA_AI_MILITARY_FACTION_ALLIES_INVASION.txt:304-318`) — enable `NOT has_western_foothold` never
> goes false because its own -100 `invasion_unit_request` on every enemy prevents the foothold that
> would disarm it; contributing: `dday_hold` branch 1 (-2000 pre-1944.3), the scripted-target
> reservation on GER (re-stamped monthly 1942.12→1944.9), `dday_fire_INVASION:739-744` carrying the
> unfixed date/JAP pair its FRONT twin was cured of, and FRA under `minor_allies_dont_invade` for
> the whole war. Post-landing freeze exonerated (inert ~26 of 30 months). ASSUMED (engine): whether
> -100 floors the request and whether entries sum per target — owner `imgui show ai-strategy` on
> ENG 1944.6 (`invade` + `invasion_unit_request` trees) separates them. **Candidate subject, not
> admitted (WIP limit): allied-invasion-foothold-deadlock.** Second candidate, sharpened from
> `8f9b5653`: **CAN never rebuilds** — 2-4 divisions 1941-1944 on 104 arms factories (the reserve
> batch deployed then was consumed by 1942; the army-building gap is upstream of any reserve grant).
> **USA half diagnosed and first lever SHIPPED 2026-08-27 `[reserve-quality]`** (owner order "l'US
> doit déployer toutes ses divisions de réserves"): MEASURED — USA bank frozen at `reserves=30`
> 1941.12→1943.6 while fielding 4 divisions with 2.5M free manpower (owner console), the
> conscription-law chain ruled out as binding. Blocker = `WA_reserves_is_expeditionary_only`
> (overseas-only war → deploy factor 0). Fix: `num_divisions > 29` added to the veto — under 30
> divisions the reserves ARE the army and the bank opens; ENG (36-75 divisions all war) stays
> vetoed so the blessed fewer-better-divisions behaviour is untouched. Retroactive on a running
> save (the decision re-evaluates). Probe: next campaign, USA `reserves` variable drains to 0
> within 3 months of Pearl Harbor and deployed count jumps by the banked amount.
> Reviews 2026-08-27: architecture CONCERNS (header cut to rule-7 length, RAJ-bar independence
> written) + lessons CONCERNS, resolved as follows. **Drain table (USA, deploy = 10/batch,
> decision cost 5 PP / 1 day):** t0 army 4 bank 30 → t1 14/20 → t2 24/10 → t3 34/0 — the third
> deploy passes because 24 < 30, so the USA case reaches bank = 0 and the owner's "toutes" is
> met. **Residue accepted, in writing:** a bank large enough to carry the army past 29 mid-drain
> strands its remainder (max bank 100 → worst residue 70 at army 29) — that IS the
> fewer-better-divisions intent re-arming at 30+ fielded; and attrition back under 30 redeploys
> it, i.e. reserves replace losses — intended, not flap. **Micro-dump interaction closed
> (DERIVED):** recruiting a batch needs > 200k manpower AND > 15k equipment stock
> (`WA_reserves_meets_recruitment_threshold`), out of reach of a < 5-MIL country, so a banked
> create_unit dump past the 5-division cap has no realistic population.
> **[reserve-quality] v2 shipped 2026-08-27 (owner rulings, USA fork save 1944.6.20):** the flat
> division bar replaced by a capability gate — the bank exists to bootstrap a small army into a
> training snowball (USA/CAN); it stays shut when materiel is the limiting factor: MIL tiers
> (≤24 MILs closes above 20 div, ≤49 above 40, ≤99 above 80, 100+ never size-vetoed) OR new
> `WA_AI_CONFIG_is_reserve_materiel_limited` (ENG — owner chose "ENG reste fermé" over pure
> capability: its MILs build air/sea, no land stocks at war entry). Calibration MEASURED at war
> entries (24933fb9): RAJ 1939.10 22 MIL/50 div → closed; CAN 15/14 → open (snowball case); ENG
> 134/31 → closed by archetype; GER 243/107 → open (veto moot, home neighbour at war — escape
> superseded 2026-09-05 `[reserve-capacity]`: tiers now hold in every war); USA 1942.1
> 340/7 → open; RAJ 1942.1 91/48 → open (industry grew into its army). Stock gating measured and
> REJECTED: RAJ holds 53k infantry eq at entry (licences) while CAN holds 11.6k yet must open —
> stock separates neither pair. Trigger symptom: USA fork 1944.6.20 `reserves=30` frozen at 59
> divisions — vetoed by the flat bar (owner commit 40b656379 lowering 29→20 tightened the veto
> further and strands 10 even in the drain case; superseded by the tiers). Probes: USA drains to
> 0 next campaign; ENG bank (40 at 1944.6) never drains while its war is overseas-only; a ≤24-MIL
> country at 40+ divisions never drains.
> **Second half (106→47 gap beyond the bank) — INCOMPLETE, build delta CLEARED.** MEASURED sweep
> of `ed109de9d..2f16ec583`: zero `force_build_armies`/`ai_wanted_divisions_factor` changes; the
> defines dedup (`fc1e82a7f`) changed no effective value (all removed lines were already-dead
> earlier duplicates); template-flag renumber orphan-free; the PRODUCTION/pp commits carry no
> training lever reaching USA/CAN-but-not-GER. Top structural candidate (PRE-existing, not a
> regression): the `role_ratio` residual stack in `WA_AI_PRODUCTION_DEFAULT_army_composition.txt`
> — the two USA-only subtractor blocks (expeditionary_mechanization -30, infantry_floor) sit on
> the deepest stack, and the file's own comment records USA's infantry want going NEGATIVE and
> training stopping (campaign 9be92c89); the in-range cavalry deletion returned +5 near that
> cliff. Deciding read (owner console): `tag USA` / `tag CAN` / control `tag GER` →
> `imgui show ai-strategy`, the **role_ratio per-type tree** — USA infantry row at/below -100
> with armour rows positive confirms; positive infantry row refutes and moves the ladder to the
> truck floors. Live rival, unexcluded: campaign variance (USA at 4 in 1942.6 is six months
> after entry; `8f9b5653`'s 106 was a 1944.6 reading on the same veto).

> **Campaign `8f9b5653` scored 2026-08-25** (cloud, `dlcs=257535`, BHU observer, 117 monthly saves
> 1936.2-1945.10, unbranched, build = HEAD `ed109de9d` by a 4-minute commit->run gap,
> `wa_tlm_version = 31` first and last save). It is the first campaign carrying **all four** OPEN
> subjects' code. Per-subject verdicts are in each body below; F1-F5/F7/F8 are in
> `.claude/skills/wa-campaign-checklist/references/checklist.md`. **The campaign's headline is not
> any of the four subjects**: every upstream fundamental passed (war 1939.9.1 exact, France 1940.6.30,
> Barbarossa on the hard date, Pearl Harbor exact, `d_day_happened` 1944.6.9) and Germany still
> finishes **53/53 states, 436/436 provinces, 321 divisions and growing**, with Paris German at the
> last save. The three OPEN subjects that touch the western/Mediterranean arc are all downstream of
> that.

### naval-invasion-discipline — SHIPPED-UNTESTED (2026-09-25)
- Owner order 2026-09-25 ("implémente sur un fork de ai-rework"), branch `ai-rework-naval-invasion`.
  Intended behaviour: scripted landings and ENGINE-planned ("organic") invasions coexist without
  conflict; organic invasions happen only when the land war does not need the divisions, one
  beachhead at a time, close to a held coast, and every beachhead attacks out; the navy supports
  invasions ahead of routine escort. Design: `documentation/AI_INVASION_COEXISTENCE_PROPOSAL_2026-09-25.md`
  (audit of Sheep's KR Japan AI: `documentation/AI_NAVAL_KR_JAPAN_AUDIT_2026-09-25.md`); spec
  `documentation/WA_AI_MILITARY_SYSTEM.md` §27.
- Symptoms it rests on, MEASURED: JAP organic windows date-bound to 1941.12.1-1942.3.15 and nothing
  after mid-1942; the only strike-force template needs 2 CV + 2 BB + 10 CL (GER/ITA/SOV/FRA form none,
  209 saves of `73c03fd3` / `e953ae9b`); `naval_invasion_support` 4-15 under `convoy_protection`
  15-30 in `goals_generic.txt`; 34-47 % of majors' ships without an active mission at 1943.6.
- Change: R1 per-theatre land-front hold, R2 organic freeze, R3 leash, R4 beachhead rush (scripted
  and organic, renewed while cut off), R5 stall reset, T1 (JAP windows yield to the calendar),
  N1 goal 12-24, N3 fair-share posture + per-region sea control (generated,
  `tools/gen/gen_naval_sea_control.py`), N4 supremacy +50, N6 training 0.99, N7 Med dominance 100.
  Every organic rule steps aside while the calendar claims the country (reservation / freeze).
- Gates run: `check_ai_layers.py` - only the pre-existing CONFIG-LIVE error, ratchet counts
  unchanged; `check_constants.py` - only the 3 pre-existing `[production_armor_maintenance_floor]`
  DRIFT errors; `gen_naval_sea_control.py --check` exit 0; brace balance / BOM clean on every
  touched script. Reviews: wa-architecture-reviewer + wa-lessons-reviewer - first pass CONFLICT
  (ROOT/FROM binding, R1 global lock, stacking vs named plans, R4 exit), resolved in two revision
  passes; residual CONCERNS stated in §27 (named-plan mirror kept by hand, T1 tag payload, WEST
  lumps the Eastern Front with the Channel).
- Harness (owner, console, cold boot, mid-war save 1942+): `event wa_nid.2` → `logs/game.log`,
  "NAVAL DISCIPLINE TEST". Recipe and expected values: `events/wa_test_naval_discipline.txt`.
  Paste the first run here.
- Probe: `WA_TLM_nid_*` (TLM doc §6j, `wa_tlm_version = 41`).
- Verification (console): per major, `ships` sum == `num_ships`; stored S / ratio equal the
  recomputed ones; R1 terms match the printed formula; after a landing the landed state is listed.
- Verification (campaign): `nid_bh_n` rises in every scripted-landing month; `nid_flip_n` ≤ 4 per
  major; the 1943 Italian beachheads advance out of their landing states within 30 days; on a
  Competitive run JAP lands organically after 1942 (`nid_org_n` > 0).
- Closed when: one campaign shows the Italian beachheads breaking out AND an organic landing by a
  major after its land front stalled, with no posture flapping.

### phoney-war-no-reich-bombing — SHIPPED-UNTESTED (2026-09-20)
- **Follow-up (2026-12-19, hidden AI blackout recon compensation — pending console + campaign):**
  - Symptom, **MEASURED** (`753b1a53`, `1940.1`–`1940.5`): because HOI4's `strategic_air_importance` has no mission/aircraft filter (`_documentation.md:124-126`), the `-190 000` Reich blackout also blocks AI France's 3 deployed `scout_plane` wings from reconning Western Germany (leaving FRA→GER `p5` at `2.3%` in May 1940 instead of `~20–25%`), and lifting the blackout would re-enable Phoney-War bombing.
  - Change: added AI-only weekly `add_intel` pulse (`WA_AI_ESPIONAGE_apply_blackout_recon_compensation` in `WA_AI_espionage_effects.txt`, gated by `WA_AI_ESPIONAGE_should_compensate_blackout_recon` in `WA_AI_ESPIONAGE_triggers.txt`, wired in `WA_AI_misc_on_actions.txt` `on_weekly`) injecting `@BLACKOUT_RECON_WEEKLY_ARMY_INTEL = 2.6` into the decaying `EVENT` pool (`00_defines.lua:3846-3852`, `0.985/day`, steady state `23.3–25.9%`, mean `24.6%`) against bordering enemies holding Reich near-ring regions `6/7/8`, only while `should_avoid_reich` + `should_black_out_reich` + `NOT = { theatre_contested_western_europe }` + deployed `scout_plane > 0`. Stops on WEU contest/blackout lift so the `EVENT` pool decays smoothly (`22.5%` +7d, `20.2%` +14d, `15.9%` +30d, `10.1%` +60d; bounded additive overlap `~22.8–30.1%` with organic `AIR_RECON` climbing from `2.3%` to `4.6%` at +21d and `<=20%` cap). Full rationale & retirement condition documented in `documentation/WA_AI_MILITARY_SYSTEM.md` §18 and cross-referenced in `WA_AI_MILITARY_FACTION_ALLIES_AIR.txt`. Harness read-out + pulse check added (`recon:` line in `WA_TEST_intel_targets.txt`).
  - Console check: on `1940.1_Jan.hoi4` (Phoney War), `event wa_it.1 FRA` prints `recon : armed=1 expected=1 blackout=1 weu_contested=0 scout>0=1 targets=1 PASS?=1` and FRA's army intel on GER increases by `~2.6%`; on `1940.6_Jun.hoi4` (WEU contested), `weu_contested=1 armed=0 PASS?=1`.
- **Campaign `e5274e03` scored 2026-12-06** (cloud, 1.20.1): NOT MET (strict), same shape as `73c03fd3`. War GER-POL 1939.9.21.3, GER-ENG/FRA/Commonwealth 1939.9.21.4; France falls 1940.6.30. Five GER states stamped `last_strategic_bombing` 1939.9.22-23 (50, 51, 54, 800, 810 E. Berlin), frozen through 1940.7; no other stamp, no `building_damage_*` anywhere; no Allied wing on ANY mission over 6/7/8 in the 10 saves 1939.10-1940.7 (MEASURED). Attacker not identifiable from monthly saves (DERIVED); ASSUMED an opening-day Allied raid before the ladder arms, rival = a Polish raid (E. Berlin in reach, POL carries recon over 7/8 at 1939.10). The gap is day 1-2 of the war, not the phoney war.
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build proven through `cddb2f605d`): NOT MET (strict). War 1939.10.11, France falls 1940.6.30. States 54 Franken + 55 Hessen (region 7) carry `last_strategic_bombing` 1939.10.12 - the day after the declaration - frozen through 1940.7; no other GER state stamped, no `building_damage_*` anywhere (MEASURED, 11 saves). No Allied wing on a strategic-bombing mission over 6/7/8 in 1939.11-1940.6 (ENG/FRA strike bombers over 206 at 1940.5 and region 5 at 1940.6). Ladder-armed leg NOT CHECKABLE from a save. ASSUMED: the day-1 raid precedes the first ai_strategy evaluation; one console read at war start settles it.
- Owner order 2026-09-20 ("pendant la drôle de guerre, l'aviation alliée ne devrait pas bombarder
  l'Allemagne"). Intended behaviour: while the western Allies face Germany with no bomber arm, no
  Allied air force ranks German air space above its own — the RAF, the USAAF *and* the Armée de
  l'Air.
- Symptom, MEASURED (repo + git): the Reich bombing ladder
  (`common/ai_strategy/WA_AI_MILITARY_FACTION_ALLIES_AIR.txt`) gated all five blocks on
  `WA_AI_CONFIG_MILITARY_is_western_allies_major` = ENG/USA/CAN. The legacy block it replaced,
  `ENG_FRA_allies_avoid_bombing_GER` (`git show f70e86f192^:common/ai_strategy/ENG.txt:855-905`),
  was `allowed = ENG/FRA/CAN/RAJ/AST` with `date < 1941.10.1` and -500,000 on 6/7/8/22/294/38.
  Phase 7c therefore dropped FRA, RAJ and AST: France's net on both rings has been exactly **0**.
  No fallback covered it — `_home_only_reich` (-300,000) needs <= 399 deployed aircraft and
  MEASURED on campaign `b28209dd` FRA fields 757 (1939.10) -> 1 165 (1940.6).
- Second MEASURED fact from the same ten saves: FRA, ENG and USA field **zero** strategic bombers
  for the whole window (no `strat_bomber`/`heavy_strat_bomber` wing, no such equipment in stock).
  The Allied bombers of the Phoney War are tactical/strike (ENG tac 69->179, strike 0->200; FRA
  strike 100->300, tac 0->200), which the medium airframe permits on the strategic-bombing mission
  (`common/units/equipment/plane_airframes.txt`, `forbid_mission_type` list excludes it). The
  ladder's thresholds count strategic bombers only, so they stay at their floor all window — which
  is correct, and is exactly why the missing actor mattered.
- Change: new DECISION trigger `WA_AI_MILITARY_AIR_should_avoid_reich` =
  `WA_AI_CONFIG_MILITARY_is_western_allied_power` (ENG/USA/CAN/FRA/RAJ/SAF/AST/NZL), named by the
  `allowed` of the three SUPPRESSION rungs (`_reich_blackout`, `_reich_raid_too_costly`,
  `_reich_deep_out_of_reach`). The two raid PULLS keep the narrow major set on purpose: a released
  rung already nets 0, so a non-major falls back to the engine's own terms rather than being pushed
  onto the Reich. No value changed, no date added, no new tag list.
- Not fixed, stated (architecture review item 5): `WA_AI_MILITARY_AIR_theatre_contested_germany`
  still aborts all three rungs for the WHOLE coalition as soon as any co-belligerent controls one
  listed German state — a Saar offensive would lift the blackout for ENG and USA too. MEASURED on
  `b28209dd` it never fired (GER holds 24/24 states, 198/198 provinces in all ten Phoney-War
  saves), so it is a latent hazard, not this campaign's cause. Needs its own subject if seen.
- Regression risk, DERIVED: RAJ/SAF/AST/NZL now also collect -20k/-40k/-20k on 6/7/8/296/294/38.
  Where `_home_only_reich` is armed they stack to -360,000; nothing positive writes on those
  regions below the raid-force bar, so the stack is inert either way. ASSUMED: that -60,000 is
  enough to keep a tactical-bomber force off German regions when the only competing regions score
  0 — `strategic_air_importance` ranks, it never forbids a mission.
- Gates run: `check_ai_layers.py` 0 ERROR after `--update-baseline` (LAYER4-READS-CONFIG 146->143,
  a debt DROP). `check_constants.py` exit 0, its 2 ERRORs pre-existing and unrelated
  (`[production_armor_maintenance_floor]`). Brace balance and BOM verified on both edited scripts.
- No harness owed: `ai_strategy` gate blocks and one scripted trigger, no `WA_AI_*` effect, no
  on_action.
- Verification (owner, console): `tag FRA` then `imgui show ai-strategy` in a save between the
  German declaration and the fall of France — `WA_AI_MILITARY_ALLIES_AIR_reich_blackout` and
  `_reich_raid_too_costly` must appear in Active strategies. Today they do not.
- Verification (campaign): in the Phoney-War saves, no German state of regions 6/7/8 carries a
  `last_strategic_bombing` stamp or growing building damage.
- Closed when: one campaign shows both, i.e. the ladder armed for FRA and no Allied bombing damage
  on German soil before the fall of France.

### modern-switch-amorce — SHIPPED-UNTESTED (2026-09-22)
- **Absorbed 2026-09-23 (owner order):** `modern-chassis-tier` retired into this subject. Its surviving pieces - the latch `WA_AI_TEMPLATES_modern_chassis_earned`, the research gate (C) and the component seed (E) - are owned here; its +500 twin, mirror generator and tier offset were deleted by `320c697a19`. Its last open line: medium SPAA fill fell 0.99 -> 0.02 over 1944.4-1945.1 on GER (campaign `73c03fd3`, collapse confounds it).
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build proven through `cddb2f605d`): NOT MET - the hollow park survives the tier ladder. Latch `WA_AI_TEMPLATES_modern_chassis_earned`: GER 1943.5, USA 1944.5, ITA 1944.8, SOV 1944.10, ENG 1945.2; JAP never. Modern chassis held at the latch 0-18 vs seed 100 on parks 1342-6908 (MEASURED) - clause (a) cannot pass as written since `6f04283f85` dropped the stock term (owner to rule whether it still applies). Divisions under 80 % tank-chassis fill after the latch: GER 15-30 of 29-38 in EVERY save 1943.7-1945.1 (worst 0.02), free modern stock 0 from 1943.5 to 1944.9, tier flag stuck at 1 for 16 months (1943.5-1944.9) then 2/3/4 over 1944.10-12; ITA every division 1944.9-1945.1 (worst 0.22), tier stuck at 1; SOV 1-14 per save (worst 0.61); USA/ENG 0 (fill DERIVED from `common/units` requirements; scratchpad `armfill.py`). Clause (v) did not fire: GER medium demand 6107 -> 2650 by 1945.1.
- Owner order 2026-09-20 ("le passage des chars moyens aux modernes ne se passe pas bien. l'IA
  améliore trop vite, sans assez de stocks, ce qui mène à des blindés sans force sur le terrain"),
  then "seed à 100 et les paliers 6/15/30, implémente". Intended behaviour: the medium role may
  only step up to the modern chassis once a stock of modern chassis exists, and the mod must build
  that stock itself before the step.
- Root cause, MEASURED: `WA_AI_TEMPLATES_update_modern_chassis_latch`
  (`WA_AI_TEMPLATES_effects.txt`) had three terms - medium templates, modern tech, mechanized -
  and no stock term. The flip makes `WA_AI_TEMPLATES_modern_chassis_owns_medium_role` true, the
  medium role retargets to `WA_modern_armor_role`, and every medium division swaps 4
  `medium_armor_battalion_line` for 4 `modern_armor_battalion_line` at 25 chassis each
  (`common/units/armor_tanks.txt`) = 100 chassis per division, against a stockpile of 0. Both
  production levers arm only AFTER the flip: `equipment_variant_production_factor id =
  modern_tank_chassis value = 90` reads the same latch, and the maintenance floor
  `WA_AI_PRODUCTION_should_maintain_modern_tank` reads
  `num_target_equipment_in_armies_k@modern_tank_chassis > 0.1`, a demand that cannot exist until a
  template mounts the battalion. Zero stock at t0 is structural, not a tuning miss.
- Not a rival fix, and why this is not the draft the owner already refused: `WORK.md` retains the
  objection - "Not a bootstrap problem (owner objection, retained): the production lever is
  `equipment_variant_production_factor` ... It is a multiplier on a NEED, and the need exists only
  once a template mounts the battalion - so the template leads and production follows ... An
  earlier draft that opened the production line first was DROPPED, along with its stock
  threshold." **Mine covers it because the objection is about the WEIGHT lever and this change
  never uses it to lead.** The priming line is
  `equipment_production_min_factories_archetype`, which the engine documents as need-blind
  ("Forces the AI to allocate this many factories ... doesn't take into account how many factories
  are actually available", install `common/ai_strategy/_documentation.md`) - the one lever that
  can produce while the need is 0. The mod already relies on exactly that distinction for
  mechanized, shipped after that objection was written: "Only the three `mech_min_factories_*`
  FLOORS read the ungated `WA_AI_TEMPLATES_mechanization_line_open` ... so a few factories build a
  buffer during the window and the flip does not land on a stock of 0. Weight late, floor early"
  (`WA_AI_PRODUCTION_tanks.txt`). The weight still follows the template, unchanged.
- Peer evidence, MEASURED (Expert AI 5.0, evidence not authority): EAI gates the same step on
  `num_equipment@modern_tank_chassis > 1000` latched one-way
  (`EAI_PRODUCTION_design_triggers.txt`, `EAI_PRODUCTION_strategy_effects.txt`), and arms a modern
  line BEFORE the step (`EAI_PROD_EQUIP_FACTOR_modern_tank_chassis_*`, factor 50 while
  `modern_tank_chassis < 1000`). Its second brake - `can_upgrade_in_field` requiring
  `EAI_fielded_eq_ratio_modern > 0.9` on the previous step - is NOT portable: the engine evaluates
  `can_upgrade_in_field` only on the `replace_with` path (install
  `common/ai_templates/_documentation.md`) and WA's medium/modern families carry zero
  `replace_with` (MEASURED, 0 occurrences). The 1000 bar is not portable either - see the table.
- Change:
  - `WA_AI_TEMPLATES_modern_line_open` (new, `WA_AI_TEMPLATES_triggers.txt`): the latch's three old
    terms, carrying the owner ruling on the mechanized term. No industrial bar, deliberately - a
    mil floor inside the latch would bar a small country from modern armour for the whole campaign
    (principle 1), and the bands below own the industrial question.
  - The latch now reads `modern_line_open` plus `OR = { num_equipment@modern_tank_chassis >
    seed, num_equipment_in_armies@modern_tank_chassis > seed }`. Still one-way, same reason as
    before (a flickering gate re-runs the engine's template decommission pass).
  - `wa_ai_production.armor` (new group, `common/script_constants/wa_ai_production.txt`):
    `modern_switch_seed_stock = 100`, `modern_prime_band_medium_min = 249`,
    `modern_prime_band_large_min = 399`, `modern_prime_floor_small|medium|large = 6|15|30`.
  - `WA_AI_PRODUCTION_should_prime_modern_chassis_small|medium|large`
    (`WA_AI_PRODUCTION_tanks.txt`) + `WA_AI_PRODUCTION_DEFAULT_modern_priming_floor_*`
    (`WA_AI_PRODUCTION_DEFAULT_tanks.txt`): `equipment_production_min_factories_archetype id =
    modern_tank_chassis value = 6 | 15 | 30`. The three bands read ONE constant with `>` and
    `NOT >`, so they are disjoint by construction - floors on one id SUM, and two bands at once
    would stack. `NOT = { ...modern_chassis_owns_medium_role }` retires the priming line at the
    switch.
  - `WA_TEST_armor_budget.txt` B2: an `amorce:` row printing window / stock / in-armies / seed /
    armed priming floor next to the existing `tier:` row.
  - `tools/constants_registry.json`: three strict groups for the 6/15/30 payload literals, and
    `production_armor_maintenance_floor.governs` amended - it asserted the flat 5 was the only
    floor on every chassis archetype, which modern_tank_chassis no longer satisfies.
- The two floors cannot stack, MEASURED: `modern_armor_battalion_line` is mounted only by
  `WA_AI_TEMPLATES_armored_medium_modern.txt`, whose role entry is gated on
  `modern_chassis_owns_medium_role`, so `num_target_equipment_in_armies_k@modern_tank_chassis` is 0
  before the switch and `WA_AI_PRODUCTION_should_maintain_modern_tank` cannot pass; the priming
  bands close on the same trigger the maintenance floor needs to open. The risk at the seam is a
  GAP, not a stack.
- Bounded claim - WITHDRAWN, and no month figure replaces it. An earlier draft of this entry
  asserted 11-13 months to prime at 30 factories and ~55 at 6, from `0.38 chassis per
  factory-month`. That number is wrong and its method was wrong: it multiplied
  `POWERED_FACTORY_SPEED_MIL` by an assumed efficiency of 0.8 and ignored the line ramp
  entirely. MEASURED (`common/defines/05_defines.lua`), WA rewrites that ramp - an UNPOWERED
  military factory produces NOTHING (`BASE_FACTORY_SPEED_MIL` 0.0 against vanilla 3.5), a powered
  one 2.5 (vanilla 4.5), a new line starts at 1 % (`BASE_FACTORY_START_EFFICIENCY_FACTOR`,
  vanilla 10), the base efficiency CAP is 10 % (`BASE_FACTORY_MAX_EFFICIENCY_FACTOR`, vanilla 50)
  and the ramp itself is halved (`BASE_FACTORY_EFFICIENCY_GAIN` 0.5, vanilla 1). An efficiency of
  0.8 is not a number this mod hands out by default at all; the reachable cap is
  `10 % x whatever production_factory_max_efficiency_factor the country holds`, and how that
  modifier composes with the base is documented in no file - ASSUMED. `build_cost_ic = 200` is
  also the ARCHETYPE floor; a real design with modules costs more. Conclusion: the priming rate
  is not derivable from script and the 6/15/30 are an owner ruling, not a computed answer.
- What still holds without the arithmetic: (i) the seed of 100 is ONE division's worth of cover
  (4 battalions x 25, MEASURED) against a park that demands 100 per division, so **the hollow
  window is REDUCED, NOT eliminated**; (ii) the large band primes five times faster than the
  small one; (iii) whether the small band ever reaches the seed inside a campaign is OPEN and is
  the first thing the harness run must answer. Both levers are one-line constants
  (`modern_prime_floor_small`, `modern_switch_seed_stock`).
- Open question, ASSUMED, worth one in-game read: which retention factor the engine applies when
  a line switches from `medium_tank_chassis` to `modern_tank_chassis` - VARIANT 95 / PARENT 95 /
  FAMILY 90 / ARCHETYPE 75 in `05_defines.lua`, all far above vanilla's 20. If a medium line
  converts to modern at high retained efficiency, the priming line matters less than this entry
  assumes and the seed could carry the whole job.
- Owner review 2026-09-20, three findings taken: (1) the seed cannot be an absolute number - set it
  low and a big park still goes hollow, set it high and a small country never reaches it at its
  minimum factories, the two failure modes trade against each other; (2) medium chassis are the
  majority of the park, so the AI keeps its factories on medium instead of migrating; (3) the gate
  should be able to turn OFF as well as on, on stock or deficit.
- Finding (2) CONFIRMED as a script fact and fixed: `WA_AI_PRODUCTION_build_medium_armor` was gated
  on `WA_AI_TEMPLATES_use_medium_armor_templates`, which carries NO modern term
  (`WA_AI_TEMPLATES_triggers.txt`), so after the switch `medium_tank_chassis` kept
  `equipment_variant_production_factor value = 150` while `modern_tank_chassis` had 90 - the chassis
  the role was migrating AWAY from outbid the one it was migrating TO. And the medium need is not
  zero post-switch: `medium_armor_battalion_line` is still mounted by
  `WA_AI_TEMPLATES_armored_light_support.txt` (2 targets) and by the 1936 OOB divisions
  (`history/units/`, BEL / FRA / SOV). Change: the class weight follows the chassis the role FIELDS -
  medium drops to the legacy 45 at the switch (`WA_AI_PRODUCTION_DEFAULT_medium_main_legacy`) and
  modern takes the 150. ONLY the main gun chassis moves; the same target still wants 6
  `medium_support_armor_battalion_line` = 150 `medium_tank_support_chassis` per division, so every
  VARIANT factor is left alone and the [armor-prod-category] parity rule holds for them.
- Finding (1) taken - the bar is now a **coverage ratio, not an absolute seed**
  (`WA_AI_TEMPLATES_has_modern_switch_cover`). The denominator is
  `num_target_equipment_in_armies@medium_tank_chassis`: the switch swaps the same 4 battalion slots,
  so what the medium chassis is required to fill today IS what the modern chassis inherits tomorrow.
  `modern_switch_cover_ratio = 0.25` (a quarter of the park held, spares + in armies) and
  `modern_switch_min_park = 100` (a park below one division's worth of demand cannot be hollowed, so
  the switch is free). The owner's 100 survives as the min-park floor. Consequence: the bar scales
  with the deficit it prevents - a small country needs few chassis and a large one many, and neither
  failure mode is traded for the other.
- Finding (3) taken, but NOT on the template gate. A gate that toggles which `ai_template` target is
  enabled decommissions whatever template holds the role - MEASURED, and the damage is durable (the
  decommissioned template is frozen, never recruited again, then deleted; ENG carried a wrong
  battalion for six years, `wa-lessons-learned` 2026-08-09 / the flag-gated-target entry). A factory
  floor that toggles costs nothing. So the hysteresis is on PRODUCTION: a CATCH-UP floor
  (`WA_AI_PRODUCTION_should_catch_up_modern_chassis_*`, 12 / 30 / 60 by the same industrial bands)
  armed while the modern park is under `modern_catchup_fill_enable = 0.60` filled and released at
  `modern_catchup_fill_abort = 0.85` - a Schmitt pair, never equal, the shape
  `WA_AI_PRODUCTION_maintenance_triggers.txt` already uses. Fill = `num_equipment_in_armies@` over
  `num_target_equipment_in_armies@`, i.e. the owner's "chars voulus vs chars deployes". It SUMS with
  the flat maintenance floor of 5 on the same id, intended: replacing losses and re-equipping a
  retargeted park are different problems. The priming line closes at the switch, the catch-up opens
  there, so those two never overlap.
- The 12 / 30 / 60 and 0.60 / 0.85 are a ruling, not a computed rate (see the withdrawn-claim bullet
  above). The harness `amorce:` row prints cover, both floors and the fill so a campaign can retune
  them from measurement.
- **Correction to an earlier claim in this entry: `can_upgrade_in_field` is NOT inert without
  `replace_with`.** MEASURED, install `common/ai_templates/templates_GER.txt`: three vanilla targets
  carry it with a meaningful condition and NO outgoing edge, and one of them is this exact problem -
  `panzergrenadier_early_GER`, comment "this is a stop-gap towards medium tanks, if deployed dont
  upgrade to medium tanks until we burn out our light tanks", gate
  `has_equipment = { light_tank_chassis < 600 }`. The engine doc's "if true" sentence only describes
  the `replace_with` case, so what it does on a target with no outgoing edge is DERIVED from vanilla
  usage, not documented. Owner ruled 2026-09-20 to take the bet - it is fail-safe: inert if the
  reading is wrong, and the probe below is what falsifies it.
- Change: the emitter's hardcoded `can_upgrade_in_field = { always = yes }`
  (`tools/gen/armor_templates/emit.py`) becomes a profile -> family -> composition override, the
  shape `reinforce_prio` already uses; `can_upgrade_in_field` added to `FAMILY_FIELDS` and
  `PROFILE_FIELDS` in `model.py`; the MODERN family declares
  `WA_AI_TEMPLATES_can_convert_park_to_modern = yes`. Regenerated with `--apply`: only
  `WA_AI_TEMPLATES_armored_medium_modern.txt` moved, 330 targets, every other family byte-identical,
  `--check` back to 0 and `tools/tests/test_armor_templates.py` 73 passed. The trigger is free spares
  only - `num_equipment@modern_tank_chassis > wa_ai_production.armor.modern_convert_spares_min` (100,
  one division's worth). Deliberately a separate constant from `modern_switch_min_park`, which also
  reads 100 but is a DEMAND, not stock. Intended behaviour: NEW divisions come out modern from the
  switch, already-fielded ones are re-cut only while spares exist. Conversions drain the spares, the
  gate closes, the lines refill it - the oscillation IS the throttle, and it is safe to oscillate
  because this changes no template's `enable` and so triggers no decommission pass.
- Interaction fixed in the same pass, and a regression on its own if it had been missed: the medium
  main-gun weight must follow the PARK, not the latch. If the park stays medium while it converts,
  dropping `medium_tank_chassis` to 45 at the latch starves the divisions that have not moved yet.
  New `WA_AI_PRODUCTION_is_medium_park_converted` = the latch AND
  `num_target_equipment_in_armies@modern_tank_chassis > num_target_equipment_in_armies@medium_tank_chassis`
  - a comparison of the two demands, so it needs no threshold and cannot be defeated by the permanent
  medium residue (light-support family + 1936 OOB divisions ask for medium forever; an absolute bar
  would never clear). Both chassis therefore sit at 150 through the conversion window, on purpose:
  un-converted divisions need medium and converted ones need modern, both at once.
- A SECOND engine valve stacks on this gate and is not controlled by it, MEASURED:
  `NDefines.NAI.UPGRADES_DEFICIT_LIMIT_DAYS` - *"Ai will avoid upgrading units in the field to new
  templates if it takes longer than this to fullfill their equipment need"* - is **90** in WA since
  the owner ruling below (`common/defines/05_defines.lua`) against vanilla's **60**. So even with
  the script gate open the
  engine refuses a conversion it estimates it cannot equip inside 120 days, and the training queue
  the priming and catch-up floors feed competes for the same stockpile. Consequence for reading the
  harness: `gate=1` with no conversion is NOT proof the gate is ignored - this valve is an equally
  good explanation, and neither is separable from script.
- Owner ruling 2026-09-20, two engine defines, applied and recorded here because both cut ACROSS
  this subject and are mod-wide: `UPGRADES_DEFICIT_LIMIT_DAYS` 120 -> **90** and
  `DAYS_BETWEEN_CHECK_BEST_TEMPLATE` 7 -> **14**. The first is the third step of a tightening the
  repo has been walking down (365 -> 120 -> 90, `e75346fea4` then `81262f509b`); the second halves
  how often the AI re-picks a role's best template, mod-wide, and lines it up with
  `UPGRADE_DIVISION_RELUCTANCE`, already 14. KNOWN TENSION, stated so no later session reverts it
  as a bug: `wa-lessons-learned` (2026-08-29, the replace_with role-group entry) names **90** as
  the value at which "an AI whose tank production is consumed by training never converts its
  fielded ones", and this subject's priming and catch-up floors feed exactly such a queue. Owner
  accepts it. Consequence for the test: the two brakes now stack, so a flat `convert:` row is the
  EXPECTED reading if either is too tight, and the valve is the first thing to loosen - before
  concluding anything about `can_upgrade_in_field`.
- The hazard this does NOT remove, and the reason the probe reads it FIRST: whether divisions are
  re-cut or not, the engine creates the modern division template at the switch and gives it the role,
  so the old medium division template is decommissioned - frozen, never recruited again, then deleted
  (`wa-lessons-learned`, the flag-gated-target entry; ENG carried a wrong battalion for six years). A
  park deliberately HELD on a decommissioned template could be worse than the hollow window this
  avoids. `WA_TEST_armor_budget` gained a `convert:` row - gate, division counts by
  `division_has_majority_template` for medium vs modern, and both target demands. **gate=1 held for
  months with the medium division count not falling is that failure**, and it is read before any fill
  number.
- Owner also approved a THIRD piece not shipped here - `replace_with` edges from each medium target
  to its modern twin plus `can_upgrade_in_field`, so the engine converts division by division and
  gates each conversion on having the equipment (its own words: "assuming they have enough manpower
  and equipment for it", install `common/ai_templates/_documentation.md`). Two blockers found before
  writing any of it, both needing an owner decision, so it is NOT started: (a) WA enables exactly ONE
  target per role - every `enable` tests an exact `WA_MEDIUM_ARMOR_TEMPLATE` value and the selector
  writes one value - while a `replace_with` chain needs the SOURCE and the TARGET enabled at once
  (EAI's chain does exactly that); lifting that invariant is a change to the whole template-selection
  design and is the decommission hazard's home ground. (b) the twin mapping is not 1:1 - MEASURED
  from the generator, medium emits 1368 targets and modern 402 (mechanized 20000..21343 vs
  24000..24383), because the modern family enumerates the medium tier only while the medium family
  keeps its light fallbacks, so a medium target can have NO modern twin and the generator would need
  a documented nearest-twin rule. And (c), found later the same day and the hardest: a `replace_with` does not resolve across ROLE GROUPS - the repo already paid for it once, "a cross-group pointer at the medium templates stalls the switch - the [armor-class-handoff] stall" (`tools/armor_templates_registry.json`, the light-support conversion rungs). `WA_medium_armor_role` and `WA_modern_armor_role` are two groups, so the modern twins would have to be emitted INSIDE the medium group. Separate subject when the owner rules on all three. NOTE: the `can_upgrade_in_field` half of that piece is no longer part of it - it shipped on its own above, because vanilla proves it does not need `replace_with`.
- ASSUMED, recorded not gated: `common/ai_equipment/` carries modern-chassis designs for 11 tags
  (CZE ENG FRA GER HUN ITA JAP POL SOV SWE USA) and WA has no `generic_tank.txt`; a country that
  ADOPTED a foreign tree holds the tech with no scripted design, and what the engine designs for it
  is not observable from script. Pre-existing condition of the whole armour system, widened by
  nothing here.
- Regression risk: MEDIUM-LOW. The only behavioural change to existing systems is that the latch
  fires LATER; its readers (`WA_AI_TEMPLATES_armored_medium*.txt` enable blocks and the generated
  `WA_AI_TEMPLATES_ARMOR_generated.txt`, `WA_AI_PRODUCTION_tanks.txt`, the two
  `use_modern_assault/inf_support_armor` triggers, `WA_AI_templates_scripted_loc.txt`, two
  harnesses) all consume the same verdict and simply flip later. Checkers: `check_constants` 0/0/13
  (baseline), `check_ai_layers` exit 0 with all six ratchet counts unchanged
  (LAYER4-NON-DECISION 339, NUMBER-LEAK 336), `gen_ai_armor_templates --check` 0/0,
  `check_templates` 4 baseline HQ errors / 0 WARN.
- **FIRST IN-GAME READING, and it found a deadlock this subject created.** Owner ran the build to
  1943 as GER (saves `test_bascule` 1943.3.1 and `bascule2` 1943.5.31, one campaign, plain text,
  written after the last code edit of the session). MEASURED from the saves:
  `WA_AI_TEMPLATES_modern_chassis_earned` is ABSENT at both dates, `WA_MEDIUM_ARMOR_TEMPLATE` reads
  20950 then 21334 - the MEDIUM band (20000-21367), never the modern one (24000-24401) - and it is
  re-stamped on the 1st of every month, so the monthly template pass runs and keeps choosing medium.
  Every other gate is open: `ger_modern_tank_chassis_1` owned since 1943.3.15 (and
  `WA_AI_TECHTREE_has_modern_armor` does list it, so the "hardcoded vanilla tech name" hypothesis is
  REFUTED), `mechanization_earned` since 1938.2, 456 then 475 military factories against bars of
  100/149. `wa_ai_armor_budget_modern = 0`, consistent.
- The owner's own in-game read named the cause: **30 factories REQUESTED on the modern chassis, ZERO
  assigned**, because the AI keeps its factories on medium. So the priming floor arms correctly
  (30 = the large band) and loses the allocation. **A need-blind
  `equipment_production_min_factories_archetype` does NOT preempt a saturated pool** - the engine
  doc's "Forces the AI to allocate this many factories" is weaker in practice than it reads, and
  that is now MEASURED, not assumed.
- The deadlock, stated plainly because it was self-inflicted: medium carried
  `equipment_variant_production_factor = 150` throughout the priming window, because that weight was
  gated on the park having CONVERTED, which needs the latch, which needs the cover, which needs the
  very factories medium was holding. Modern had no factor at all before the latch (its gate IS the
  latch), so the floor was its only lever - and the floor lost.
- Fix, owner ruling 2026-09-20 ("la production de moyen devrait etre reduite pour passer sur du
  moderne"): the medium main-gun weight now has THREE disjoint states keyed on the WINDOW, not on
  the conversion, and the class weight follows the chassis the country is GROWING:
  `NOT modern_line_open` -> **150**; `modern_line_open` and not yet switched -> **-50**
  (`WA_AI_PRODUCTION_should_damp_medium_main_for_priming`, constant
  `wa_ai_production.armor.modern_prime_medium_factor`, registry group
  `production_armor_priming_medium_damp`); switched -> **45** legacy. Negative and not merely
  smaller: at that point the park is equipped and owes only replacements, which ride the
  demand-driven maintenance floor that no factor can touch.
  `WA_AI_PRODUCTION_is_medium_park_converted` is DELETED - it had become the deadlock's own gate and
  has no reader left. The three states are held disjoint by explicit NOT terms: the window is a LIVE
  trigger while the latch is one-way, so a switched country that later loses mechanized would
  otherwise re-arm the full-weight block on top of the legacy one, and factors on one id stack.
- The harness `amorce:` row gained `medium-damp=`; a priming floor above 0 with `medium-damp=0` and
  nothing assigned to modern is exactly the 1943.5 reading, now visible in one line.
- **Rerun on `bascule3` (GER 1943.5.14): same symptom, and the production read settles the
  mechanism.** MEASURED: 468 factories owned, **716 controlled, 662 already committed** across 39
  `military_lines`. The modern line EXISTS (`tank_ger_modern_chassis_1`, archetype
  `modern_tank_chassis`) with **requested 30 / assigned 0** - and it is one of TEN lines requesting
  and unserved (medium SPAA 52, medium TD 20, medium SPG 18, 40 of the base medium chassis...).
  Medium family: 183 assigned of 364 requested; modern: 0 of 30. So the modern line is not
  discriminated against, it is last in a SATURATED pool.
- Two real bugs the rerun exposed, both fixed:
  (1) **the damp was being cancelled.** `WA_AI_PRODUCTION_focus_on_medium_armor` adds +75 to
  `medium_tank_chassis` from a SECOND block, and factors on one id stack: medium sat at 150+75=225
  before this session and at -50+75=+25 after the first damp. The focus's MAIN GUN line is now its
  own block (`WA_AI_PRODUCTION_focus_on_medium_armor_main_gun`); the five VARIANT lines keep +75.
  (2) **the focus boost travelled wrong.** It came back after the switch and lifted the legacy 45 to
  120 against modern's 150. It now travels with the FULL class weight
  (`WA_AI_PRODUCTION_should_focus_medium_main_gun` requires `WA_AI_PRODUCTION_build_medium_armor`),
  so it is off through priming AND after the switch. Medium main gun during priming is now -50 flat.
- **The cover bar is REMOVED, owner ruling 2026-09-20.** The measurement kills its premise: a major
  at war has no free factories, a need-blind `min_factories` floor does not preempt, and a positive
  FACTOR on modern would be inert because the need is zero until a template mounts the battalion -
  the line's "requested 30" IS the floor, not a need. So no pre-switch modern stock can be bought
  and a 25 % cover bar can never clear. `WA_AI_TEMPLATES_has_modern_switch_cover` and
  `wa_ai_production.armor.modern_switch_cover_ratio` are deleted; the latch is now
  `NOT flag` + `WA_AI_TEMPLATES_modern_line_open`. `modern_switch_min_park` stays - it is still the
  fill guard of the catch-up trigger.
- **Where the protection lives now, stated so it is testable:** entirely on the way OUT. The modern
  family's `can_upgrade_in_field` re-cuts fielded divisions only while free modern spares exceed
  `modern_convert_spares_min`, and the post-switch catch-up floors (12/30/60) chase the deficit.
  That rests on the UNRESOLVED L1/L2 reading of `can_upgrade_in_field` on a target with no
  `replace_with` - which is now the single point of failure of this whole subject, not a nice-to-have.
  If it reads L1, the park retargets wholesale at the switch with no brake at all, which is WORSE
  than what the subject started from. **This is the first thing the next run must read.**
- Consequence to prune next session, not done here: with no bar, the priming window collapses to at
  most one monthly pulse, so the priming floors (6/15/30) and the medium damp are near-vestigial.
  They are kept for now because they are what gives the modern line any factories at all in the
  month before the switch, and because deleting three subsystems in the same pass that changed the
  design would leave nothing to measure.
- **`bascule4` (GER 1943.11.2) - the production fix WORKED, and it moved the bottleneck.** MEASURED:
  the latch fired 1943.4.1 (first monthly pulse after the 1943.3.15 tech, i.e. the removed cover bar
  is confirmed gone), `WA_MEDIUM_ARMOR_TEMPLATE` = 24374 = modern band. Medium base lines are down
  to **5 requested / 5 assigned** (was 120/80 on bascule3); the modern chassis runs on **4 lines,
  253 requested / 113 assigned** (was 30/0). The damp plus the focus split did exactly what they
  were for.
- **The template gate is NOT the brake, and that answers the open L1/L2 question for this save.**
  GER holds **648 free `tank_ger_modern_chassis_1`** against
  `modern_convert_spares_min = 100`, so `can_upgrade_in_field` is OPEN. Whatever is pacing the
  conversion, it is not this gate. (It still does not settle L1 vs L2 in general - an open gate
  looks the same under both readings. The settling experiment stays the one below.)
- **The park is NOT hollow - the symptom the subject started from is gone.** 26 armoured divisions,
  14 carrying modern battalions and 12 still medium, mean strength **512** and **501** respectively
  against ~15 battalions: both near full. The failure mode has changed from "hollow" to "slow".
- **The real blocker is a chassis nobody produces, and it predates this subject.**
  `medium_support_armor_battalion_line` (need: 25 `medium_tank_support_chassis`) is mounted by
  **400 targets of the medium family and 132 of the modern family**, 3-6 battalions per division.
  MEASURED: `common/ai_strategy/` contains **no `equipment_variant_production_factor` for
  `medium_tank_support_chassis` at all** - only the flat demand-driven maintenance floor of 5
  (`WA_AI_PRODUCTION_DEFAULT_maintenance.txt`), which cannot arm because
  `num_target_equipment_in_armies_k@medium_tank_support_chassis` is 0 while no division carries the
  battalion. Chicken-and-egg. The light family has its pair (`light_tank_support_chassis` +45 / -100);
  the medium one was never written. Consequence on this save: GER's converted divisions have their
  4 `modern_armor` slots FULL and are short exactly the 3 `medium_support_armor` the target wants,
  and its MEDIUM divisions never carried the battalion either - so this is not a modern-switch
  regression, it is a gap the switch made visible.
- **CORRECTION to the bullet above, same day.** The `medium_tank_support_chassis` reading is WRONG as a diagnosis of THIS campaign: MEASURED from the owner's own template codes, GER carried 21334 before the switch and 24374 after, and NEITHER mounts `medium_support_armor_battalion_line` - both take `medium_self_propelled_gun_battalion_line`. The AI never selected a support-mounting target, so the missing chassis explains nothing here. A concurrent session has since set the modern family's `medium_support_unit` to null in `tools/armor_templates_registry.json` (owner ruling 2026-09-20: a modern division carries no medium-support quota), which removes the question entirely - the modern code space drops from 402 to 198 targets and the industrial axis with it. The PROPOSED medium-support production pair is therefore NOT needed for the modern family; whether the MEDIUM family still wants one is a separate question nobody has measured.
- Secondary, MEASURED: 140 of the 253 modern factories are not producing - two of the four lines are
  entirely queued or bomb-damaged. The economy, not the script, owns that half.
- PROPOSED, not admitted: a `WA_AI_PRODUCTION_build_medium_armor_support` pair mirroring the light
  one, at the medium class weight. It changes MEDIUM-family behaviour for every country, not just
  the modern switch, so it needs an owner ruling before it enters.
- STILL OPEN after this fix, and the next thing to measure: whether -50 is enough to move the
  allocation at all. If modern still reads 0 assigned inside the window, the remaining lever is
  `equipment_production_surplus_management` on `modern_tank_chassis` (Expert AI uses value 5 for
  exactly this; WA already uses the type once, for convoys in
  `WA_AI_PRODUCTION_DEFAULT_navy.txt`) - deliberately NOT added in the same pass, so the next run
  isolates the damp.
- Park-brake experiment, 2026-09-21, two machines, NO code shipped - record and the list of owed
  runs in `documentation/MODERN_SWITCH_BRAKE_EXPERIMENT_2026-09-21.md` (section 7b, "What remains to
  do"). State, MEASURED from saves: a medium-hull twin carrying `can_upgrade_in_field = no` and a
  `replace_with` to its modern target does NOT hold the park at `replace_at_match = 0.3` (`test7`,
  full descent); at 0.9 the park goes down to 5+2 and comes BACK to 7+0, no modern template is ever
  designed and modern lines get 0 factories for four months (`test8`). 2026-09-22, first machine,
  bed `trade_issue.hoi4`: `test8'` (brake closed) and `test9` (brake open), one line apart, give
  the SAME trajectory at +50 / +75 / +120 d (down to 5+2, back to 7+0, no modern template, 0 modern
  chassis) - `can_upgrade_in_field` on a source twin is INERT, the twin proposal (report section 7)
  is dropped. Clause (vi) below therefore has no twin-based answer. NOT an option either: "hold
  on medium + need-blind floor + cover bar" is the design `6f04283f85` already removed (floor 30
  requested / 0 assigned on `bascule3`). Since that commit the latch has no stock term, so the
  priming floor and the -50 damp have a 0-day window and have never run. `test10` (2026-09-22,
  `UPGRADES_DEFICIT_LIMIT_DAYS` 90 -> 30, no twin): inert, full-speed descent as the unedited
  campaign. MEASURED across every run on both beds: modern lines get 0 factories for ~75 days
  after the switch whatever is requested (199-258), then 169-200 by +120 d, while medium-family
  lines keep 145-163 factories with ~4 900 free medium gun tanks - the bottleneck is the factory
  pool, not the template (report section 7d). `test11` (2026-09-22, graduated factors medium -100
  / modern +500 net, no template change): nothing a save shows moves at +50 d (requested and
  assigned identical to HEAD), 12 modern factories at +84 d - the factor is not the lever (7e).
  Owner ruling 2026-09-22: intermediate-template problem, not production. `test12` (all 258
  modern targets capped at 6+1, factors kept): owner live - factors armed (-1.000 / +5.000 in
  `imgui show ai-strategy`), 246 factories WANTED on modern but held on other lines, and the
  need collapses as the 1-battalion deficit closes - a tier must open at HALF its deficit filled
  (report 7f). `test13` (tier ladder 1..N modern battalions on every modern target, weekly
  one-way step): first attempt ran the flag 0 -> 4 in four weeks against the unchanged 6+1
  requirement and cut no rung (imgui: arrow on the tier target, best template E at 0.657);
  with the step also requiring ADOPTION (requirement grown 1.4x since the last step) the owner
  ran it to 1944.4.1 and is satisfied: park on 6+1 at 149 gun tanks + 42 modern per division, the
  frozen B cohort on 5+2 at 69 modern, one division on 4+3, 0 free modern chassis, no hollow
  battalion anywhere (report 7g, save `resultat final`). Research record: report sections
  7c-7g, `tools/archive/modern_switch_experiment/`, `documentation/MODERN_SWITCH_RECAP_2026-09-22.md`.
- **SHIPPED 2026-09-22 `[modern-tier-ladder]`**: the modern family's targets are GENERATED once
  per tier (registry `tier_ladder`, `emit._tier_blocks`; tier k = k modern + N-k medium main-gun
  battalions, enabled by the code AND `WA_AI_TEMPLATES_modern_tier` = k, top tier at N..10);
  `WA_AI_TEMPLATES_update_modern_tier_latch` (monthly, after the chassis latch) inits the flag
  to 1 (to the ceiling 10 when the park already fields modern battalions - a pre-ladder save is
  never re-cut down) and climbs one tier per pulse while
  `WA_AI_TEMPLATES_should_step_modern_tier` holds (`is_modern_tier_filled`: modern in armies /
  required > `modern_tier_fill_bar` 0.5; `has_adopted_modern_tier`: required > the value stored
  at the last step x (1 + `modern_tier_adoption_share` 0.5 / v) - half of the (v+1)/v growth a
  full re-cut to the next tier gives; both reviewers caught that the first draft's fixed 1.4 was
  unreachable from tier 3 on, and the `resultat final` save had indeed sat at tier 3 since
  1944.2.7 under the throwaway's fixed bar). The ceiling 10 is one constants-registry group
  (`templates_modern_tier_max`, owner = registry `max_value`, three script mirrors). Big
  scripted-effect change on a system with a harness -> SHIPPED-UNTESTED until the owner's
  console run; ALSO owed: one ladder run on THIS build read from saves at three dates (the only
  positive run so far is the throwaway's, read at one date). The priming floors / -50 damp / `can_upgrade_in_field` of the
  earlier passes are left in place, all MEASURED inert or windowless; their removal is a
  separate decision.
- Verification (console, FRESH exe - a `reloadfile` poisons country triggers and measures
  nothing): run `WA_TEST_armor_budget` on a major inside the window. (i) `amorce:` prints
  `window=1` with a non-zero `priming-floor` while `latch=0`; (ii) `latch=1` never appears with
  both `stock` and `in-armies` under `seed`; (iii) `priming-floor=0` on every line where
  `latch=1`; (iv) the `tier:` row's `modern-production-line` is 1 only after the latch;
  (v) the `convert:` row, read across at least two runs months apart: medium demand FALLING and
  modern demand RISING while `latch=1`. (vi) `latch=1 + gate=0` with medium demand still falling
  means the engine does not read `can_upgrade_in_field` on a target without `replace_with` - the
  DERIVED bet is lost, the field is inert, and the piece costs nothing but should be recorded.
  (vii) the `ladder:` row: `tier` is never -1 while `latch=1`; across runs a month apart the tier
  climbs by at most one per month and only on lines where the previous run printed `filled=1
  adopted=1`; `fill > 1` for three months with `adopted=0` means the park is not re-cutting to the
  enabled tier (read `imgui show ai_templates`: one `__TIER_k` target of the current code must
  carry the arrow).
- Closed when: the owner pastes a harness run showing (i)-(iv), a scored campaign shows no major
  latching with cover under the bar on a park over min_park in the latch month, AND the `convert:
  row (v) shows the park actually moving - a campaign where medium demand stays flat for more than
  two years after the latch reopens this subject from the symptom, whatever the fill numbers say.
  Since the ladder: ALSO (vii) above on a harness run, and a scored campaign where no armoured
  division of a latched major holds fewer than 80 % of its required tank chassis in any monthly
  save after the latch - the hollow park is the symptom this subject exists for.

### impassable-rail-guard — SHIPPED-UNTESTED (2026-09-19)
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build proven through `cddb2f605d`): NOT CHECKED - the criterion reads `game.log`, which a cloud save does not carry.
- Owner order 2026-09-19 (game log pasted: `[1941.04.14] memfile:2: build_railway: invalid or
  non-land province 12099`, "investigate this error", then "resolve 6 + implement after").
  Intended behaviour: the AI never queues, funds or records a railway on a province the engine
  refuses to build on.
- Symptom, MEASURED: province 12099 is in state 552 Western Desert (`impassable = yes`). WA had no
  representation of impassability anywhere - `tools/gen/map_generators/province_terrain.py` maps
  every `*_impassable` terrain name to code 8, which already means `mountain` - so
  `WA_AI_PATHFIND_PROV_get_neighbors` (control filter only) routed the land-war rail pass through
  it and the type-13 executor emitted the refused call. The route entered from state 456 Upper
  Egypt; the NA corridor nodes are in 452/447, so this was the land-war pass, not the corridor.
- The damage was not the log line, MEASURED: the same `meta_effect` wrote
  `WA_AI_PC_railway_connections` and `WA_AI_PC_railway_connection_level_` unconditionally, and
  **nothing anywhere decrements that mirror** - no purge, no sweep, the peace cancel clears queued
  projects only. DERIVED residual per hop, at war cadence 6w / target level 5 / 800 CP per
  hop-level: t0 L1, +6w L2, +12w L3, +18w L4, +24w L5 = ~4000 CP spent, nothing built, five
  type-13 queue slots consumed; and the rail g-cost divides by `level + 1`
  (`WA_AI_pathfinding_effects.txt`), so from t0+24w the phantom hop is the cheapest class of step
  on the map and attracts every later route. Not bounded, not self-healing.
- Scope, MEASURED: 25 impassable states, 227 provinces (UK/Egypt, ITA/FRA Sahara, SOV Siberia,
  CHI/JAP Gobi, BRA Amazon, AST, SAU, DEN Greenland). The state flag and the terrain name disagree
  on 63 provinces - 52 impassable-state provinces carry a normal terrain name, 11 `*_impassable`
  provinces sit in a passable state - so the set is keyed on the STATE trigger `impassable`
  (engine, STATE scope, 1.19.2 triggers doc), never on the name.
- Prior art, and why this is not a rival fix: `wa-lessons-learned` already prescribed it on
  2026-08-27 - "(ii) build multi-hop rail EDGE BY EDGE with `can_build_railway` guarding each
  edge". My first design tested impassability at the emission site; the engine own words here are
  "invalid or **non-land** province", one refusal reason among several, so that test would have
  left every other reason producing a phantom record. **Their rule is used verbatim.** What this
  subject adds is the entry own open item ("Wider caveat, unaudited: WA script-side pathfinding
  runs on the same graph ... whether any consumer cares is not established") - it does, and the
  runtime PC railway pass is the consumer. Caveat closed in the log.
- Change:
  - `WA_AI_MAP_set_province_impassable` (`WA_AI_MAP_effects.txt`): `every_state = { limit = {
    impassable = yes } }` x the existing `WA_AI_MAP_state_province_ids@THIS` arrays gives
    `global.WA_AI_MAP_province_impassable^<prov> = 1`. Wired into BOTH `WA_AI_MAP_startup` and
    `WA_AI_MAP_reload_all_data`. Runtime, not generated: the engine trigger IS the rule, so there
    is no file that can drift from `history/states/`. Header names
    `tools/gen/gen_rail_corridors.py parse_impassable_states` as the offline twin.
  - `WA_AI_PATHFIND_PROV_get_neighbors` (`WA_AI_pathfinding_effects.txt`): an impassable neighbour
    fails the filter. Unconditional across `_pathfind_prov_type` - land units cannot enter these
    states either. MEASURED: every live caller sets type 2 (rail), so today blast radius is
    railway only; types 0/1 have no caller.
  - `WA_AI_PC_start_railway_project` (`railway_helpers.txt`): `_rail_impassable_` read straight
    after the `_railway_family_` latch is zeroed and ANDed into the admission gate, so the segment
    is never queued, the family temp cannot leak, and `WA_TLM_r103_corridor_blocked_n` (a
    CONTROLLER-refusal counter) is not retargeted by a geography refusal.
  - `WA_AI_PC_add_finished_building_by_id` (`CONSTRUCTION_PRIORITY_core.txt`): `can_build_railway
    = { path = { x y } }` asked ONCE at the top of the effect into `_pc_rail_refused_`; it gates
    both the `pc_built_n` / `pc_built_by_type` counters and the type-13 branch. The PC railway
    mirror is stamped only on the success branch. Idiom copied from `WA_AI_RAIL_CORRIDOR_build_1`.
  - Telemetry: a refused hop books `WA_TLM_pc_refused_n` (the ledger failure half) instead of
    counting as built. `documentation/WA_TLM_TELEMETRY_SYSTEM.md` updated - the `pc_built_n` row
    also had a stale "1..16" against a code gate of `< 18`.
  - `tools/check_ai_layers.py`: `is_strategic_chromium_exporter` added to
    `NAME_COLLISION_EXCEPTIONS`. Pure omission - oil/rubber/tungsten were listed 2026-08-29 with
    the identical "capability composes identity; readers generated" rationale, chromium arrived
    2026-09-10 (`a28bced1d9`) and nobody extended the list. Its 14 readers are in the same
    generated `common/decisions/_resource_prospecting.txt`. Unblocks the commit gate.
- No save migration, owner ruling 2026-09-19 ("we are on a dev branch, we don't care about past
  games"). Consequence, stated so nobody re-derives it: `WA_AI_MAP_startup` self-skips on
  `WA_AI_MAP_initialized` and `on_startup` does not re-fire on load, so on a save started before
  this commit the impassable set is empty and the pathfinder filter is asleep - only the
  `can_build_railway` guard (which needs no data) protects it, and the phantom levels already in
  that save are never cleared. Start a new campaign to test.
- Not touched, deliberately: the generated adjacency still CONTAINS impassable provinces - it is
  the input of the offline landmass flood fill (`tools/gen/map_generators/landmass.py`, MEASURED
  to parse that file), and pruning it could split a landmass. The AIFC terrain score still reads a
  `desert_impassable` province as `mountain` (-50) rather than its base terrain; separate subject
  if it ever matters.
- Regression risk: LOW on route availability - MEASURED zero of the 1184 lines in
  `map/railways.txt` and zero of the 4219 rail-bearing provinces in the generated
  railway-connection data touch an impassable province, so no existing railway is reachable only
  through one; and all 15 pathfinder call sites already branch on `pathfind_prov_success_`, so an
  empty path lands on an exercised branch. DECLARED: `pc_built_n` falls and `pc_refused_n` rises
  across this commit, both toward the truth - do not score the drop as a regression.
- Verification (console, FRESH exe - a `reloadfile` poisons country triggers and measures
  nothing): (1) new game, `logs/game.log` contains `WA_AI_MAP: impassable provinces marked = 227`;
  (2) run to the first railway passes with an AI that rails near a desert (UK, ITA, SOV) -
  `game.log` contains ZERO `build_railway: invalid or non-land province` lines; (3) any
  `Railway REFUSED by can_build_railway` line is the guard working, not a failure.
- Closed when: the owner pastes a game.log showing the 227 line and no
  `invalid or non-land province` line over at least one railway pass.

### home-war-first — PARKED (2026-09-16)
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build through `cddb2f605d`, normal = historical difficulty DERIVED): reads 0 (first reading): 0 FRA divisions in Norwegian or Polish states in 8 saves 1939.10-1940.6, home front manned (MEASURED) - but weak: the Polish front lived 1 save and no Norway front ever formed. One more campaign reading 0 closes it.
- State: code ships with this subject update; **not verified in a campaign**. Parked, not `OPEN`,
  only because the live slots were already full (`armoured-waves` precedent, 2026-09-10).
- Owner order 2026-09-16: "tant que l'IA française est en guerre contre un voisin qui a plus
  d'usines qu'elle, elle ne doit pas envoyer de divisions en Norvège ou Pologne."
- Intended behaviour: while FRA is at war with a BORDERING country holding more
  `num_of_factories` than FRA, the Norwegian (strategic regions 11 / 297 / 191) and Polish
  (region 296) fronts draw no French divisions, and FRA stages no Scandinavian landing.
- Change: `[home-war-first]` adds the observation trigger
  `WA_AI_MILITARY_is_at_war_with_stronger_neighbour` (`WA_AI_MILITARY_triggers.txt`), the gates
  `WA_AI_MILITARY_should_fra_home_war_first_front` / `_invasion`, and two Country-layer blocks:
  four `WA_AI_MILITARY_FRA_home_war_first_<region>_FRONT` blocks (`front_unit_request` -100, one
  strategic region each) and four `_INVASION` twins (`invasion_unit_request` -200). The INVASION
  half is the one that stops the INITIAL commitment: `front_unit_request` sizes an EXISTING front,
  and a French expedition to Norway is a landing, so no front is there to size down.
- Scope note: the gate is tag-free and setup-agnostic (neighbour + factory count, no date, no
  event flag); only the `allowed = { original_tag = FRA }` addressing is French, per the owner's
  wording. Promoting the same gate to a Region or Faction layer is an open design question.
- **ASSUMED** until a campaign says otherwise: `front_unit_request` -100 is enough to zero the
  demand of an overseas allied front. The engine's request base is undocumented
  (`WA_AI_MILITARY_SYSTEM.md` §type table: "No base is stated").
- Verification (campaign probe): in a save taken while FRA is at war with GER (or any stronger
  land neighbour) and not capitulated, count French divisions located in Norway (states of
  regions 11 / 297 / 191) and Poland (region 296). Expected: **0**. Closed when two consecutive
  campaigns read 0 there while FRA still holds a manned metropolitan front.
- Residual, **DERIVED**: the block is a SUPPRESSION, not an evacuation. Divisions already ordered
  into Norway stay until the engine re-plans those orders; only new requests are refused.
- Lever choice, per `WA_AI_MILITARY_SYSTEM.md` ("The suppression lever is `invasion_unit_request`"):
  `invade` was rejected - it is keyed per target country, i.e. an enumeration (RNO/SCA/NOR) that
  goes stale in an ahistorical Norway, and -2000 would flatten a scripted Faction-layer beach.
  -200 leaves a +1000 scripted landing at +800.
- **OWED before trusting the gate**: a cold boot with 0 errors in `error.log`, plus a console read
  of `WA_AI_MILITARY_is_at_war_with_stronger_neighbour` for FRA in 1940 with GER at war. If
  `num_of_factories` is not readable inside `check_variable`, both sides read 0 and the gate is
  permanently FALSE - silently, with no error. The repo holds no other `check_variable` on that
  key; the two halves are each proven separately (`WA_AI_CONSTRUCTION_triggers.txt:350` bare,
  `events/wa_events_debug.txt:265` `ROOT.*`), the combination is not.
- Closed when: the probe above reads 0 in two consecutive analysed campaigns.

### minor-gun-floor — SHIPPED-UNTESTED (2026-09-16)
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build proven through `cddb2f605d`): closing half MET, verification half NOT MET. HUN researched `hun_anti_tank_1` 1940.8.12 and held 12 AT factories at 1941.1 (then 4) - but 12 >> the floor of 1, so the floor is not proven causal. No country under 10 MIL with an AT line in 6 sampled saves. >= 10-MIL countries fielding AT divisions with 0 AT factories: clean cases IRE (1941.1/1943.1, line asks 5, gets 0) and CHI (1943.1, 104 MIL, asks 10, gets 0); others (BUL/SPR/D02 1939.1, RAJ/SAF 1941.1) may sit under the trigger's own bars (ASSUMED). Harness still owed.
- Origin: owner playthrough report 2026-09-16 — "des pays, comme la pologne, débloque du matériel
  comme les canons antichars, et décide de le produire, donc une ligne est ouverte, et les usines
  pas assignées pendant longtemps, car en bas de la liste. j'ai vu que l'artillerie a une usine au
  minimum d'assignée, mais pas les canons antichars". Intended behaviour: a country whose TEMPLATES
  field a gun keeps at least one factory on that gun, whatever the engine's perceived need says.
- MEASURED before the fix: `anti_tank_equipment` has NO `min_factories` anywhere in the DEFAULT
  tier — `WA_AI_PRODUCTION_DEFAULT_ground.txt:78` carries only
  `equipment_variant_production_factor value = 15`, and a factor multiplies a need that sits near 0.
  The only generic AT floor is `WA_AI_PRODUCTION_DEFAULT_maintenance.txt:96` (1/2) and it is
  CONDITIONAL on a shortage reading; artillery's floor for POL/HUN/SWE was UNCONDITIONAL, from the
  LEGACY tag file `common/ai_strategy/POL_HUN_SWE.txt` (`minor_unit_production`, type
  `artillery` = 1). That asymmetry — unconditional gun floor vs shortage-only AT floor — is the
  owner's symptom. The generic `artillery_equipment` floor at `DEFAULT_ground.txt:67` is gated on
  `WA_AI_CONFIG_is_major_country`, i.e. the 7 majors only, so no non-major had a generic gun floor.
  CORRECTION to this session's first reading: POL starts at **22** military factories, not 19
  (summed over `history/states/` by owner tag; the first count dropped the two states whose
  filenames contain a space). POL is therefore ABOVE `wartime_min_mils` = 20 and the maintenance AT
  floor IS reachable for it — the 20-MIL bar is NOT what blocks Poland, so the establishment gate
  below is the critical unknown. The industry bar matters for the 10-20 band instead: HUN 14,
  SWE 12, ROM 19, YUG 11, RAJ 12, HOL 12, AST 10, BEL 10, TUR 10 had no generic gun floor at all.
- Change (2026-09-16), 13 files touched + 1 deleted:
  - `common/script_constants/wa_ai_production.txt`: new `industry.tier_small_mils = 9`, read as
    `> tier_small_mils` (>= 10 MIL). Owner requirement: the floor must not reach a micro-state
    ("on veut pas que ça impacte le Bhoutan"; BHU/LUX/PAN sit at 0-2 MIL). Same tiering the
    `[raj-trucks]` floor already uses for the same reason.
  - `common/scripted_triggers/WA_AI_PRODUCTION_ground.txt`: `WA_AI_PRODUCTION_has_artillery_demand`
    / `has_anti_tank_demand` (layer 2, `num_target_equipment_in_armies_k@<archetype> >
    constant:wa_ai_production.maintenance.target_min_k` — the establishment reading the maintenance
    floors already use), and `WA_AI_PRODUCTION_should_floor_artillery_minor` /
    `should_floor_anti_tank` (layer 3).
  - `common/ai_strategy/POL_HUN_SWE.txt` DELETED, `common/ai_strategy/wa_default.txt`,
    `common/ai_strategy/HUN.txt`, `common/ai_strategy/GER.txt`: the whole POL/HUN/SWE production
    exception folded into the generic tier, its two diplomacy blocks moved to their own country
    files (see below).
  - `common/scripted_triggers/WA_AI_PRODUCTION_maintenance_triggers.txt`,
    `common/script_constants/wa_ai_production.txt`,
    `documentation/WA_AI_MAINTENANCE_FLOOR_PROPOSAL.md`: the anti-tank floor totals restated as
    2 short / 4 deep, and F1 extended to cover the two new baseline floors.
  - `tools/constants_registry.json`: new advisory group `production_ground_floor_base` pairing
    `wa_ai_production.maintenance.ground_floor_base` with the `ai_strategy value =` literals that
    cannot resolve `constant:`. Registry markdown regenerated.
  - `common/ai_strategy/WA_AI_PRODUCTION_DEFAULT_ground.txt`: two blocks,
    `equipment_production_min_factories_archetype value = 1` on `artillery_equipment` (non-majors
    only — mutually exclusive with the major block, they never sum) and on `anti_tank_equipment`
    (everyone above the bar; there was no block to double with).
- Forced-floor table, per band, non-major (both reviewers required it). `deepen` implies
  `maintain` (`maintenance_triggers.txt:306`), so the two maintenance blocks fire TOGETHER and sum.

  | mils | `artillery_equipment` | `anti_tank_equipment` | added here | share of band low edge |
  | --- | --- | --- | --- | --- |
  | 10-20 | 1 (new) | 1 (new) | 2 | 2/10 = **20 %** |
  | 21-49 | 1 (new) | 1 new + 1 maintenance = 2 | 2 | 2/21 = 9.5 % |
  | >= 50 | 1 (new) | 1 new + 1 + 2 maintenance = 4 | 2 | 2/50 = 4 % |

  20 % at the 10-MIL low edge is AT the repo's ~20 %-of-low-edge standard, not over it, and only
  because the legacy POL/HUN/SWE artillery floor went out in this same commit: keeping it would
  have made SWE 3/12 = 25 %.
- Regression risk, stated: the forced-floor set for a minor is ALREADY over-subscribed and this
  adds 2 to it. Whole-arsenal worst case for a 10-20 MIL minor at war with empty stockpiles,
  MEASURED by summing the blocks that can all be enabled at once (`DEFAULT_ground.txt:41-42` says
  the infantry tiers stack on purpose): infantry 1 + 5 + 12 = 18, support 2 + 5 = 7, motorized 3,
  artillery 1 (new), anti-tank 1 (new) = **30 forced factories on <= 20**. 28 of those 30 are
  pre-existing. What the engine does when floors exceed the arsenal is **ASSUMED** — the 1.19.2
  doc only says `equipment_production_min_factories` "doesn't take into account how many factories
  are actually available", it does not say how the excess is resolved, and a save cannot show it.
- Rests on **F1** of `documentation/WA_AI_MAINTENANCE_FLOOR_PROPOSAL.md` §7, still open: does
  `equipment_production_min_factories_archetype` actually force allocation on an archetype whose
  perceived need is ~0? If F1 is false these two floors are inert, exactly like the maintenance
  ones. Same named test: `event wa_maint.3 <TAG>`, then read the production panel.
- ASSUMED and owed a console reading: that `num_target_equipment_in_armies_k@artillery_equipment`
  and `@anti_tank_equipment` are non-zero for a country whose templates carry those battalions
  (AT battalions and regimental AT companies ARE in `WA_AI_TEMPLATES_infantry.txt`, MEASURED, 12
  sites). If the variable reads 0 there, both new floors are inert and the fix does nothing.
- Harness: section **B2** added to `common/scripted_effects/WA_TEST_maintenance.txt` (it already
  read both establishments). Run it as **HUN or SWE**, not POL - POL (22 mils) is the only one of
  the three above `wartime_min_mils` = 20, so a POL-only PASS never exercises the 10-20 band where
  the new floor is the SOLE floor. PASS = the `gun floors:` line shows `mils` >= 10,
  `anti_tank require` > 0.10k and `floor=1`, and the production panel then shows >= 1 factory on
  the AT line. A second run as POL after its AT tech covers the original symptom.
- **Falsification line, three countries specifically**: if
  `num_target_equipment_in_armies_k@artillery_equipment` reads 0 for POL/HUN/SWE, they are
  STRICTLY WORSE OFF than before this commit - their deleted floor was unconditional, the new one
  is not. That single reading decides whether this commit is an improvement or a regression for
  them, which is why the harness runs on HUN/SWE first.
- Verification (campaign): in a 1938+ save, every country with >= 10 military factories and a
  non-zero AT establishment has >= 1 factory on `anti_tank_equipment`; no country under 10 MIL has
  a forced AT line.
- Closed when: the harness output above is pasted here, then one analysed campaign shows a minor
  (POL/HUN/SWE/ROM/CZE class) producing AT guns within a year of researching them.
- Legacy removal done HERE. Owner ruling 2026-09-16, after the reviewers made the artillery half
  blocking and the scan showed the rest had no generic counterpart: "si le systeme generique n'a
  pas de valeurs pour les pays actuels, alors il faut aligner POL HUN et SWE dessus et supprimer
  leur exception". `minor_unit_production` and `minor_highered_armored_production` are therefore
  DELETED whole, not migrated:

  | What it carried | Where it goes |
  | --- | --- |
  | `min_factories id = artillery value = 1` | `WA_AI_PRODUCTION_floor_artillery_minor` (generic) |
  | `min_factories id = armor value = 1` | DELETED. `[armor-prod-category]` forbids a need-blind floor under the `armor = 100` category push. **MEASURED after this commit: no `equipment_production_min_factories` on `id = armor` exists anywhere in `common/ai_strategy/`**, so that rule is universally true for the first time |
  | `equipment_production_factor` infantry 40 / artillery 25 / armor 20 | DELETED, not migrated. The generic tier owns no ground CATEGORY push at all, so three countries do not get to keep one |
  | naval `unit_ratio` capital 20 / sub 10 / screen 30 | POL/HUN/SWE removed from the exclusion list of `wa_default.txt` `default_unit_production`, which they were in ONLY because this block existed. They now take the generic 20 / 10 / **40** |
  | `HUN_central_powers` / `GER_central_powers` (diplomacy, nothing to do with production) | moved to `common/ai_strategy/HUN.txt` and `common/ai_strategy/GER.txt`. `POL_HUN_SWE.txt` is then empty and is DELETED |
  | `minor_highered_armored_production` | DELETED - it had zero `ai_strategy`, it was inert |

  Regression risk, stated, and it moves in TWO OPPOSITE directions - the first draft of this line
  said "fewer guns and tanks" and was wrong about the tanks (caught by the architecture review):
  - **Guns: down.** They lose the `infantry 40` / `artillery 25` category push no other country
    has. The `infantry` CATEGORY holds every towed gun archetype (MEASURED, `type = { X infantry }`
    in `common/units/equipment/`), so all of them lose relative weight at once.
  - **Armour: they lose their only guaranteed allocation, and the generic push does NOT replace
    it.** Caught by the lessons review; my first write-up claimed "they already had `armor = 100`"
    and that is false. **MEASURED gate chain**: `WA_AI_PRODUCTION_armor_category_push` requires
    `WA_AI_TEMPLATES_use_armor_templates` (`WA_AI_TEMPLATES_triggers.txt:188`), which for a
    non-CONFIG-listed country requires `num_of_military_factories > 150` OR
    `has_tech = mobile_warfare_drive_tech`; `WA_AI_CONFIG_DIVISIONS_use_armored_divisions`
    (`WA_AI_CONFIG.txt:462`) lists only ENG/FRA/USA/GER/SOV, plus JAP/ITA on historical. POL 22 /
    HUN 14 / SWE 12 reach it ONLY by researching mobile warfare.
    What they actually have left, by band:
      - POL (22 mils): the per-chassis maintenance floors stay available - they are gated
        `NOT = { WA_AI_PRODUCTION_armor_category_push }`, so a push that never fires does not
        suppress them - but they need > 20 mils AND an already-fielded tank park
        (`num_target_equipment_in_armies_k@<chassis>`). POL clears the mils bar.
      - HUN (14) / SWE (12): below `wartime_min_mils` = 20, so no maintenance floor of any kind.
        **After this commit they have zero forced armour allocation, where they had a guaranteed 1.**
    **OWNER DECISION 2026-09-16, closed**: "un petit pays sans doctrine blindee ne fabrique pas de
    chars, c'est normal". No bootstrap lever. A country that does not pass
    `WA_AI_TEMPLATES_use_armor_templates` builds no tanks, by design - HUN and SWE at zero forced
    armour allocation is the intended outcome, not a regression to fix later. Recorded durably at
    the owning site (`[armor-prod-category]`, `WA_AI_PRODUCTION_DEFAULT_tanks.txt`) so the next
    reader does not re-add a floor to "fix" it, and in memory so it is not re-reported as a bug.
  - **Naval: screens weighted 40 instead of 30**, the other two ratios unchanged.
  That shape is the intended outcome, not a side effect: it is the shape every other minor has.
- Doc drift corrected while here (**MEASURED**, whole-file scans): the "ALSO FLOORED ELSEWHERE"
  paragraph of `WA_AI_PRODUCTION_maintenance_triggers.txt` and §3 of
  `documentation/WA_AI_MAINTENANCE_FLOOR_PROPOSAL.md` both named a "CZE historical plan" floor of
  2 on the `armor` type. It never existed in this tree: `CZE_unit_production` and
  `CZE_highered_armored_production` carry **zero** `ai_strategy` entries, like the POL/HUN/SWE
  twin. Both texts rewritten.
- Still NOT in this commit: `equipment_production_min_factories id = infantry` at
  `common/ai_strategy/SOV.txt:2822`, the two inert CZE blocks, and the rest of the 2026-09-16
  overlap inventory (`default.txt:35` stockpile ratio, `SOV.txt:1028`/`:2599` land XP, the
  hand-written `production_upgrade_desire_offset` of CHI/FRA/SOV/PRC). Full overlap inventory produced 2026-09-16 (also lists
  `default.txt:35` stockpile ratio, `SOV.txt:1028`/`:2599` land XP, the naval `unit_ratio` layer,
  and the hand-written `production_upgrade_desire_offset` in CHI/FRA/SOV/PRC).

### sov-conscript-troops — OPEN (2026-09-11)
- 2026-12-23 · `64f1aa8d` · **NOT EXERCISED** — **MEASURED** June–August 1941 saves show 327/418/448 deployed divisions, zero conscript divisions and no completed `SOV_rebuild_the_army`. **DERIVED** Deployed manpower was 5.79/7.18/7.34 M.
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build proven through `cddb2f605d`): NOT EXERCISED. "Prízyvnaya dívízíya" template exists from 1942.6, 0 divisions on it in all 47 monthly saves 1941.6-1945.4; SOV army manpower 4.14 M at 1941.6 and 5.36-6.42 M after (report `army_manpower`, equated with `has_army_manpower` ASSUMED) - the < 4 M gate never opened, so no wave and nothing outside a wave.
- Owner order 2026-09-11 ("SOV_Army_conscript_troops a été cassé par le rework des templates").
  Intended behaviour: the Soviet AI and the human player take the same conscript-wave decision on
  the same template, gated on men actually in the field.
- Symptom, MEASURED (`common/decisions/SOV_factions.txt`, git): the AI branch gated on and spawned
  `"Soviet Rifle Division"`, a template whose only creators (`events/WA_AI_CHEATS_SOV.txt`,
  `history/units/SOV_infantry.txt`) were deleted in `b2e800e2d1` (2026-02-04). `available` was
  false for every AI SOV since, so the AI never took the decision.
- Change: (a) `SOV_rebuild_the_army` creates `"Prízyvnaya dívízíya"` for the AI too (the
  `is_ai = no` wrapper is gone; `obsolete = yes` / `division_cap = 240` unchanged); (b) one
  `available` for both: `has_manpower > 206400`, `has_army_manpower = { size < 4000000 }`,
  `has_template`; the reserves-variable block and both `has_army_size` gates are gone; (c) one
  `remove_effect`: `add_manpower = -206400`, two 6-division waves on the existing state chains,
  `start_equipment_factor = 0.02`, `start_manpower_factor = 1`, no stockpile prelevement - the
  divisions reinforce organically. Owner rulings: same template for both, stockpile untouched,
  2 % equipment, manpower factor 1 because the effect removes the men.
- Manpower, DERIVED from `common/units/` sub-unit `manpower` values: 9 x 1000 heavy horse infantry
  + 4 x 500 horse artillery + 2 x 500 horse AT + 6 x 300 regimental companies + support
  800 + 500 x 5 + 300 x 2 = 17 200 per division; 12 per decision = 206 400 (was 135 600 human /
  171 600 AI, both unexplained).
- Regression risk, DERIVED: the human path drops from 10 % to 2 % starting equipment and from a
  135 600 to a 206 400 manpower cost, and loses the `< 241 infantry / < 91 motorized` size gates
  (replaced by the 4 M field-manpower gate). ASSUMED: the engine AI does not recruit the obsolete
  template on its own and the infantry ai_templates role does not decommission it (same capture
  mechanism as the garrison note in `WA_AI_TEMPLATES_garrison.txt`).
- No harness owed: a decision file and a focus reward, no `WA_AI_*` scripted effect, no on_action.
- Verification (campaign): a monthly SOV save after Barbarossa shows divisions of template
  `Prízyvnaya dívízíya` owned by an AI SOV, their count rising in steps of 12 while
  `has_army_manpower` stays under 4 M, and stable between steps.
- Closed when: one AI SOV campaign shows at least one conscript wave after Barbarossa and no
  Prízyvnaya division outside the waves.

### armoured-waves — PARKED (2026-09-10)
- State: code ships with this subject update; **the console harness has NOT been run**. Parked,
  not `SHIPPED-UNTESTED`, only because the four live slots were already taken
  (`resource-infra-targeting` precedent, 2026-09-09). Promote to `SHIPPED-UNTESTED` and run
  `event wa_test_tmpl.1 SOV` the moment a slot frees; until then the behaviour is unverified.
- Owner order 2026-09-10 ("oui, branche-le"). Intended behaviour: a country holding the
  `armoured_waves` sub-doctrine fields the ARMOURED_WAVES twin of whatever 30-width armour
  composition its ladder already chose, instead of the base twin.
- Symptom, **MEASURED** (mod files): 48 `*_ARMOURED_WAVES` ai_template blocks exist — 17 medium
  (`6200-6216`), 17 modern mirror (`6700-6716`), 14 heavy (`7200-7213`) — and NO code path in
  `common/` or `events/` ever wrote a `_template_value` in those bands. Dead code since
  `51bbac508e` "Finished AI Armoured Wave Templates".
- Cause, **MEASURED** (script): `WA_AI_TEMPLATES_calculate_medium_armor_template` writes only
  `6000/6001/6100-6116` (plus the `+500` modern-chassis `_tier_offset`) and
  `WA_AI_TEMPLATES_calculate_heavy_armor_template` only `7000/7001/7100-7113`. Neither ladder,
  and neither `WA_AI_TEMPLATES_*` trigger file, ever read the sub-doctrine.
- Change: `[armoured-waves]` adds the decision trigger
  `WA_AI_TEMPLATES_use_armoured_waves_templates` (`has_doctrine = armoured_waves`) and the
  effect `WA_AI_TEMPLATES_apply_armoured_waves_mirror` (`+100` on `_template_value`, copying the
  existing `WA_AI_TEMPLATES_apply_motorized_hospital_mirror` lever). Called in the medium ladder
  guarded on `_template_value > 6099` and BEFORE the `+500` chassis offset, and in the heavy
  ladder guarded on `> 7099`.
- Why `+100` is the whole change, **MEASURED**: the pairing is 1:1 for all 48 pairs — base value
  `+100` = wave value, wave block name = base block name + `_ARMOURED_WAVES` — and the only
  composition difference in every pair is battalion/company COUNTS. No wave twin names an
  equipment type its base twin did not, so the ladder's existing composition validation still
  holds and no branch needs re-validating at the wave tier.
- Impact, **DERIVED**: the `armoured_waves` sub-doctrine cuts armour combat width by 40 %
  (24 battalion lines, `common/doctrines/subdoctrines/land/armor_subdoctrines.txt`). With the
  doctrine the wave twins land at 26.4-28.2 width against 30-33 for the base twins; without it
  they would be 36-40. Today the doctrine is reached by historical difficulty +
  `WA_AI_CONFIG_is_deep_battle` (SOV) and by the GER Barbarossa catch-up fallback; competitive
  never picks it. The gate reads the live doctrine, so any country that acquires it is covered.
- Regression risk, **DERIVED**: the `+100` lever is shared with the motorised-hospital mirror,
  whose six call sites are all in the infantry / mountaineer / marines ladders — no collision on
  armour values (verified by grep). The order matters and is asserted in the code comment: after
  the chassis offset, `6500 + 100` would land on `6600` (20-width modern MEC → 30-width modern
  MOT). A country that gains the doctrine mid-campaign flips at the next monthly pass and its
  divisions converge in the field (`can_upgrade_in_field = yes` on every wave block).
- Readers of the changed value, **MEASURED** (principle 3(a), full enumeration): outside
  `common/ai_templates/` exactly three files read a literal `WA_MEDIUM/HEAVY_ARMOR_TEMPLATE`
  value. Two of them broke on this change and are fixed in the same commit:
  - `WA_AI_TEMPLATES_is_medium_mis_family` listed only `6105-6110`. With the doctrine the flag
    reads `6205-6210`, the trigger fell to false, and the light ladder's MIS redirect plus the
    `..._FINAL_MIS` enable went silent — conversion would land on the pure 9+6 that
    `[armor-class-handoff]` exists to prevent, on SOV, which is both the only wave country and
    the light-support park country. Added `6205-6210`. The MODERN bands `6605-6610` /
    `6705-6710` deliberately stay out: the FINAL is built from `medium_armor` /
    `medium_infantry_support` battalions, so a modern-chassis role would be pointed at a
    composition it never claims — that also explains the pre-existing absence of `6605-6610`,
    which is therefore NOT a gap to close here.
  - `WA_TEST_armor_budget.txt` band lists `_abt_bandmed` / `_abt_bandmod` omitted the wave
    values; its own header says a missing value "reads as no template and looks like a
    template-system failure". Added `6200-6216` to the medium band and `6700-6716` to the
    modern one — the doctrine moves the value, not the chassis.
  - the third, `WA_AI_TEMPLATES_effects.txt`, reads only `WA_LIGHT_SUPPORT_ARMOR_TEMPLATE`
    `15007/15008` — unaffected.
- Checker updated: `tools/check_templates.py` modelled only the motorised-hospital `+100`, and
  reported all 48 wave blocks as `TEMPLATE-NO-VALUE`. It now reads the waves mirror's floor out
  of the script (`waves_mirror_floor`) instead of carrying its own copy, and applies it BEFORE
  the `+500` tier offset. Run: 0 WARN, 4 pre-existing `SLOT-SUFFIX-MISMATCH` ERRORs in
  `WA_AI_TEMPLATES_hq.txt`, untouched by this subject.
- Timeline of a doctrine pick, **MEASURED** except where marked (no "self-healing" adjective
  without this table, AGENTS.md 3(f)):

  | t | event | cadence | state |
  | --- | --- | --- | --- |
  | t0 | AI picks `armoured_waves` | whenever it spends army XP | flag still `61xx`/`71xx` |
  | t1 | monthly template pulse (`WA_AI_misc_on_actions.txt:274`) | ≤ 31 days after t0 | `update_target_template` clears the flag and sets `62xx`/`72xx`; INTENT has moved |
  | t2 | engine best-template / field-upgrade pass | **ASSUMED**, not measurable from script | fielded divisions walk to the new target (`can_upgrade_in_field = { always = yes }` on all 48 wave blocks, MEASURED) |

  My gate needs no latch-ordering slot in the monthly pulse: unlike the mechanization / chassis /
  hospital latches it reads the doctrine directly, not a WA flag another latch writes this tick.
- Shape check before arming, **MEASURED**: every wave block is 18 line battalions with 8-10
  regimental-support companies. Neither number is new to this mod — 20- and 22-battalion
  templates already ship live (`COUNTRY_SWI_MILITIA_20_HRS`, `COUNTRY_SOV_LIGHT_SUPPORT_ARMOR_44_
  TEMPORARY`) and 37 live templates already carry 10 regimental-support companies on only 15
  battalions. Whether the engine's designer can reach these targets by greedy edits is the
  engine boundary and stays **ASSUMED** until the harness runs.
- Residual NOT fixed, **DERIVED**: the light-support conversion FINALs
  (`..._TRANSITION_HVY_MOT_FINAL` and siblings) are compositional mirrors of `7100` / `7105`, so
  on a wave country they present 9+6 while the heavy role targets 11+7. Their `enable` blocks key
  on `WA_LIGHT_SUPPORT_ARMOR_TEMPLATE` values only, so nothing goes silently false — the residual
  is a count mismatch the field upgrade closes, not a dead redirect. Naming it rather than
  claiming it is harmless: closing it means authoring wave FINALs, a design call for the owner.
- Recon drift fixed on owner order 2026-09-10 ("corrige aussi le recon de 6200"), **MEASURED**:
  three blocks had been missed by the `7f7cde47ef` sweep — `6200` in the hand-maintained medium
  file, `6600` and `6700` in the generated mirror. All three now read
  `recon_light_tank_company_divisional`, and the three armour template files are internally
  consistent: 36/36 medium, 36/36 modern, 30/30 heavy. The two mirror lines were applied by hand
  ONLY because they move the file TOWARD its generated form — the generator emits exactly them —
  so they do not collide with the divergence recorded below.
- **The modern mirror and its generator had both diverged. Resolved on owner order 2026-09-10
  ("option 1, reporte les reglages dans l'original") — the generator now reproduces the committed
  file byte for byte, verified.** Two separate faults were behind it:
  - The generator silently dropped the whole wave band. `build()` iterated exactly two width
    groups, `value % 1000` in `[0,100)` and `[100,200)`; `6200-6216` matched neither and was
    emitted nowhere, with no error and no count check — 19 blocks written where the source has
    36. Fixed by adding the `(200, "30 Width Armoured Waves")` group, with a comment saying the
    band list IS the contract with the source file.
  - Six modern twins had been hand-tuned in the OUTPUT: `6602`/`6603` and `6702`/`6703` promote 3
    of their own assault guns from regimental support to the LINE, and `6700`/`6701` shave one
    hull for one infantry battalion. The reason is cost — a modern hull is far dearer than a
    medium one, so these variants trade hulls away rather than field twelve.
  - **Where the tuning went, and why not into the medium source, MEASURED**: medium `6102` has no
    `light_assault_gun_battalion_line` at all; writing one there to satisfy the mirror would
    change the MEDIUM template, which is live for every non-modern country. The numbers therefore
    live in `COMPOSITION_OVERRIDE` in the generator — the thing that owns the output — keyed by
    medium value, each entry carrying its reason. `build()` raises on a key that no longer matches
    a medium block, so a stale override cannot silently stop applying (both guards exercised).
  - Closing check: `build()` output vs the committed file = 0 divergent lines, and a real run
    reports "up to date". The file is reproducible from its source again.
- Harness: `WA_TEST_TMPL_armoured_waves` added to `common/scripted_effects/WA_TEST_templates.txt`,
  called from both `wa_test_tmpl.1` (report) and `wa_test_tmpl.2` (pre/post of a real pass). It
  logs `doc` / `med_set` / `med` / `hvy_set` / `hvy`. `doc=1 med_set=1 med=0` = the mirror did not
  fire; `doc=0` with `med>0` or `hvy>0` = an overwidth target and a stop-the-campaign reading.
- No WA_TLM metric: §3.8 "standing" is a system-health invariant asked of EVERY campaign, and one
  country holds this doctrine on the historical path. The console harness is the decisive read.
- Verification (owner console): on a save where SOV holds `armoured_waves`, `event wa_test_tmpl.1
  SOV` must read `doc=1` with `med` in `6200-6216` or `6700-6716`. Control: any country without
  the doctrine must read `doc=0 med=0 hvy=0` while `med_set=1`.
- Closed when: the harness reads `doc=1` with a wave value on a doctrine-holding country, the
  control country reads `doc=0` with no wave value, and one campaign shows no country carrying a
  wave value with `doc=0`.
- **[armor-12-3] folded in on owner order 2026-10-01** ("oui pour tout"; stays PARKED for the WIP
  limit, behaviour SHIPPED and unverified — promote with the rest of this subject). Intended
  behaviour: every 30-width armour division is 3 mobile-infantry battalions + 12 armour/variant
  battalions, 9 armour under Armoured Waves. New games only (owner: no in-flight compatibility).
  - Change: registry `line_budget` 12, `mobile_infantry` 3, waves -3 armour / 0 infantry,
    `applies_to_motorized` true (A14 closed: motorized wave twins now land on 30), modern
    `tier_ladder.max_value` 12. Declared 30-width light / light-support profiles moved 10+5 →
    12+3 and 7+3+5 → 9+3+3; the 20-width starters and the SOV 44-battalion corps are untouched.
    Hand mirrors of the tier ceiling moved to 12 (latch chain, `should_step` cap, `has_adopted`
    divisor chain — now a registered mirror —, `WA_TEST_armor_budget`).
  - **MEASURED** (generator): 2916 targets (+150 motorized wave twins), 0 ERROR 0 WARN; all
    pre-existing wave twins keep their composition. New check `FINAL-DRIFT` (validate.py) fails
    the generation if a `*_FINAL` hand-off stops matching an emitted destination target — the
    `[armor-class-handoff]` stall; it fires on a FINAL left at 10+5 (negative control run).
  - Impact, **DERIVED** (unit files): per division main-tank chassis +20 % (+29 % with a line
    variant), mechanized equipment -40 %, manpower 11 000 → 9 600, mean line org ≈26.7 → 20. The
    SOV light-support MIX now fields 9 support battalions per division, so the 10k fielded bar is
    crossed with fewer divisions than the ~59 the old 7/5 shape was sized for. **ASSUMED**: the
    engine refills the larger tank requirement at the same ~quarter lag measured on the modern
    switch.
  - Verification (owner, in game): an AI armour country's division designer (or a save's
    `division_template` of a `WA_AI_TEMPLATES_GENERIC_*_ARMOR_30_*` target) shows 12 armour + 3
    mobile infantry, 9 + 3 with the doctrine; the `WA_TEST_armor_budget` `ladder:` row on a modern-switched country reads
    `tier` climbing past 10 to at most 12.

### resource-infra-targeting — PARKED (2026-09-09)
- State: implementation ships with this subject update; parked only because the four OPEN slots
  are already occupied. Re-open when one slot is free for owner-game verification.
- Owner order 2026-09-09 ("implémente le fix"). Intended behaviour: resource-extraction
  infrastructure targets only a state carrying a resource that currently justifies this strategy.
- Symptom, **MEASURED** (owner playthrough): with SOV `WA_AI_needs_bauxite = 3`, priority
  construction selected states 876 and 226; their state files contain no bauxite.
- Cause, **MEASURED** (script): `WA_AI_resource_extraction` proved only that one qualifying state
  existed, then `WA_AI_get_resource_slot_scores` admitted every rich controlled state and
  `WA_AI_priority_queue_INF_resource` accepted the first buildable score without rechecking need.
- Change: `[resource-infra-targeting]` centralises the existing seven active branches in the
  state-scope observation `WA_AI_CONSTRUCTION_has_needed_resource_for_infrastructure`, reused by
  the existence gate, score-list admission, standard queue consumer and PC queue consumer.
- Impact, **DERIVED**: historical SOV with only bauxite at need 3 excludes 876/226 and retains its
  bauxite states; an ahistorical country with another need at 3 retains states matching that need.
  Multiple simultaneous needs remain composable. The legacy standard consumer now gets the same
  final guard; it has no live caller in `common/` or `events/` at this revision.
- Regression risk, **DERIVED**: a state can disappear from resource scoring when it contains no
  currently needed resource. This is the intended restriction; resource thresholds, scores,
  priority, budget, cadence and controlled-state perimeter are unchanged.
- Harness: none owed — 36 changed PDXScript lines, no on-action effect signature/scope change, and
  non-rail priority construction has no existing `WA_TEST_*` harness.
- Verification (owner game): with only `WA_AI_needs_bauxite = 3`, first inspect the type-25 PC
  target state, then let that project complete; its state has bauxite >15 and 876/226 are absent
  from type-25 starts. Repeat with one non-bauxite need at 3 to prove the generic branch.
- Closed when: the owner game verifies both queue admission and one completed infrastructure level
  for bauxite-only and one other-resource scenario, with no type-25 start in an unrelated state.

### air-budget — SHIPPED-UNTESTED (2026-09-17)
- **Carrier-major min-factory floors: 4 → 2, written 2026-12-21
  (owner order: "WA_DEFAULT_production_carrier_planes_major_fighter and WA_DEFAULT_production_carrier_planes_major_nav_bomber should go from 4 to 2").**
  - Change: `WA_DEFAULT_production_carrier_planes_major_fighter` and
    `WA_DEFAULT_production_carrier_planes_major_nav_bomber` (`common/ai_strategy/WA_AI_PRODUCTION_DEFAULT_cv_plane.txt`)
    `value = 4` → `value = 2`. Additive open-line floor for a ≥ 10 fleet-carrier navy drops from
    `1 + 4 = 5` to `1 + 2 = 3` per role (total `10` → `6`); cap-closed maintenance floor stays `1`.
  - Synced stale `1 + 4` / `+4` / `5` references in `WA_AI_PRODUCTION_DEFAULT_cv_plane.txt`,
    `WA_AI_PRODUCTION_carrier_planes.txt`, `WA_AI_PRODUCTION_air.txt`, `WA_TEST_air_budget.txt`,
    and `documentation/WA_AI_AIR_PRODUCTION.md`.
  - Reviews: `wa-architecture-reviewer` `OK`; `wa-lessons-reviewer` `CONCERNS` (do not recompute
    absolute years from `2.5 IC/day / 24 IC` — rewritten as a relative 3× comparison).
  - Risk: when engine deck demand is ≤ 3 MILs, carrier-major replenishment runs 40 % slower (3 vs 5
    need-blind MILs per role); when engine demand exceeds 3 MILs it still requests more, subject to
    production-line priority.
  - Verification (next campaign): carrier majors (≥ 10 fleet carriers, open unsaturated lines) floor
    at `3` MILs per role when deck demand is below floor, without emptying decks.
- **Carrier lines: Sea Gladiator rung + open through the Battle of Britain, written 2026-12-21
  (owner order: "allow the sea gladiator for ENG, and make Battle of britain not cancel cv planes").**
  - MEASURED (campaign `d16c65ef`, monthly saves): ENG held the Sea Gladiator tech from 1937.12.19 but
    no carrier-fighter line appears before 1941.7; Swordfish ran on 5-6 factories until 1940.7, then no
    carrier line at all 1940.8-1941.6; carrier naval bombers (deck + land) 381 -> 295 over 1940.6-1941.6.
  - Overturns, for the British tree only, the `[rung-1940]` call recorded below ("a deck holder below its
    carrier-fighter rung builds NO carrier fighters until the rung ... owner may overturn").
  - Change: `has_worthwhile_cv_fighter` accepts `eng_cv_fighter_2` / `eng_cv_fighter_ad_tech_2` (registry,
    generated); the BoB term is gone from `should_{open,maintain}_cv_{fighter,naval_bomber}_line`; the
    `WA_bob_production_flag` ban is gone from `can_be_produced` in both airframe files.
  - Reach: every holder of the British techs that owns a deck, not ENG alone. DERIVED: from the 1937 rung
    ENG's carrier split goes from 100 % naval bombers to 50 / 50, so naval bombers lose half their share.
  - Risk: pre-war volume is not measured. The fighter brake for 5-9 hulls trips only above 810 planes.
  - Supersedes in the entries below: `can_be_produced` as a reader of the BoB flag; "every other
    non-fighter line 0" and `cvnav=0` during the battle; `cvf=60 expected outside the BoB`.
  - NOT covered: `d16c65ef` 1941.7-1942.1, Albacore line open, 9-12 factories requested, 0 active (second
    to last in line priority). An open line does not prove factories.
  - Verification, cold boot: `event wa_airb.4 ENG` on a 1940.8-1940.10 save -> `bob_flag=1`, `cvf=1`,
    `cvnav=1`, land non-fighter lines 0, verdict all 1. Next campaign: ENG carrier lines requested vs
    ACTIVE factories in 1938-39 and 1940.8-1941.6, the model built is the Sea Gladiator (not the Nimrod),
    and `cvair.py` land-parked carrier fighters stay below the deck count.
- **`[tactical-archetype-split]` written 2026-12-20 (owner order: "Ok, corrige le bug").**
  - MEASURED (campaign `0e9c8dc7`, `v1.20.2.1 (2b65)`): GER built **0** `large_bomber*` (strategic),
    yet CAS+bombers outnumbered fighters ~2:1 (`1.88–2.17:1` deployed, `3.3–4.4:1` MILs in
    `1938–1940.8`; `3.97:1` in `1944.9`) because the 3 non-exclusive `tactical_bomber` lines
    (`fast_bomber`, `medium_bomber`, `medium_heavy_bomber`) each received the role's full
    `build_airplane` (`56–85` MILs = 60 % of Air in `1939–1940.8`, `104` MILs in `1944.9`). Once
    capped, the category floor (`id = tactical_bomber`) summed to 7 applied to EACH airframe
    (`7+7+7 = 21` MILs on GER for 42 months `1941.1–1944.6`, `6+6 = 12` on SOV) and leaked 2 MILs
    through `-1000` CANCEL onto closed `medium_bomber_airframe` in `1938.6`.
  - Replaced proposal (P3(g)): 156 proposed *"reducing GER mil % on air. They produce too many
    bombers and not enough fighters it seems. If you look at CAS + all bomber types, it almost
    outnumbers fighters 2:1. By reducing amount of desired large bombers, maybe less mils will be
    required naturally"*. Ours covers it because GER built 0 `large_bomber*`; splitting the 3
    tactical airframes cuts tactical demand to 1/3 (and capped maintenance from 21 to 6 MILs)
    naturally without lowering `GER_air_balance` (GER already dropped to 5.2 % air MILs in `1944.6`).
  - Fix: `WA_AI_PRODUCTION_air_line_tactical_bomber_SPLIT_2` (−50) / `_SPLIT_3` (−67) gated on
    mutually-exclusive `WA_AI_PRODUCTION_should_split_tactical_bomber_need_{2,3}`; 3 generated
    enabling-tech gates (`has_{fast,medium,medium_heavy}_bomber_airframe_tech` in
    `tools/air_tech_registry.json`, mirroring `[strategic-archetype-split]`) guarding
    `wants_{fast,strike,tactical}_bombers` (prevents adopted German trees lacking any
    `medium_heavy_bomber_airframe` enabling tech from splitting a nonexistent airframe; SAF's
    focus-only `saf_tactical_bomber_ad_tech_1` kept under `saf` so it does not pollute British
    branch ownership); moved non-BBA `rom_tactical_bomber_1` (`rom_strike_bomber_equipment_1` =
    `medium_bomber_airframe`) and added BBA `rom_strike_bomber_ad_tech_1` under
    `has_worthwhile_strike_bomber`; extracted `WA_AI_PRODUCTION_should_hold_prewar_heavy_bombers`
    (`ENG_bomber_harris_on_vacation`) and `WA_AI_PRODUCTION_should_veto_allied_air`
    (`ENG_allies_we_dont_want_your_planes`) so vetoed airframes neither retain a floor nor split
    the surviving line; switched the 3 tactical line blocks and their maintenance floors to
    per-archetype `equipment_production_min_factories_archetype` (`1` kept + `1` maintained = `2`
    per airframe → 2/4/6 total); deleted orphaned `should_maintain_tactical_type` /
    `should_deepen_tactical_maintenance`; added `medium_bomber_airframe` / `fast_bomber_airframe`
    −100 to `ENG_allies_we_dont_want_your_planes`; updated `WA_TEST_air_budget.txt` (`tac-split-match-walk`
    + `tactical_arch=0..3` in `floors:`, 7 verdicts). Remaining multi-archetype category floors
    (`strategic_bomber`, `fighter`, `cas`, `heavy_fighter`) and `fighter` split are explicitly deferred.
  - Reviews: `wa-lessons-reviewer` CONCERNS, `wa-architecture-reviewer` CONCERNS, and two
    independent `gpt-6.3-astra` review passes (P1 ROM strike + BBA rung, P1 adopted GER tree
    enabling-tech guard, P1 Harris/Commonwealth shared veto extraction + `_should_` naming, P2 SAF
    branch hygiene, 7-verdict docs & expanded controls) — all applied.
  - Verification owed: (1) boot + check `error.log` clean for `equipment_production_min_factories_archetype`
    on `medium_heavy_bomber_airframe`/`fast_bomber_airframe`/`medium_bomber_airframe`; (2) `event wa_airb.4`
    across 7 controls (all 7 verdicts `1`): 3-line open GER `1940.5` (`tac_split3=1`), 2-line open
    SOV/ENG `1941.6` (`tac_split2=1`), single-line GER post-jet `1945.1` or ROM (`tac_split2=0 tac_split3=0`),
    Harris-vetoed ENG pre-`1940.8` with BoB programme inactive (`bob_flag=0 tac=0 strike=1 tac_split2=0`),
    Commonwealth-vetoed ally in faction with ENG (`fast=0 strike=0 tac=0`), adopted GER BBA tree
    holding zero `medium_heavy_bomber_airframe` enabling tech (`tac=0`), plus capped GER `1942.6`
    (`tactical_arch=3`, `tac_split2=0 tac_split3=0`);
    (3) `imgui` production window on GER `1940.5` (each tactical airframe Need Equipment ≈ 1/3 of
    role `build_airplane`) and on GER `1942.6` at cap (2 MILs per maintained tactical airframe,
    6 total instead of 21).
- **`[strategic-archetype-split]` written 2026-12-04, not committed (owner order: "applique le correctif si un pays veut faire les deux types").**
  - MEASURED (decompiled hoi4.exe 1.20.1.0, `FUN_141c2bd60`): each archetype's Need Equipment = the whole `build_airplane` of its role.
  - MEASURED (owner screenshot): ENG 1943.2 asked 3292 for each strategic airframe, with 97 + 78 factories.
  - Fix: `WA_AI_PRODUCTION_air_line_strategic_bomber_SPLIT` puts −50 on both airframes while `WA_AI_PRODUCTION_should_split_strategic_bomber_need` holds (type funded AND a tech for each airframe, two generated `has_*_airframe_tech` gates).
  - `ENG_allies_we_dont_want_your_planes` now also vetoes `large_heavy_bomber_airframe`: CAN (British tree, junior builder) was building it with the full need.
  - Reviews: architecture CONCERNS. Its main point was the −75 lines in `WA_AI_PRODUCTION_DEFAULT_air.txt`; those belong to a concurrent edit, not this change. The ENG pre-1940.8 stack is moot: ENG's strategic arm opens only after 1941.6 (`should_open_strategic_bomber_line`). Lessons CONCERNS, on CAN: settled by the veto above.
  - Verification owed: imgui production window for ENG and USA once both airframes are buildable. Each row should show half the role's `build_airplane`, and factories should be read twice, ≥ 90 days apart (the factory switch lags).
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build proven through `cddb2f605d`): NOT MET. GER leg MET: `w_fighter_pct` 48/43 and fighter share of air factories 41-50 % on 7 consecutive saves 1940.8-1941.2 (MEASURED production lines). `emit_n` max 29 (GER, frozen) at 1945.4: MET. Strategic share >= 25 % after 1942.1 FAILS: ENG 0 % 1942.1-5 (budget 0), 17 % 1942.6, then 8/7/7/6/5/0/0/6 % over 1944.9-1945.4 (budget 0, park 6 449 at 1944.10 - the cap closes the line); USA 39-79 % to 1945.2, 28 % 1945.3, 12 % 1945.4 (budget 0, park 9 800).
- **Battle of Britain closures + latch cadence SHIPPED 2026-09-17 (owner order: "do both").**
  (1) The programme now also closes the attacker (`medium_fighter_multirole_airframe`) and strike
  bomber (`medium_bomber_airframe`) lines, open AND maintained. MEASURED before: neither carried the
  term, and `should_open_attacker_line` only required the heavy-fighter line closed - so the
  programme, by closing heavy fighters, OPENED the attacker line. The same two were open in the
  pre-budget flag ladder (MEASURED `git show 3859a96302^`), so this is a change, not a restore.
  Still unclosed and unreachable for ENG: plain CAS (`cas_is_weak`), fast bomber
  (`produces_fast_bombers` = GER/JAP), carrier CAS (empty config). (2) The flag moved out of the
  2-day pulse into `WA_AI_PRODUCTION_update_bob_programme` (sole writer), on_weekly under `is_ai`,
  on_monthly instead under `WA_AI_performance_mode`; `should_run_bob_programme` reads the FLAG, so
  the lines flip at the latch cadence, not whenever the live want flips. MEASURED: no mod script
  sets `WA_AI_performance_mode` (console only) - the monthly branch is the owner's ruling, kept.
- Impact (P3(a)/(b)/(e)): readers of the flag = the line gates, `can_be_produced` of
  `cv_small_fighter_airframe` (both airframe files), and `has_lost_its_bomber_bases`, which every
  `needs_british_bases` country (USA) evaluates on ENG's flag - its strategic-bomber and
  heavy-fighter closure (only with the SOV gone) now flips weekly instead of ~2-daily. Intended: it
  is the same programme. Regression risk: on entry ENG's running attacker and strike lines are
  CANCELLED (purge books, next pulse); a human ENG with a stale flag keeps carrier fighters banned
  (pre-existing, latch still `is_ai`-gated as the pulse was).
- Cadence table (P3(f)), DERIVED from the call sites. Normal: t0 the pulse writes a park across
  the bar (the pulse itself lags the real park by MTTH 2 d) → t1 next on_weekly, ≤ 7 d: flag flips,
  line blocks flip same day (ASSUMED daily enable) → t2 next pulse, MTTH 2 d: book edge, purge
  fires → t3 next on_monthly, ≤ 31 d: weights. Worst t0→t2 = 7 d + one pulse. Performance mode:
  pulse = 7 d lockout + MTTH 2 d; t1 on_monthly ≤ 31 d, the reconcile runs right after the latch in
  the same on_monthly, so weights move at t1 BEFORE the book at t2 (harmless: the book drives only
  the purge, the enable already closed the lines). Worst t0→t2 = 31 d + one pulse.
- Schmitt reachability per variant under the lag (lessons "setpoint overlap"): engage under 4500
  (7200 SOV gone), release at 5000 (8000). From ON, release stays reachable - the programme closes
  every other air line, so factories only add fighters. The lag lets the park OVERSHOOT the release
  bar by up to a week (a month) of fighter output, which WIDENS the gap back to the engage bar: the
  pair can flap less often than before, never more. Each flip pair costs at most one attacker +
  one strike purge; a latch pass is weekly, so ≤ ~4 flip pairs a month is the hard bound, and the
  500 / 800 re-engage drop needs real attrition to cross.
- Reviews: `wa-lessons-reviewer` CONCERNS (cadence table, bomber-bases reader, harness run) and
  `wa-architecture-reviewer` CONCERNS (performance-mode branch unset by any script - kept as owner
  ruling and stated in the header; bomber-bases reader in the header; latch agreement term in the
  harness verdict; doc §3/§5/§6), all applied. Checkers: `check_ai_layers` 1 ERROR pre-existing
  (NAME-COLLISION `is_strategic_chromium_exporter`, same on stash), ratchet unchanged;
  `check_constants` 0.
- Verification (BoB): `event wa_airb.3 ENG` on a 1940.7-1940.11 save after France falls: `bob=1`,
  `bob_flag=1`, `bob-latch-agrees=1`, walk `att=0 strike=0` with every other non-fighter line 0,
  verdict all 1. Control: same event on GER -> `bob=0 bob_flag=0`, attacker/strike follow their wants.
- **Maintenance floor SHIPPED 2026-09-09 (owner order: "je veux un filet d'usines minimum en
  permanence, pour continuer a un peu moderniser le parc"; N = 2 / 5, every type).** A line closed
  by its park CAP is no longer treated like one closed by a want: it enters a third state,
  MAINTAINED - archetype factor kept, `equipment_production_min_factories` floor of 2 (5 above
  `tier_large_mils`), `unit_ratio` weight and category factor retired, no `AI_purge_*`. The defect
  it fixes, MEASURED on campaign `2ee8a4ba`: USA 0 fighter factories 1943.12-1945.1, ENG 0 for the
  whole of 1943 - a park at its cap flies the airframe it had when it hit the bar for the rest of
  the campaign, because nothing is produced to replace it. This DELIVERS the maintenance half of
  the proposal recorded below ("80 % reopen or a maintenance weight at cap") and leaves the
  reopen-bar half untouched: it is a FLOOR, not a weight, so the type's share of the air pool is
  still 0 while capped and the fighter-floor arithmetic is unchanged. Secondary gain, DERIVED from
  the same campaign's MEASURED reopenings (ENG 1944.10 at efficiency 9.00 = engine base): the
  engine's production line is never deleted, so a reopening ramps from the efficiency it had.
- Mechanics: `should_open_<line>_line` UNCHANGED (it still drives the purge books, the type gates
  and the monthly weights); new `should_maintain_<line>_line` / `should_keep_<line>_line` (= open
  OR maintained) in a MAINTENANCE section of `WA_AI_PRODUCTION_air.txt`; every `should_build_<x>`
  split into `wants_<x>` + a named `<x>_park_is_below_cap`; the line blocks and every `_CANCEL`
  complement of `WA_AI_PRODUCTION_DEFAULT_air.txt` moved from `should_open_*` to `should_keep_*`;
  16 land maintenance-floor blocks; the purge pulse still writes its book from `should_open_*` (it
  IS the "was open" side of every Schmitt pair) but fires `AI_purge_*` only when no funder line is
  even kept. Reviewer MEASURED the wants/cap split equivalent to the old `should_build_*` for all
  18 arms by AST compare of HEAD against the tree.
- Impact analysis, changed protected behaviours (P3(a)/(e)): (1)
  `should_cancel_land_cas_for_carrier_power` now reads `should_keep_cv_cas_line`, so a carrier
  strike power whose carrier-CAS line is closed BY ITS CAP no longer gets the
  `equipment_production_factor id = cas = -1000` land-CAS denial of `[carrier-needs-config]`. That
  matches the OPEN state, which never carried it - the denial is for a power the archetype never
  gave a carrier CAS line, not for one that filled its decks - but it is a behaviour change and it
  is listed here rather than left to be found. (2) The Schmitt cap pair still reopens at 90 %, but
  a maintained line adds to the very park that must fall to reach the bar, so for a role with low
  attrition the reopen bar is now effectively unreachable and MAINTAINED is an absorbing state.
  Accepted: the floor is the point, and the weight staying at 0 is what the reopen bar guards.
- Carrier roles: the deck-derived `1 + 4` ladder of `WA_AI_PRODUCTION_DEFAULT_cv_plane.txt` stays
  gated on the line being OPEN, and a cap closure hands the role to a separate ONE-factory floor
  behind the same `[equipment-selection]` saturation brake. A first pass ungated the ladder itself
  and `wa-lessons-reviewer` returned CONFLICT on it, correctly: min-factories is need-blind and
  additive (Fix 66 / R43), and for a big fleet the brake bar sits far above the park cap - fighters
  cap 2000 vs bar 3510 at 20-39 hulls (1510 planes of headroom) and vs 5400 at 40+ (3400); naval
  bombers 1800 vs 2340 (540) and vs 3600 (1800). DERIVED at 5 factories that band takes ~8 years to
  cross, i.e. the rest of the campaign with the engine's own deck demand already at zero - the exact
  Fix 66 failure mode. At 1 factory it is +114 planes over three years and no bar is ever reached.
- **Park trajectory, the number instead of the adjective (P3(f))** - full table with its inputs in
  scratchpad `air_maintenance_floor_trajectory.md`. MEASURED `POWERED_FACTORY_SPEED_MIL = 2.5`
  IC/day (`05_defines.lua:192`, `BASE_FACTORY_SPEED_MIL` is 0), so 1 factory = 76 IC/month at 100 %
  efficiency. DERIVED park growth above the cap at the DEEP (5-factory) floor, t+12 / t+36 months,
  no attrition: fighter +190/+570 (+11 % of cap), cas +190/+570 (+19 %), heavy fighter +127/+380
  (+13 %), tactical +109/+326 (+16 %), strategic +67/+202 (+7 %), naval bomber +190/+570 (+38 %),
  **scout +127/+380 (+253 %)**, **transport +217/+652 (+326 %)**; carrier roles at their 1-factory
  floor +38/+114 (+6 %). The six combat roles are a replacement rate. Scout and transport are not:
  their caps are 150 and 200 and neither role takes attrition, so the cap stops binding for the
  rest of the campaign. Shipped as ruled ("tous les types") with the end-state numbers recorded at
  the code site; the one-line exception (drop their two `_large` blocks, transport base 2 -> 1) is
  written out in the scratchpad file and NOT applied.
- ASSUMED and NOT verified: that newly produced planes reach the EXISTING wings rather than sitting
  in the stockpile. If the engine does not refit a wing in place, modernisation only runs at the
  rate of wing turnover and the floor should be retuned or dropped. First thing to read on a save.
- Reviewers: `wa-lessons-reviewer` CONFLICT on the carrier ladder (fixed above, its two other
  required items - the trajectory table and the stale `cv_plane.txt` header - also applied);
  `wa-architecture-reviewer` CONCERNS, all six required items applied (floor total no longer
  re-typed as a literal in the harness, the harness no longer prints a factory expectation it
  cannot honour for the two documented deviations, this impact line, the carrier headroom numbers,
  the dated ruling stripped from the code comment, and the `[air-maintenance]` comment slug renamed
  to `[air-budget]` - this subject owns the work, no new subject opened).
- Checkers green: `check_ai_layers` 0 ERROR (the industry band moved out of the `ai_strategy`
  enable blocks into `should_deepen_<type>_maintenance` to keep LAYER4-RAW-GATE at 0),
  `check_constants` 0, `check_worklist` 0.
- Verification (maintenance floor): `event wa_airb.4 <TAG>` after a COLD boot on a save where a
  park is at its cap (USA or ENG fighters 1943-44 in `2ee8a4ba` are the known cells) must read
  `maintenance-disjoint=1`, `lines: f=0` with `maint: f=1` for that country, and `floors:
  fighter=2` (deep gate armed). In the production tab that country must show a small non-zero
  fighter factory count instead of 0. Harness section G is the new probe; the verdict line now
  carries FIVE values, all of which must read 1 - G1 and G3 restate terms the maintain triggers
  already assert and only catch a deletion, G2 re-derives the role set from the section C walk.
- **Campaign `2ee8a4ba` scored 2026-09-09 (133 saves 1936.2-1947.2, instrumented build, owner
  report HTML).** Decision side PASS: GER 1939-41 `wa_tlm_air_w_fighter_pct` 40/40/40/48/48, floor
  live, `air_emit_n` ≤ 41 on every major. **Factory side FAIL**: from the saves' military_lines
  (MEASURED) GER air factories on fighters 31 % (1939.1), **19 %** (1939.9), 22 % (1940.1), 50 %
  (1940.7), 22 % (1941.1), 31 % (1942.1) against a 40-48 % weight share - the original symptom
  survives on the factory axis. DERIVED: factories per weight point GER = fighter 0.32, cas 0.30,
  tactical 1.6-2.7, heavy 0.4; IC cost explains x1.7-1.8 of it (MEASURED evaluator medians:
  tactical 32-46 IC vs fighter 18-29, strategic x2.4-2.7); the rest is the engine's allocation
  (ASSUMED deficit/loss-driven - USA 1943.1 shows the inverse, tac 0.45 per point). Cap closures
  MEASURED: USA 0 fighter factories 1944.1-1945.1 (park 9214-10100 vs reopen 9000), ENG 0 for
  1943 (park 4827 vs 4500), GER 0 air factories at 1943.1 (13000 planes, bases full - engine pool
  0, ASSUMED). Anomaly: SOV 12000 naval bombers by 1947.2 (0 in 1946.6, war with JAP 1946.3,
  naval book 10 at 1946.7) against `naval_cap` 2000 - ASSUMED the `has_deployed_air_force_size
  size < constant:` form does not read the bar; `event wa_airb.5 SOV` (new cap probe) on the
  1947.2 save is the killing read before any cap retune. USA held 1 carrier fighter until 1943
  (rung `usa_cv_fighter_3`, Q2 "rung wins"). Full tables and five proposals (cost-corrected
  weights f60/cas38/tac24/strat15/nav10/hf10, industry-scaled caps, 80 % reopen or a maintenance
  weight at cap, a 1-factory deck fallback, the cap probe): scratchpad
  `air_campaign_2ee8a4ba.md`. Not closed; owner decisions pending.
- **SOV 12000 naval bombers DIAGNOSED 2026-09-09 - the cap was never the fault.** MEASURED (9
  monthly saves of `2ee8a4ba`): flag `WA_AI_PRODUCTION_AIR_open_naval_bomber` present 1946.6/.7/.8,
  ABSENT 1946.9 on, and `wa_ai_air_budget_naval` 10 -> 0 by 1946.9. A country flag set without
  `days` never expires, so its disappearance IS the `else_if` of `WA_production_strategy_effects.txt:167`
  firing - the Schmitt cap bound at the 2000 bar while the park was between 1000 and 3100.
  **The standing `ASSUMED the has_deployed_air_force_size size < constant: form does not read the bar`
  is REFUTED**; `size <` is a vanilla form (install `common/decisions/GER.txt:13076`) and `constant:`
  in that field was already a validated context. MEASURED cause instead: 287 factories stayed on 5
  `SOV_il_10t_airframe` lines and drained 287/250/194/124/63/3 over five months (89 further 100-plane
  wings), efficiency climbing monotonically 17 % -> 110 % - never cancelled. POSITIVE CONTROL,
  MEASURED: the archetypes that carry a `_CANCEL` block are DELETED from the save within one month of
  the same edge (USA fighters 1943.12->1944.1, 116 factories at 91-97 % -> line absent; ENG 1944.5->1944.6,
  53 -> absent with total air factories unchanged 147->148; ENG reopens 1944.10 at efficiency 9.00 =
  engine base). So the 5-month drain is not engine behaviour. Script line:
  `common/ai_strategy/WA_AI_PRODUCTION_DEFAULT_air.txt:244` - `WA_AI_PRODUCTION_air_line_naval_bomber`
  had no `_CANCEL` twin, so after closure the archetype's net production factor was 0 (SOV leads
  COMINFORM, MEASURED, so the `-100` of `ENG_allies_we_dont_want_your_planes` never applied). FIX
  SHIPPED: one additive block `WA_AI_PRODUCTION_air_line_naval_bomber_CANCEL` (`-1000`
  `equipment_variant_production_factor` on `small_naval_bomber_airframe`, enable = the exact
  complement of the funder). No constant retuned. Only funder MEASURED by grep: the funding block
  itself (`:248`/`:249`) plus the category block (`:327`), both aborting on the same trigger; no
  country file adds `min_factories naval_bomber`. Cadence table for the new cycle - t0 decision flips
  at the cap (engine cadence, ASSUMED daily); t1 next ~2-day pulse, purge book clears AND the CANCEL
  arms, MEASURED bound on the fighter control = line gone within <= 1 month; t2 next monthly pulse,
  naval weight retired; t3 park attrites below the 1800 reopen bar, line reopens at efficiency 9.00
  and climbs the whole curve again. **Flapping at the bar is therefore NOT covered by this fix**, and
  the earlier proposal from the same scoring - "80 % reopen or a maintenance weight at cap" - STANDS
  unrefuted: it addresses the reopen cost, this block addresses the overshoot after closure. Two
  reviewers returned CONCERNS, none CONFLICT; both concerns applied (header no longer claims the purge
  cannot cancel - only that purge-alone did not; no `equipment_production_factor` second lever, the
  category block already withdraws on the same edge). Known-unfixed, same gap, NOT touched:
  `cv_small_naval_bomber_airframe`, `medium_fighter_airframe`, `small_bomber_airframe`,
  `large_bomber_airframe`/`large_heavy_bomber_airframe`, `transport_plane_equipment` carry no `_CANCEL`.
  `documentation/WA_AI_AIR_PRODUCTION.md` sections 2 and 5 corrected (they asserted the purge book
  cancels running lines). Caveat on the control, stated: both control countries are FIGHTERS, which
  have a substitute archetype the land naval bomber lacks. Owner run owed: `event wa_airb.5 SOV` on the
  1947.2 save after a COLD boot - now a confirmation, not the blocking read (expected
  `below-cap(constant)=0 below-2000(literal)=0 above-2000(literal)=1 should_build_naval=0`); a
  disagreement between the constant and literal columns would reopen H1. Full tables: scratchpad
  `sov_naval_bomber_2ee8a4ba.md`.
- State: phases 1-4 committed; harness runs pasted below for GER / ENG / MAL / USA on the
  pre-retune constants. One `event wa_airb.4 USA` on the 50/50 + naval 10 constants (cold boot)
  moves this to TESTED; phase 0b remains optional. Phase 5 (2026-09-09): TLM family
  `WA_TLM_air_*` (standing, v36 - `documentation/WA_TLM_TELEMETRY_SYSTEM.md` §6g), the counter
  `WA_TLM_air_emit_n` written by the 18 emitters, the closing criterion re-stated on it. Boot
  test owed (WA_TLM_core.txt touched: a parse fault there silences every telemetry family).
- Owner order 2026-09-09 ("je veux une refactorisation du système de production aérien pour l'IA
  ... on veut par exemple que la somme des usines allouées sur les chasseurs fasse au moins 40 % du
  total des usines aériennes ... une IA chasseurs + cas doit faire du 60/40"). Intended behaviour:
  every AI's air factories are split between the air TYPES it is allowed and able to build by a
  declared weight per type, renormalised over the OPEN types, with a fighter floor; the archetype
  inside a type is a parity choice; a tech rung the AI should not fund is declared in one registry.
  Full plan (diagnosis, model, phases, decisions): session scratchpad `PLAN_air_production_refactor.md`,
  to be moved to `documentation/WA_AI_AIR_PRODUCTION.md` with phase 3.
- Symptom, MEASURED (script, `common/ai_strategy/World_Ablaze_production_air_strategies.txt`): three
  stacked levers, none normalised - `unit_ratio` (fighter 300 vs cas 80 / heavy_fighter 130 /
  `interceptor` 100 / tactical 80+40+40 / naval 10 / strategic 150), `equipment_production_factor`
  (fighter **25** vs every bomber category **100**), `equipment_variant_production_factor` (55-200 per
  airframe). DERIVED: GER with every line open gets 300/780 = 38 % of wanted planes, then
  38 x 1.25 vs 62 x 2 = **28 % of air factories** - the owner's "20 % chasseurs / 80 % bombardiers".
  MEASURED: the heavy-fighter block writes `unit_ratio id = interceptor` while `medium_fighter_airframe`
  is `allowed_types = { heavy_fighter }` - a ratio on no airframe. MEASURED: lines open on
  `WORLD_ABLAZE_PRODUCTION_*` flags set by a ~2-day event and close by `AI_purge_*` flags read in
  `can_be_produced` (cancels running lines); tanks and navy read triggers in `enable`.
- Engine model, MEASURED (`common/ai_strategy/documentation.info` § UNIT RATIOS / AIR): a land air
  type's share = `unit_ratio / sum(land unit_ratio)` x wanted planes, no base 100; carrier planes a
  separate pool. So integer weights emitted at runtime give exact shares; the model is the armour
  budget (`WA_AI_ARMOR_BUDGET_reconcile`, meta_effect emitters, books + diff).
- Decisions (owner 2026-09-09): Q1 `heavy_fighter` is its own type and the ATTACKER archetype
  belongs to it, not to cas - MEASURED over every `ai_equipment` plane design (evaluator
  `StatModel`, 35 attackers / 37 heavy fighters / 75 CAS): air_attack per IC 1.91 vs 1.90 vs 1.14,
  ground_attack per IC 0.52 vs 0.30 vs 0.69, and every `ai_equipment` file already files attackers
  under `air_heavy_fighter`. Q2 two closures: HARD (archetype not allowed / tech not worthwhile /
  BoB / bases lost) keeps the `can_be_produced` purge; CAP (park saturated) = weight 0 + hysteresis
  (reopen at 90 % of the cap), no purge - conditional on phase 0b. Q3 weights fighter 60 / cas 40 /
  tactical 40 / strategic 40 / naval 20 / heavy_fighter 15, fighter floor 40 %; Q4 fighter
  archetypes at parity; Q5 `air_factory_balance` tag+date blocks stay out of scope (separate subject
  `air-share-windows`); Q6 monthly reconcile.
- Phases: **0** owner console measurements - (a) is `add_ai_strategy unit_ratio` additive per id
  (BLOCKING for phase 3), (b) does weight 0 / `-1000` drain a running line, (c) `imgui show
  ai-strategy` GER 1939 effective ratios; **1** `tools/air_tech_registry.json` +
  `tools/gen/gen_air_tech_gates.py` generating `WA_AI_PRODUCTION_air_tech.txt` (semantic diff empty
  first, then the evaluator reads the registry's exclusions); **2** flags -> `_is_open` triggers,
  values unchanged, heavy-fighter id fixed, `check_ai_layers` debt DOWN; **3** reconcile
  `WA_AI_AIR_BUDGET_reconcile` + constants + lever parity + harness `WA_TEST_air_budget`;
  **4** carrier pool; **5** TLM probe + campaign.
- **Phases 1 + 2 in the working tree 2026-09-09 (uncommitted at the time of writing).** Phase 1:
  `tools/air_tech_registry.json` (127 tree entries, every id verified against `common/technologies/`)
  + `tools/gen/gen_air_tech_gates.py` (`--check` exit 0; the rendered file's has_tech SETS are
  identical to HEAD, 17/17 triggers, MEASURED by set comparison); the evaluator reads
  `exclude.airframes` as forced KEEP_OLD (`registry_excluded` flag; list empty until a model is
  named). Phase 2: `WA_AI_PRODUCTION_should_open_<line>_line` x17 + `should_run_bob_programme` +
  `should_cancel_land_cas_for_carrier_power` (end of `WA_AI_PRODUCTION_air.txt`); new
  `common/ai_strategy/WA_AI_PRODUCTION_DEFAULT_air.txt` (line blocks, values unchanged);
  `World_Ablaze_production_air_strategies.txt` trimmed to the `air_factory_balance` blocks; the
  pulse effect rewritten as purge books (`WA_AI_PRODUCTION_AIR_open_<archetype>` country flags).
  Three deliberate deviations from value-neutral: (a) heavy-fighter ratios move from the DEAD id
  `interceptor` to `heavy_fighter` (min_factories 10 becomes live, same as the mutually exclusive
  attacker line); (b) carrier CAS gets `AI_purge_cv_small_bomber_production` (`plane_airframes.txt`
  cv block) instead of sharing the land flag - closing one no longer cancels the other; (c) a
  fighter-mode switch no longer purges the archetype the country keeps; (d) (architecture review)
  HEAD re-set both land-fighter purge flags on EVERY pulse while no fighter line qualified (the
  `else` of the trio) - the edge purge alone would have left the engine free to run fighter lines
  there, so `small_fighter` / `small_fighter_multirole` now carry a CANCEL block (-1000 while no
  line funds them), the same denial without the cancel-per-pulse; (e) (lessons review, "two
  states of one object") fast / strike / tactical each read ONE purge key now
  (`plane_airframes.txt`: the shared `medium_bomber` / `medium_multirole` second key removed from
  each pair) so a book cancels its own archetype only - HEAD's jet-tactical veto closed fast+strike
  and its purge cancelled the still-open tactical line, and the BoB close of tactical cancelled
  fast+strike. Guard added (lessons "absent variable reads 0"): `should_build_bob_fighters` requires
  `has_variable = WA_AI_PRODUCTION_land_fighter_park`, so a fresh load or a human->AI switch does
  not run the BoB programme (which closes every bomber line) before the first pulse writes the park.
  Cadence, DERIVED for a line that flips between pulses (pulse = MTTH 2 d on `is_ai`, 7 d under
  `WA_AI_delay`; `enable` ASSUMED daily): t0 decision flips closed -> the block disables the same
  day (engine cadence), no purge yet; t1 next pulse (expected 2 d, 7 d in performance mode) -> book
  clears, purge fires, the running line is cancelled; t2 next pulse -> nothing. Open direction: t0
  block enables the same day, the line starts at the engine's own pace; t1 book set, no purge.
  Worst case = a line cancelled up to one pulse late, never early. Out of subject, recorded:
  `WA_AI_stop_air_production` (`WA_AI_misc_effects.txt`) is write-only on HEAD as well - no reader
  in the old flag ladder either (MEASURED `git show HEAD:` grep). Pre-existing, not moved:
  `should_build_bob_fighters` keys on `fall_of_france` / `REN` / `GER` (principle 1 debt, already
  in the trigger file at HEAD). One-shot on a save from a HEAD build
  (DERIVED): orphaned `WORLD_ABLAZE_PRODUCTION_*` flags stay unread; a line that closed between
  builds has no book and gets no purge - it runs to its end or to its CANCEL -1000; from the
  second pulse everything is edge-normal. Gates: `check_ai_layers`
  0 ERROR, ratchet unchanged (the new DEFAULT file reads only `_should_` triggers);
  `check_constants` clean; `check_worklist` clean. Pre-existing, unrelated: pytest
  `test_usa_medium_is_the_canonical_regression` fails on HEAD too.
- Harness: `common/scripted_effects/WA_TEST_air_budget.txt` + `events/wa_test_air_budget.txt`
  (contract v1). `event wa_airb.3 GER` (runs the pulse, then reports), `wa_airb.2` for every AI
  major. Section C re-derives the 17 lines from the wants + retyped bands; VERDICT
  `lines-match-walk=1 books-match-walk=1`.
- **Owner boot + console run 2026-09-09 ("boot start OK"), GER 1940.10.1, cold boot (game.log pasted):**
  ```
  scope : always=1  I-am-ROOT=1  I-am-THIS=1  ROOT-scope-usable=1  control-false=0
  inputs: is_ai=1  mils=454  park(resum)=3624  park(var)=3624  bob_flag=0  own_air_arm=1
  wants : f=1 mr=0 int=0 hf=1 att=1 cas=1 cvcas=0 fast=1 strike=1 tac=1 nav=1 strat=0 scout=1 cvf=0 trn=0 bob=0
  vetoes: jet_fighter=0 jet_tac=0 delayed_strat=0 after_1941_6=0
  lines : int=0 f+mr=0 f=1 mr=0 cas_low=0 cas=1 cvcas=0 hf=1 att=0 fast=1 strike=1 tac=1 nav=1 strat=0 scout=1 cvf=0 trn=0
  walk  : int=0 f+mr=0 f=1 mr=0 cas_low=0 cas=1 cvcas=0 hf=1 att=0 fast=1 strike=1 tac=1 nav=1 strat=0 scout=1 cvf=0 trn=0
  books : int=0 f=1 mr=0 cas=1 cvcas=0 hf=1 att=0 fast=1 strike=1 tac=1 nav=1 strat=0 scout=1 cvf=0 trn=0
  VERDICT German Reich: lines-match-walk=1 (mismatches 0)  books-match-walk=1 (mismatches 0)  purges-armed=0
  ```
  MEASURED: the shipped decisions, the independent walk and the purge books agree on all 17
  lines; the attacker line yields to the open heavy-fighter line as designed; the park variable
  equals its re-sum (the `has_variable` guard was live).
- **Same run, ENG 1940.10.1 (Battle of Britain) and British Malaya (control), game.log pasted:**
  ```
  ENG  inputs: is_ai=1  mils=187  park(resum)=700  park(var)=700  bob_flag=1  own_air_arm=1
       wants : f=1 mr=1 int=0 hf=0 att=0 cas=0 cvcas=0 fast=0 strike=1 tac=1 nav=1 strat=0 scout=0 cvf=0 trn=1 bob=1
       vetoes: jet_fighter=0 jet_tac=0 delayed_strat=1 after_1941_6=0
       lines : int=0 f+mr=1 f=0 mr=0 cas_low=0 cas=0 cvcas=0 hf=0 att=0 fast=0 strike=1 tac=0 nav=0 strat=0 scout=0 cvf=0 trn=0
       walk  : (identical)   books : int=0 f=1 mr=1 cas=0 cvcas=0 hf=0 att=0 fast=0 strike=1 tac=0 nav=0 strat=0 scout=0 cvf=0 trn=0
       VERDICT United Kingdom: lines-match-walk=1 (mismatches 0)  books-match-walk=1 (mismatches 0)  purges-armed=0
  MAL  inputs: is_ai=1  mils=0  park=0/0  bob_flag=0  own_air_arm=0   wants/lines/walk/books: all 0
       VERDICT British Malaya: lines-match-walk=1 (mismatches 0)  books-match-walk=1 (mismatches 0)  purges-armed=0
  ```
  MEASURED: the BoB programme closes tactical, naval and transport while their wants read 1, the
  fighter+multirole line stays open, the fighter book carries both archetypes; the minor with no
  own air arm reads every line 0 (patron control). Observation, pre-existing and out of this
  phase: the strike line is NOT closed by the BoB programme (HEAD's flag ladder never gated fast /
  strike on it either) - ENG keeps a strike-bomber line through the battle; the phase-3 weights
  are where that gets decided. Still owed: USA 1942+ (carrier lines).
- **Phase 0a MEASURED 2026-09-09 (owner console, GER 1940.10, cold boot):** `unit_ratio fighter`
  read 300; `effect WA_TEST_AIRB_probe_ratio_add` (+50) -> 350; `_probe_ratio_sub` (-50) -> back
  to 300 ("sub marche aussi"). `add_ai_strategy unit_ratio` is additive per id in both directions:
  the book-and-diff reconcile is buildable. Phase 0b (drain by -1000) not run yet - Q2(b) stays on
  the purge for cap closures; hysteresis on the reopen bar ships with phase 3 regardless.
- **Phase 3 in the working tree 2026-09-09 (uncommitted).** `WA_AI_AIR_BUDGET_reconcile`
  (`common/scripted_effects/WA_AI_PRODUCTION_air_budget.txt`; monthly after the armour reconcile +
  on_startup): open types from the `should_open_*_line` decisions -> table weights (script constants
  `air_budget`: 60/40/40/40/20/15, fighter floor 40 %) -> diff vs books `WA_AI_AIR_BUDGET_<type>` ->
  `add_ai_strategy unit_ratio ±delta` through meta_effect (the armour emitter form). The 13 static
  land `unit_ratio` lines left `WA_AI_PRODUCTION_DEFAULT_air.txt`; category factors and funded
  archetype factors are at parity 100 (fighter was 25 - the measured 20/80 lever); heavy-fighter
  `min_factories` 10 -> 1. Carrier-pool ratios untouched (phase 4). Hysteresis: every park cap now
  a Schmitt pair (close at cap, reopen at the `_reopen` bar = 90 %, 16 new constants) read through
  the purge books. Doc: `documentation/WA_AI_AIR_PRODUCTION.md`. Harness section E re-derives the
  weights from the walk and compares them to the books (`budget-match-walk`), `event wa_airb.4`
  runs pulse + reconcile first. Gates: `check_constants` clean (all 23 new constants read),
  `check_ai_layers` 0 ERROR ratchet unchanged, `check_worklist` clean. Owner runs owed:
  `wa_airb.4 GER` 1939-41 (expect f=60 cas=40 tac=40 nav=20 hf=15, fighter_share 34 % -> floor
  raises f to 77 -> 40 %), `wa_airb.4 ENG` in the BoB (expect fighter only), USA 1942+. TLM probe
  `wa_tlm_air_*` deferred to phase 5: the books are country variables, already save-visible.
- Reviews on phase 3 (architecture CONCERNS, lessons CONCERNS), all applied: (1) the category
  factor is ONE block per TYPE (`WA_AI_PRODUCTION_air_category_<type>`, enabled by new
  `WA_AI_PRODUCTION_should_fund_<type>_type` decisions that the reconcile reads too) - factors of
  one id SUM across enabled blocks, so per-line factors gave three open tactical lines 300 against
  fighters 100, the skew coming back by another door; (2) the Battle of Britain bar is a Schmitt
  pair the other way round (engages under `bob_fighter_cap_reopen` 4500 / `_sov_gone_reopen`
  7200, releases at the cap, read through `WA_bob_production_flag`); (3) doc §6 carries the
  entry-accumulation bound (6/month/country), the three unpaired decision inputs (patron, mil
  band, jet vetoes) with the t0-t4 walk, and the save fingerprint; (4) `armor-prod-category`
  carries a baseline re-cut line (fighter factor 25 -> 100 raises the air pull vs `armor` 60 -
  stated regression risk, no counter-term chosen: the level 100 is what every bomber line
  already carried); (5) `cv_cas` / `cv_fighter` category factors noted as outside
  `script_enum_equipment_category` (ASSUMED no-op) so phase 4 does not inherit them as a lever;
  (6) comment tells added (additivity gone = log weights differ from `imgui`; purge books written
  by the pulse only; `fighter_floor_pct` < 100).
- **Owner console run 2026-09-09, `event wa_airb.4 ENG`, 1939.9.1, fired twice (game.log pasted):**
  ```
  scope : always=1  I-am-ROOT=1  I-am-THIS=1  ROOT-scope-usable=1  control-false=0
  inputs: is_ai=1  mils=120  park(resum)=200  park(var)=200  bob_flag=0  own_air_arm=1
  lines : int=0 f+mr=1 f=0 mr=0 cas_low=0 cas=0 cvcas=0 hf=0 att=0 fast=0 strike=1 tac=1 nav=1 strat=0 scout=0 cvf=0 trn=1
  budget: expect f=60 cas=0 tac=40 strat=0 nav=20 hf=0 floor=0 fighter_share=50%
  budget: books  f=60 cas=0 tac=40 strat=0 nav=20 hf=0
  VERDICT United Kingdom: lines-match-walk=1 (mismatches 0)  books-match-walk=1 (mismatches 0)  budget-match-walk=1 (mismatches 0)  purges-armed=0
  ```
  MEASURED: three open types (fighter, tactical, naval), books = re-derived weights, floor not
  needed (60/120 = 50 % > 40 %); the second firing reads the same books (idempotent, no
  re-emission).
- **Engine-side MEASURED 2026-09-09 (owner `imgui show ai-strategy`, 1940.10 save, screenshots):**
  GER `unit_ratio`: convoy 15, fighter **77**, cas 40, tactical_bomber 40, naval_bomber 20,
  heavy_fighter 15 - the floor case exactly as derived (others 115 -> 77 -> 40 %). ENG (in the BoB):
  fighter 60, tactical_bomber 40 (the strike line is not BoB-gated), no naval entry (BoB closed it),
  plus the static carrier rows cv_fighter 150 / cv_cas -1000 / cv_naval_bomber 100 from
  `WA_AI_PRODUCTION_DEFAULT_cv_plane.txt`. Phase 3 verified script-side (harness) and engine-side.
  **Phase 4 finding, DERIVED from that ENG row**: the carrier base block puts cv_cas at -1000 for
  every carrier navy while the USA cv_cas line adds +80 -> net -920: the carrier strike power never
  gets a carrier-CAS share. Pre-existing; the carrier reconcile replaces both.
- **Phase 4 in the working tree 2026-09-09 (owner order "pars phase 4").** The carrier pool joins
  the reconcile (section 4, three books `WA_AI_AIR_BUDGET_cv_*`, six emitters): weights
  `cv_weight_fighter 60 / cv_weight_cas 30 / cv_weight_naval_bomber 40`, a type funded while the
  country holds a deck (`WA_AI_PRODUCTION_needs_cv_planes`) AND its line is open
  (`should_fund_cv_<type>_type`; carrier naval bombers ride the naval-bomber line). Removed: the
  static `WA_DEFAULT_production_carrier_planes_base_ratios` block (150 / 100 / -1000) and the
  `cv_cas 80` / `cv_fighter 80` lines of the two carrier line blocks - the -920 net is gone. The
  deck-gated min-factory floors of `cv_plane.txt` are untouched (volume lever, saturation brake).
  Observation, pre-existing, owner ruling `[carrier-needs-config]` kept: a carrier navy outside
  the archetype (ENG) has its cv fighters CANCELLED (-1000 variant factor) yet still gets the
  2 / 5 factory floors - the two levers disagree; not changed here. Harness section F
  (`cv-budget-match-walk`, VERDICT 4 values). Expected on the 1940.10 save: ENG cvf=0 cvcas=0
  cvnav=40 (naval closed by the BoB -> cvnav=0 during the battle); USA 1942+ cvf=60 cvcas=30
  cvnav=40; GER decks=0 -> all 0. **Regression risk stated (principle 3e)**: a carrier navy
  outside the archetype (ENG) loses its cv_fighter POOL share - the static block gave it
  150/250 = 60 % of its deck-sized pool, the archetype-gated type gives 0 - so only the 2/5
  deck-gated floors feed its carrier fighters. Signal on the next scored campaign: ENG
  carrier-fighter wing fill and the `imgui show ai-strategy` cv rows; if ENG decks run empty, the
  fix is the archetype (`WA_AI_CONFIG_is_carrier_navy`), not this emitter. Lessons review
  corrected the wording: this is NOT "unchanged" - MEASURED at HEAD the static block gave ENG
  cv_fighter 150 / cv_naval 100 (60 % fighters); phase 4 gives it 0 / 40 (100 % naval bombers,
  the ENG waste shape of f9321934). **Q8 for the owner**: (a) fund cv_fighter for EVERY deck
  holder whose carrier-fighter tech is worthwhile (weight while `needs_cv_planes` and
  `has_worthwhile_cv_fighter`, archetype keeps only the purge/CANCEL), or (b) keep the archetype
  gate and drop the deck-gated floors so one lever decides, or (c) as shipped (ENG fighters on
  the 2/5 floors alone, ASSUMED a floor builds through the -1000 CANCEL - phase 0b measures it).
  Recommendation: (a) - a deck without fighters is the measured failure, and the archetype was
  written to stop UNASKED carrier lines, not to starve existing decks. Cadence of the deck gate
  (DERIVED, monthly): t0 last deck sunk day 5 -> engine pool 0 at once (deck-sized), stale
  weights move no factory; t1 monthly pulse -> -60/-30/-40 emitted, books 0; t2 new deck ->
  engine pool > 0 at once, split re-emitted at the next monthly pulse (<= 30 d with no split, the
  floors cover it). HEAD's static block was engine-cadence; the lag is new and bounded by one
  pulse. `carrier_planes.txt` header re-derived: the saturation bars now sit at 2-4x the deck
  slots (less braking, conservative). ASSUMED and to close on the USA 1942 `imgui` read: land
  and carrier pools separate (doc-sourced only) - the land `fighter` row must not move when the
  cv rows appear.
- **Q8 = (a), owner 2026-09-09.** `WA_AI_PRODUCTION_should_build_cv_fighters` reads
  `WA_AI_PRODUCTION_needs_cv_planes` (holds a deck) instead of `WA_AI_CONFIG_is_carrier_navy`:
  a deck holder with a worthwhile carrier-fighter rung opens the line, gets the weight, keeps
  the floors, and its `cv_small_fighter` CANCEL / purge follow the same decision - one lever.
  Carrier CAS keeps the carrier-strike-power archetype. `WA_AI_CONFIG_is_carrier_navy` loses its
  only production reader (other readers listed by grep at the time of the change, see commit).
- **Owner console run 2026-09-09, `event wa_airb.4 USA` 1942.11.1 (game.log pasted):** land pool
  PASS - `expect f=77 cas=0 tac=40 strat=40 nav=20 hf=15 floor=1 fighter_share=40%`, books equal,
  `imgui` rows fighter 77 / tactical 40 / strategic 40 / naval 20 / heavy_fighter 15 (cas 0 =
  carrier strike power, no land CAS line: correct). Carrier pool read **0 everywhere** with
  `decks=1` and the cvf / cvcas lines open - both the harness EXPECT (constants x walk) and the
  books. DERIVED cause: the `cv_weight_*` constants read 0 in that session while the land
  `weight_*` (loaded at the earlier boot) read fine, and the harness's new section F was present
  - the shape of a `reload`/`reloadfile` of the effect files without a restart: script constants
  are not re-read by it (lessons: hot reload). MEASURED on disk: the three constants sit inside
  `air_budget`, LF, no BOM, `check_constants` clean. CONFIRMED: `logs/game.log` shows the cold
  boot at 12:44, after the 12:39 run, and `common/script_constants/documentation.md` states
  "reloading the script database is not enough to propagate the constants" (MEASURED, engine doc).
- **Owner console run 2026-09-09 after the cold boot, `event wa_airb.4 USA` 1942.9.7 (pasted):**
  ```
  budget: expect f=77 cas=0 tac=40 strat=40 nav=20 hf=15 floor=1 fighter_share=40%   books equal
  carrier: decks=1  expect cvf=60 cvcas=30 cvnav=40  books cvf=60 cvcas=30 cvnav=40
  VERDICT United States of America: lines-match-walk=1  books-match-walk=1  budget-match-walk=1  cv-budget-match-walk=1  purges-armed=0
  ```
  Phase 4 PASS script-side: the carrier pool is emitted from the deck x line gates; the land
  fighter weight stayed 77 with the cv books present. Owed: the `imgui` read of the USA cv rows
  (cv_fighter 60 / cv_cas 30 / cv_naval_bomber 40, land `fighter` still 77 = the pool-separation
  ASSUMPTION closed engine-side) and one ENG run (Q8a: cvf=60 expected outside the BoB).
- **Q9, owner 2026-09-09 ("pourquoi l'usa veut faire des cv cas ? ... jamais si pas configurée
  explicitement" -> option 2):** `WA_AI_CONFIG_AIRFORCE_is_carrier_strike_power` is now
  `always = no`. MEASURED before: the archetype named the USA (`WA_AI_CONFIG.txt:361`, carried
  by `dcfe18a8` from the old tag-gated `WA_usa_cas_strategy`), and the static `cv_cas -1000` of
  `cv_plane.txt` masked it (net -920), so the config never produced a plane the owner could see;
  phase 4 removed the mask and the config surfaced. Consequences (DERIVED): no AI opens the
  carrier-CAS line or gets a cv_cas weight (CANCEL -1000 stays on everywhere); the USA gets no
  land CAS either (`should_build_cas` needs `cas_is_strong` or no worthwhile multirole - the USA
  has multiroles); the `naval_cap_carrier` 1800 ladder branch is unreachable, the USA reads
  `naval_cap` 2000. The archetype stays declared so naming a nation is a one-line change.
  Expected on re-run: USA `cvcas=0` in wants, lines, books and `carrier:` (cvf=60 cvnav=40).
- **Engine-side MEASURED 2026-09-09 (owner `imgui`, USA 1942, after Q9, screenshot):** `unit_ratio`
  rows convoy 100, fighter 77, tactical_bomber 40, strategic_bomber 40, naval_bomber 20,
  cv_fighter 60, cv_naval_bomber 40, heavy_fighter 15 - no cv_cas row (Q9 live), the land rows
  unchanged next to the cv rows. Phase 4 verified engine-side; land/carrier pooling inside the
  engine stays doc-sourced (the rows are separate entries, what the engine sums is not visible).
- **Owner screenshot 2026-09-09, ENG 1936 production lines (MEASURED): Hawker Nimrod 1/7,
  Fairey Swordfish 1/7, Gloster Gauntlet 2/9.** The 7 is the carrier FLOOR pair of
  `cv_plane.txt` (base 2 + carrier-major 5, additive, ENG > 3 hulls), and the Nimrod ran while
  its line was CLOSED (`eng_cv_fighter_3` rung not held: the floor forced a model the AI judged
  not worth a factory - the floor-vs-CANCEL contradiction recorded at phase 4). Change: the four
  floor gates (`WA_AI_PRODUCTION_carrier_planes_floor_* / _major_*`) now require the role's
  funded-type decision (deck x line open x tech x cap). Reviews (architecture CONFLICT on
  comments/doc, lessons CONCERNS) applied: (1) the carrier-fighter line block's own
  `min_factories 1` is gone, so the floors of `cv_plane.txt` are the whole floor - base 1 per
  role, carrier-MAJOR +6 (7) and the major bar moves from > 3 to > 9 hulls: both measured
  big-fleet cells (9be92c89 USA 35 hulls on 5, f9321934 USA 47 hulls on 8) ran EXACTLY on the
  old floor sum, so that sum is kept for fleets and denied to a 1936 navy with six decks;
  whether the engine's deck demand carries a fleet ABOVE the floor is ASSUMED (both cells read
  requested = floor) - killing read: a many-deck USA save with unfilled wings, requested vs
  floor sum on the production screen; (2) carrier naval bombers get their OWN want and line
  (`should_build_cv_naval_bombers` = deck x naval rung x `naval_cap_carrier` pair on the carrier
  archetype; `should_open_cv_naval_bomber_line` = not BoB) and their own purge key - the land
  naval line's `is_maritime_air_power` / oceanic-enemy / coast terms no longer govern a deck
  (a USA at peace had no carrier naval-bomber floor under the previous wiring);
  `AI_purge_small_naval_bomber_production` is the new LAND key (`plane_airframes.txt` land
  block), the cv key stays on the cv block; (3) Q2 decided: a deck holder below its carrier-
  fighter rung builds NO carrier fighters until the rung - the `[rung-1940]` ruling wins over a
  1-factory fallback (recorded, owner may overturn); (4) the harness `carrier:` line prints the
  four floor gates, the walk carries `cvnav` as its own line, VERDICT still 4 values; (5) doc
  §4: floor requests through the -1000 CANCEL is now MEASURED (the ENG screenshot), not ASSUMED.
  Signal: USA carrier-fighter wing fill on the next scored campaign (`cvair.py`). Expected on the
  ENG 1936 save after a cold boot: Nimrod 0 factories requested, Swordfish 1.
- **Owner retune 2026-09-09:** (a) carrier split 50 / 50 (`cv_weight_fighter 50`,
  `cv_weight_naval_bomber 50`) - "la composition IA des porte-avions", the cv unit_ratio also sets
  the AI's deck composition (`cv_plane.txt` header); (b) `weight_naval` 20 -> 10, land naval
  bombers halved. New expectations (DERIVED): GER 1940.10 others 105 -> f=70 (floor), nav=10;
  USA 1942 f=70 nav=10 cvf=50 cvnav=50; ENG 1939.9 f=60 tac=40 nav=10 (share 55 %). Constants
  changed = cold restart before the re-run.
- Phase 0 console procedure (owner, any 1939 save, observer tag): (a) `tag GER`, `imgui show
  ai-strategy`, note the `unit_ratio fighter` row; `effect add_ai_strategy = { type = unit_ratio
  id = fighter value = 50 }`; re-read; `effect add_ai_strategy = { type = unit_ratio id = fighter
  value = -50 }`; re-read - additive means the row returns to its first value (BLOCKING for phase 3).
  (b) on a GER save with a running tactical line: `effect add_ai_strategy = { type =
  equipment_variant_production_factor id = medium_heavy_bomber_airframe value = -1000 }`, `tag
  BHU` back (GER returns to AI), run 3-4 weeks, read the production screen: does the line lose its
  factories (drain) or is it untouched (then the purge stays for cap closures too). (c) `tag GER`
  1939.9, `imgui show ai-strategy`: paste every `unit_ratio` / `equipment_production_factor` /
  `air_factory_balance` row - the MEASURED baseline the phase-3 weights are calibrated against.
- Verification (campaign): `tlm <TAG>` -> `wa_tlm_air_w_fighter_pct` (the decision, exact),
  `wa_tlm_air_park_fighter` / `_park_bomber` (the effect, 6-month window), `wa_tlm_air_emit_n`
  (entry accumulation), `wa_tlm_air_types_open`; second signal `wa_ai_air_budget_<type>` (books)
  and the purge books `wa_ai_production_air_open_<archetype>` (a line whose block should be armed
  with no such flag = the pulse is not running). The share of air FACTORIES per type is read from
  the save's production lines by the analysis script (script cannot read it); it must match
  `w_fighter_pct` within the engine's own allocation noise.
- Closed when: on one scored campaign, GER 1939-1941 `wa_tlm_air_w_fighter_pct` in [40, 60] AND
  its fighter share of air factories (production lines) within [40 %, 60 %] on 3 consecutive
  monthly saves; USA and ENG strategic share >= 25 % after 1942.1; `wa_tlm_air_emit_n` < 200 on
  every country at the last save; `check_ai_layers` baseline lower than before phase 2 (DONE:
  306 -> 305).

### pc-lost-state-purge — PARKED (2026-09-09)
- Parked 2026-09-09 on the owner's order (admission of `air-budget`, WIP limit: 8 under OPEN for 4); move it back to OPEN in one line when its owed item lands. State at parking: TESTED 2026-09-08 (owner console run pasted); the only item owed is the campaign probe (`wa_tlm_pc_lost_n` > 0 on a side-switch) - nothing to do in a session until a scored campaign is read.
- Owner order 2026-09-08 ("corrige la purge"), from the ITA side-switch audit (campaign `6fcbbe0d`,
  1943.9 vs 1944.1). Intended behaviour: when a state changes hands to a party the old controller may
  not build through (not itself, not faction, not subject either way, not in its
  `WA_AI_PC_construction_permissions`), the old controller's priority-construction projects in that
  state are cancelled at once and counted in `wa_tlm_pc_lost_n`.
- Symptom, MEASURED: `wa_tlm_pc_lost_n = 0` on every country (all 66 tags) at 1944.1 after four
  years of war - the purge never fired for anyone. ITA keeps 5 non-rail projects (naval_base +
  3 supply_line in Libya 448/449/450, lost ITA -> FRA between 1943.6 and 1943.8; inf_resource in
  Veneto 160, RIT-held) at 0 factories, stall 10-13 wk, `active_nonrail = 5` = the `< 5` admission
  gate, so ITA admits no non-rail project. The state-side arrays ARE populated
  (`wa_ai_pc_projects_in_state_of_ita^0 = 13` on 448): the data was there, the read was wrong.
- Cause, DERIVED from the hook's own measured comment: in `on_state_control_changed`
  (`common/on_actions/WA_AI_misc_on_actions.txt`) the purge read
  `WA_AI_PC_projects_in_state_of_@FROM` and the permission tests `FROM = { ... }` INSIDE the
  `FROM.FROM = { }` state block, where FROM re-binds to the state (recorded 30 lines above for
  `sq_ctrl_reset_n`, local run BHU_1941_11_18_12). Array keyed by the state = empty = no cancel.
  Rival not killed: the hook itself never fires (ASSUMED engine; `sq_ctrl_reset_n` is 0 everywhere
  too, but it only counts a live TTL flag, so it does not discriminate). The console test below is
  what separates the two.
- Change (working tree, NOT committed): (1) the old controller is captured at the effect root
  (`set_temp_variable = { _pc_lost_old_ctrl_ = FROM }`) and every read goes through
  `@var:_pc_lost_old_ctrl_` / `var:_pc_lost_old_ctrl_ = { }`; the permission OR runs in the old
  controller's scope (`ROOT` = new controller never re-binds; reverse subject test is
  `ROOT = { is_subject_of = PREV }`); the cancel runs in the old controller's country scope.
  (2) `WA_AI_PC_end_project_by_id` (`WA_AI_CONSTRUCTION_PRIORITY_core.txt`) removes the state-side
  entry from `..._of_@PREV` instead of `..._of_@ROOT`: under this on_action ROOT is the NEW controller,
  so `@ROOT` would strip the new controller's same-numbered slot and leave the loser's entry behind;
  every other caller runs in the builder's scope where PREV == ROOT; the add site in
  `WA_AI_PC_start_project` uses the same `@PREV` accessor so the pair cannot desync. `@var:` in a
  `for_each_loop array =` / `check_variable ^num` is ASSUMED (proven in this repo for
  set_temp_variable and clear_variable only); `@PREV` is proven (AIFC / LANDING flags).
  (3) Resumed saves: state-side arrays already carry ids from the years the purge was dead (ITA on
  Libya today), and slot ids are recycled, so a stale entry could cancel a live project elsewhere.
  The purge therefore drops any entry whose slot `WA_AI_PC_target_state` is not this state and never
  cancels through it (idempotent clean-up at the only read site; no load-time migration). Architecture
  review CONFLICT (ROOT-keyed removal, silent regression, comment date) -> all three applied. Lessons
  review CONFLICT (same ROOT defect; `WA_AI_PC_construction_permissions` has NO writer - noted at the
  site, term kept; `PC CANCELLED` log printed `[Root.GetName]` = the conqueror -> now `[This.GetName]`;
  `WA_AI_PC_cancel_projects` header now says THIS = builder) -> all applied.
- Impact: callers of `WA_AI_PC_end_project_by_id` - core (6), this on_action (2), WA_TEST_railway (3)
  - all in builder scope. Readers of `projects_in_state_of_`: `WA_AI_PC_has_same_type_project_here`,
  the thair strategy, WA_TEST_railway 014. Tag-free, date-free: historical and ahistorical identical.
  Regression risk, STATED: a purge that now actually fires cancels paid-for projects in a state lost
  to an enemy - the intended behaviour since 2026-01-29, never exercised; the [rail-admission-churn]
  keep-paid rule does not apply here (same as before). Civil-war splits (Veneto -> RIT) may never
  reach this hook (ASSUMED engine) - out of scope, would need a periodic re-validation sweep.
- Console run 1, MEASURED (`pc_purge_test.hoi4`, 1944.1.3, Tripoli 448 ITA -> GER): hook FIRED,
  `@var:` array iteration and the `var:` effect scope WORK (the state-side entry `_of_ita^0 = 13` was
  removed), but nothing was cancelled (`pc_lost_n = 0`, project 13 still queued). The first-cut stale
  guard classified the live project as stale: it compared the state's `THIS.id` (engine-encoded) with
  the stored plain `WA_AI_PC_target_state` inside a `var:` block used as a TRIGGER scope - two rivals,
  one measurement, both removed: the classification now runs as EFFECTS in the old controller's scope
  (a state flag `WA_AI_PC_lost_here` set/cleared on the lost state, read by a scope walk through
  `var:WA_AI_PC_target_state^id`) and feeds two plain temps the `if` reads. That save's 448 bookkeeping
  is desynced by the run (entry gone, project kept) - re-test from a fresh load of `1944.1_Jan.hoi4`.
- Harness (contract v1, owner order "des effets pour pas que je fasse tout en console"):
  `common/scripted_effects/WA_TEST_pc_lost_purge.txt` + `events/wa_test_pc_lost_purge.txt`. From
  any tag on a FRESH load of `1944.1_Jan.hoi4`: `event wa_pclost.9 ITA` runs report, leg A (448
  Tripoli -> ITA -> an enemy, expect cancel), leg B (450 Benghasi -> ITA -> a faction member, expect
  nothing), leg C (160 Veneto -> ITA -> an enemy, expect cancel), report; each leg prints
  `expect cancelled=N` beside the three measured deltas and a `VERDICT: PASS|FAIL`. The legs use
  `set_state_controller`, so they also answer whether that effect reaches `on_state_control_changed`
  (ASSUMED yes; the console `setcontroller` run above proved the hook fires for that path).
- Harness run 1, MEASURED (2026-09-08 19:10, `1944.1_Jan.hoi4`, `event wa_pclost.9 ITA` from BHU):
  scope line 1 1 1 1 0 on all five blocks; report correct (13 queued, 5 of them on ground ITA does
  not control); legs A/C FAIL, B PASS - but every "after step 1" row still read the OLD controller
  (Tripoli: United Kingdom), so the fixture never changed hands and the purge was never exercised.
  Cause, MEASURED in the engine doc (`effects_documentation.md`): `set_state_controller` is the
  COUNTRY-scope form taking a state; inside a state block the effect is `set_state_controller_to`.
  Harness fixed (`set_state_controller_to = ROOT` / `= PREV` from the partner's scope, both vanilla
  forms). Verdicts of run 1 are void for the purge.
- Harness run 2, MEASURED (owner, 2026-09-08 19:26, cold-restarted game, fresh `1944.1_Jan.hoi4`,
  `event wa_pclost.9 ITA` from BHU): scope `1 1 1 1 0` on all five blocks, and all three legs PASS.
  Leg A (448 Tripoli -> ITA -> GER, enemy): queue 13->12, active_nonrail 5->4, pc_lost_n 0->1,
  `projects_in_state_of_ITA^num` 1->0. Leg B (450 Benghasi -> ITA -> USA, faction member): queue
  12->12, pc_lost_n 1->1, array stays 2 (nothing cancelled). Leg C (160 Veneto -> ITA -> GER):
  queue 12->11, active_nonrail 4->3, pc_lost_n 1->2, array 1->0. So the purge fires, cancels only
  the enemy-lost projects, counts them, cleans the builder's state array, and leaves a faction
  transfer intact; `set_state_controller_to` reaches `on_state_control_changed` (the ASSUMED rung
  6 boundary is now MEASURED closed for this path). The `@var:` array iteration and both `var:`
  scopes work in-engine.
- Runs 19:17 and 19:21 were VOID (`I-am-ROOT=0`, all country-valued triggers false while name
  interpolation and `ROOT = { always = yes }` read true) - the console hot-reload poison. Discriminated
  by the cold restart at 19:26 reading `1 1 1 1 0` from the byte-identical file: it is the reload, not
  the harness. Durable rule -> [[hot-reload-poisons-country-triggers]] (lessons log).
- NOT committed: the working-tree diff (on_action classification, `@PREV` add-site, harness files) is
  not committed by me; the first-cut edits were swept into `054a4a87e4` (see [[concurrent-sessions-sweep-edits]]).
  Commit the remainder as one change before closing.
- Verification (campaign): `wa_tlm_pc_lost_n > 0` on at least one country that lost ground to an
  enemy (positive control), and no `pc` row whose state is controlled by an enemy for more than one
  save (`savegame.py pc TAG --limit 0` joined with `control`).
- Closed when: the remainder is committed and one campaign shows the two verification lines.

### research-rush — PARKED (2026-09-09)
- Parked 2026-09-09 on the owner's order (admission of `air-budget`, WIP limit: 8 under OPEN for 4); move it back to OPEN in one line when its owed item lands. State at parking: TESTED 2026-09-08 (owner console run pasted); the only item owed is the campaign probe - nothing to do in a session until a scored campaign is read.
- **Owner console run 2026-09-08 18:13, save `1937.4_Apr.hoi4`, ENG** (game.log, pasted):
  ```
  Q7    : WA_rb_uses_cat_transport=0 ahead2=0   uses_industry=0   uses_cat_light_armor=0   uses_t_eng_fighter_multirole_ad_tech_1=0
  GATE  : transport OR1=1 veto=1   hampden OR1=1 veto=1
  wa_rb.2 granted WA_TEST_rb_bonus (cat_transport, 0.5, uses 1)
  Q7    : WA_rb_uses_cat_transport=1 ahead2=0   uses_industry=0   uses_cat_light_armor=0   uses_t_eng_fighter_multirole_ad_tech_1=0
  GATE  : transport OR1=0 veto=0   hampden OR1=1 veto=1
  ```
  Then the game ran to 1938.6.20 (`test_research_3.hoi4`): Bristol Bombay `level=1 date="1938.1.4.1"`
  (normal completion, no slot entry), the test record a spent shell (no `uses`, no `claim`), and
  `var ENG "^wa_rb_"` = only `wa_rb_uses_t_eng_destroyer_7=1` (ENG_the_admiralty granted 1937.5,
  tech not yet researched) - `wa_rb_uses_cat_transport` consumed and cleared by the
  `on_research_complete` chain. MEASURED. Boot 18:07: 0 parser errors on technologies / grant files
  (the harness's own `clear_temp_variable` lines were the only errors, removed); 18:08-18:59: no
  runtime error naming the ledger's constructs.
- Verification (1) DONE above; (2) DONE (boot); (3) campaign probe pending.
- Owner order 2026-09-08 ("tous les bonus, compteur d'usages, plancher 1 an ... 2 ans pour les ahead
  of time de 2 ans"). Intended behaviour: an AI may start a tech one year before `start_year` while a
  research bonus use is available for it (any of its categories, or the tech itself), two years when
  that bonus carries `ahead_reduction >= 2`; without a bonus the generated date gate is unchanged.
- Symptom (MEASURED, campaign `6fcbbe0d` + owner observe run): on build `b829393945` ENG started
  four 1938 techs in August 1936 with no bonus on them - the `has_tech_bonus` exemption shipped that
  day was inverted. Console harness `wa_rb.1` (6 runs, ENG/LUX, 1936.8/1937.4): `technology =` form
  never depends on the tech; `category =` form stays true on spent records the engine never deletes
  (20-save trace). No usable engine trigger -> script-side ledger.
- Change (`documentation/WA_RESEARCH_RUSH.md`): `tools/gen/gen_research_bonus_tracking.py` writes
  `WA_rb_uses_<key>` / `WA_rb_ahead2_<key>` counters after every `add_tech_bonus` (1 610 blocks, 83
  files) and an `on_research_complete` consume chain in every tech (4 357); the 4 203 generated
  `ai_will_do` date gates read the counters (`add_research_bonus_exemption.py` migrated them, the
  ai_will_do generators emit the same shape). Residual, by construction: a tech of the category
  already running at grant time completes first and decrements in the bonus's place - closes early,
  never late (no research-START hook exists in the engine).
- Verification: (1) owner console, save 1937.4 of `6fcbbe0d`: `tag ENG`, `event wa_rb.1` (Q7 counters
  absent, GATE Bombay veto 1), `event wa_rb.2` (grants cat_transport: Q7 `uses_cat_transport = 1`,
  GATE Bombay veto 0), then a NORMAL completion of a cat_transport tech brings the counter to 0
  (`research all` does not fire on_research_complete the normal way - RUN 6). Paste here.
  (2) Boot log: 0 parser errors on `common/technologies/*` and the 83 grant files (F9).
  (3) Campaign: `savegame.py var ENG "^wa_rb_" <saves>` never monotone-growing; a major with a
  2-year ahead focus (GER `GER_synthetic_breakthroughs`, ITA `ITA_mare_nostrum`) has the covered
  `start_year+2` tech in progress within a year.
- Closed when: (1) pasted with the counter returning to 0, (2) clean, (3) observed on one campaign.

### ger-labour-law — OPEN (2026-09-09)
- 2026-12-23 · `64f1aa8d` · **NOT CHECKED** — **MEASURED** The [optimization sample](scratchpad/optimization-live-64f1aa8d.md) has gaps between months and ends before the final law check.
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build proven through `cddb2f605d`): law leg MET: GER on `mandatory_army_service` from 1936.9 to its last live save 1945.1, 0 changes, never `factory_conscription` (MEASURED `ideas GER` x111). Trade pricing: MIL / free pool 612 / 1.33 M (1942.6), 698 / 518 k (1943.1), 751 / 1.03 M (1944.1); the `1ac7e4ea` baseline is unrecoverable (saves overwritten) - NOT CHECKED. Closes on the owner's ruling on the trade.
- Owner order 2026-09-09 ("testons de garder l'allemagne 100% en mandatory army service").
  Intended behaviour: the German AI holds `mandatory_army_service` in the `ministry_of_labour`
  slot for the whole game and never swaps to `factory_conscription`.
- Symptom: none - this is an owner-ordered experiment, not a measured defect.
- Previous behaviour, MEASURED (`common/ideas/zzz_ministries.txt`, both `ai_will_do` blocks of the
  slot): the two laws carried mirrored GER weights around a hard-coded `1942.2.1` - before it
  mandatory x200 / factory x0, after it the reverse, with the pre-1942 weights restored whenever
  GER took `surrender_progress` against SOV or reached `scraping_the_barrel`. So GER swapped to
  factory conscription on 1942.2.1 and could swap back later.
- Change: both GER modifier pairs replaced by one unconditional weight each - `factor = 200 / tag = GER`
  in `mandatory_army_service`, `factor = 0 / tag = GER` in `factory_conscription`. The date literal,
  the surrender/scraping clauses and the `NOT = { has_completed_focus = GER_prepare_the_opposition }`
  term disappear with them. No other tag touched. DERIVED: the slot's two other laws already read 0
  for GER (`offer_better_wages` `factor = 0`; `incentivise_employability_oppertunities` x0 on
  `is_major = yes`), so mandatory is the only positive weight GER can see.
- Regression risk, DERIVED: GER loses the +0.30 `industrial_capacity_factory` of factory conscription
  from 1942.2 on and keeps +0.10 `conscription_factor` / -0.20 `training_time_factor` instead - a
  deliberate trade, expected to show as lower late-war German equipment output and a larger manpower
  pool. ASSUMED: the human player is unaffected (this is an `ai_will_do` weight, the law stays
  selectable and its `available` block is untouched).
- No harness owed: `ai_will_do` weights in an idea file, no `WA_AI_*` scripted effect, no on_action.
- Verification (campaign): the report law-change table shows GER on `Mandatory Army Service` at every
  monthly save from the first labour-law pick to the end of the run, and no `-> Factory Conscription`
  row for GER; German military-factory output and manpower pool compared with `1ac7e4ea` to price the
  trade.
- Closed when: one campaign shows zero GER labour-law changes after its first pick, and the owner
  rules on the output-versus-manpower trade the run measures.

### repeatable-pp-decisions — OPEN (2026-09-08)
- 2026-12-23 · `64f1aa8d` · **NOT CHECKED** — **DERIVED** The [optimization sample](scratchpad/optimization-live-64f1aa8d.md) identifies cooldowns. Those records do not establish political power at purchase.
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build proven through `cddb2f605d`): literal criterion NOT MET, probe unfit. 201 APPLY-list takings detected (217 decisions, `decision_status` counter rises, 47 tags): 120 read PP < 350 at the save BEFORE, median 343 - a monthly save cannot show PP at the taking instant (SOV_Workers_* x17 all at 285-343 = fill-to-350-and-spend, consistent with the gate). 5 strong cases with PP < 200 a month before (HOL `attract_east_indies_oil` 7.6, UKO `infrastructure_building_slot` 170, DOM `SA_investment_319` 183, BRA `economy_integrate_state` x2 166) - DERIVED. `1ac7e4ea` timing leg NOT CHECKED (saves gone). Needs a save-visible PP-at-taking stamp to be scoreable.
- Owner order 2026-09-08 ("certaines pays IA ont des décisions répétables qui coutent des PP ... ces
  décisions empêchent les IAs de faire les choses importantes"). Intended behaviour: an AI spends PP on
  a REPEATABLE PP-cost decision only when PP piles up with nothing better to buy; one-off choices
  (laws, advisors) get the PP first.
- Symptom: the owner's playthrough observation; "repeatables win by repetition" is ASSUMED, not
  measured from decision counters (the last ENG "buys nothing" case had a scripted-sink cause -
  lessons log - so a campaign law/advisor timing read is the probe, below).
- Inventory, MEASURED (`common/decisions/*.txt`, parser over every decision): 764 decisions are
  repeatable (`days_re_enable`, `days_remove`, or `fire_only_once = no`) and cost PP; most carry
  `ai_will_do factor = 1..800` with no PP term, so they re-enter the AI's daily decision pick every
  cooldown. Engine arbitration between decisions, laws and advisors is a black box.
- Change: `WA_AI_DECISIONS_has_spare_pp` (OBSERVATION, `common/scripted_triggers/WA_AI_DECISIONS_triggers.txt`)
  = native `has_political_power > constant:wa_ai_decisions.pp.spare_floor` (= 350,
  `common/script_constants/wa_ai_decisions.txt`), wrapped by the DECISION trigger
  `WA_AI_DECISIONS_can_spend_on_repeatable` that every gate names. Loud side chosen (lessons review):
  a `constant:` inside a native numeric trigger is ASSUMED to work (same family as the validated
  `num_of_civilian_factories` / `surrender_progress` rows, NOT itself in the 2026-08-16 probe list);
  if it does not resolve it reads 0, the trigger is always TRUE and the brake never trips = today's
  behaviour - never "216 decisions blocked forever", which a `check_variable` on `political_power`
  (never read as a variable anywhere in this repo) would have risked.
  218 decisions in 34 files (the owner's 3 + 215 added by classification) get
  `modifier = { factor = 0  NOT = { WA_AI_DECISIONS_can_spend_on_repeatable = yes } }` placed LAST
  in `ai_will_do` (a later `add` would revive a 0); 20 of them had no `ai_will_do` and got
  `factor = 1` + the gate (ASSUMED = engine default weight). Owner exclusion applied: decisions
  blocked at a maximum threshold (74 CAPPED) are untouched. Also untouched, by classification: 349
  CRITICAL (war-support / stability recovery, propaganda, reserves, wargoals and claims, prospecting,
  civil-war and coup races, aid to and from exile governments incl. `weapons_for_the_resistance`,
  economy-fatigue relief), 4 PP-generating buffs (`*_political_favours`, `*_special_orders`), 50
  already carrying a PP term. Full table (764 rows, per-verdict): scratchpad
  `repeatable_pp_decisions_classification.md` (session 2026-09-08). Lessons review CONFLICT ->
  resolved (native trigger, exile decision ungated, this symptom line); architecture review CONCERNS
  -> all applied (layer wrapper, comment form, counts).
- Regression risk, DERIVED: a country that never reaches 350 PP (small AI at war, PP-negative ideas)
  never takes a gated decision again - for the APPLY set that is the intended trade (buffs, flavour,
  South-American investments); the CRITICAL set was kept out for exactly this reason.
- Owed before commit (owner): a game boot with 0 errors on the 34 decision files + the two new files
  (`error.log`), and one console read on a 350+ PP country - `WA_AI_DECISIONS_can_spend_on_repeatable`
  TRUE there and FALSE on a country under 350 (the FALSE control is what proves the constant resolved).
  No `WA_TEST_*` harness: one-line trigger, no on_action caller.
- Verification (campaign): no AI takes an APPLY-listed decision (timed ideas / cooldown flags such as
  `ENG_labour_inspire_the_workforce`, `SOV_Workers_*`, `SOUTH_AMERICA_investment_*`) at a save where
  its `political_power` reads below 350; AI law/advisor timing on the report's law-change table is not
  later than the reference campaign `1ac7e4ea`.
- Closed when: one campaign shows zero APPLY-listed decision taken by an AI below the floor, and no
  law/advisor delay versus `1ac7e4ea`.

### sov-conscription-oscillation — SHIPPED-UNTESTED (2026-09-08)
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build proven through `cddb2f605d`): NOT MET. SOV leg MET: `limited_conscription` 1936.2-1941.6, never `volunteer_only` before its first war (MEASURED x111). Fails: SOV went extensive in the Barbarossa month with pool 2.12 M vs floor 413.5 k (`wa_ai_law_pool_floor`); 18 of 25 major law changes happen with the previous pool above the floor (e.g. GER 1944.5 515 k vs 366 k, ENG 1940.2 563 k vs 250 k); 71 peacetime `-> volunteer_only` after 1943.1 across 19 minors (VEN 7, AFG 6, FRV 6, BOL 5 ...), a limited<->volunteer cycle at stability ~0.8, not diagnosed (DERIVED from the rebuilt report, scratchpad `lawrows.pkl`).
- Owner order 2026-09-08 ("corrige le", on the law-change table of the campaign HTML report).
  Intended behaviour: the AI conscription ladder only climbs; `volunteer_only` is the step out of
  `disarmed_nation`, never a peacetime demotion.
- Symptom, MEASURED (saves `1936.2`-`1939.5` of the report campaign, SOV country block, one
  `mobilization_laws` idea per save): `limited_conscription` 1936.3 -> `volunteer_only` 1936.4-5 ->
  `limited` 1936.6-8 -> `volunteer` 1936.9 -> ... a ~2-month cycle at peace, all of 1936-1939.
  The report reads the save correctly; the mod oscillates.
- Cause, DERIVED: `WA_AI_upgrade_conscription_law` (`WA_AI_law_effects.txt:75`) gates on the
  one-step-up `WA_AI_can_upgrade_manpower_law` but its if-chain tests `WA_AI_can_take_volunteer_only`
  FIRST regardless of the current law. That trigger accepted `OR { disarmed_nation, has_war = no }` +
  `has_manpower > 750000`, so at peace a country whose gate passed was demoted. Non-SOV: gate
  (`can_take_extensive`, `has_manpower < 500000`) and demotion (`> 750000`) exclude each other on
  the limited rung, so the demotion was dead code; SOV bypasses the band via `original_tag = SOV`
  (`:988`, `:1114`), so it demoted and re-promoted every mobilisation cycle (`conscription_ratio >= 0.99`).
- Change: `WA_AI_can_take_volunteer_only` (`WA_AI_LAW_triggers.txt`) requires `has_idea = disarmed_nation`;
  the `has_war = no` branch is removed. 3 lines, no new tag/date/number. Lessons review CLEAR
  (no lesson records the peacetime demotion as a regulator; the non-AI fallbacks to `volunteer_only`
  - stability collapse `_stability_war_support.txt:457`, exiled government `100_wa_on_actions.txt:3336` -
  are untouched). Architecture review CONCERNS all applied (comment rewritten to the protects /
  assumes / how-to-tell form). Regression risk, DERIVED: non-SOV never reached the removed branch;
  SOV's new steady state is `extensive_conscription` at peace (service_by_requirement needs war) -
  ASSUMED acceptable. Pre-existing debt named, not fixed: tags in this non-CONFIG trigger file
  (`original_tag = SOV` `:988/:1114`, `tag = SOV/FRA` `:1119`, USA/ENG `:896/:905`, HUN/IRE
  `:962/:1135`). No harness: 4-line trigger change, no `WA_TEST_*` owed by the rule.
- **Change 2 (2026-09-08, owner order on the HUN / SOV law tables: "l'ia devrait changer de loi si son
  manpower restant est en dessous de soit 250k hommes, soit 10% des effectifs théoriques de l'armée";
  ruling `max`).** Symptom, MEASURED (report campaign, law-change table + pool chart): HUN
  `limited_conscription` 1938.7 with a ~100k pool, `extensive` 1940.5 at ~330k; SOV `extensive` 1939.10
  with ~2M free. Cause, MEASURED (`WA_AI_LAW_triggers.txt`): every rung compared the free pool to an
  ABSOLUTE number (500k / 750k / 1M / 300k) that never scaled with the army, so a small country was
  always "short"; SOV skipped the pool test by `original_tag = SOV` on the limited and extensive rungs
  and `NOT tag = SOV/FRA` on the 1M guard; the engine `ai_will_do` in `common/ideas/_manpower.txt`
  carried the same absolute caps plus +1000 for SOV/FRA at war.
  Change: one rule for both paths. `WA_AI_LAW_update_pool_floor` (`WA_AI_law_effects.txt`, first line
  of the ~2-day conscription pulse) writes `WA_AI_LAW_pool_floor = max(constant floor_min 250000,
  army_share 0.10 x deployed_army_manpower_k x 1000)` (`common/script_constants/wa_ai_law.txt`);
  `WA_AI_LAW_is_pool_short` (new OBSERVATION trigger) reads `has_manpower < WA_AI_LAW_pool_floor`
  and is 0 until the first pulse (safe side). The six `WA_AI_can_take_*` rungs name it in place of
  their absolute numbers, the SOV/FRA exemptions and the `< 10 mil factories -> 300k` clauses;
  `has_capitulated = no` now applies to every rung of extensive+. The five climbing `ai_will_do`
  blocks get `factor = 0` unless the trigger reads true - placed LAST in each block, because
  ai_will_do modifiers apply in order and an `add` after a 0 revives it (lessons review) - and lose
  their `has_manpower > N` caps (which would have blocked a 12M army at 1.1M free); the
  `volunteer_only` peacetime `add = 200` after 1943 is gated on `has_idea = disarmed_nation` so the
  engine path cannot demote at peace (the Change-1 oscillation rebuilt on the second path); the
  `volunteer_only` block carries the same last gate so rung 1 obeys one rule on both paths. Kept, pre-existing and outside this subject:
  the war / ideology / date gates per rung, the ENG `has_manpower < 50000` clause on limited
  (`:1078`, it now ANDs with the rule and keeps ENG at volunteer longer - owner to rule), the FRA
  1940 focus clause, the engine `manpower_per_military_factory` weights.
  MEASURED (install `dynamic_variables_documentation.md`): `has_manpower` and `deployed_army_manpower_k`
  are listed dynamic variables; ASSUMED until the harness runs: they read on the LEFT of `check_variable`
  (an unreadable left side reads 0 = ALWAYS short = climbs at every gate, the loud side - the harness
  pool line beside three literal triggers is the probe);
  `deployed_army_manpower_k` is the "theoretical army" the owner means (fielded divisions, not the
  training queue). Regression risk, DERIVED: FRA at war in 1940 with a 2M army needs < 250k free
  before extensive (it used to pass with any pool); disarmed nations leave `disarmed_nation` as
  soon as ideas allow instead of waiting for a 750k pool that small nations never had.
- Harness (contract v1, own file): `common/scripted_effects/WA_TEST_law.txt` + `events/wa_test_law.txt`
  - `event wa_law.1 SOV` (one country) / `event wa_law.2` (every AI army). Independent floor and
  short verdict beside the shipped ones; a `FAIL` line names a rung that climbs with the pool above
  its floor or a floor mismatch. First run owed (owner), after a 0-error boot log on the two law
  files (`check_variable` against `constant:` is the syntax the boot rule exists for). Lessons
  review CONCERNS, both applied (gate order, engine demotion path); architecture review CONCERNS,
  all four applied (no date at the code site, harness reads the constants with its own arithmetic
  order, FAIL on shipped/indep disagreement, rung-1 symmetry).
- Verification (campaign): SOV `conscription_law` monotone non-decreasing across the monthly saves
  from 1936.2 to the first war (report law-change table shows no `-> Volunteer only` row for SOV);
  for every AI law change in the table, the pool at the previous save reads under
  max(250k, 10% of `deployed_army_manpower_k`) - the report's "Pool at that save" column; no AI
  `-> Volunteer only` row at peace after 1943.1.1 (the engine demotion path stays closed).
- Closed when: one campaign shows zero SOV demotions before its first war, SOV reaches
  `extensive_conscription` only after its free pool drops under its floor, and no AI law change in
  the table happens with the previous save's pool above the floor.

### ger-barb-doctrine-catchup — PARKED (2026-09-04)
- Parked 2026-09-04 on the owner's order ("parke ces deux là") to bring OPEN back under the WIP
  limit; move it back to OPEN in one line when the harness is played. State at parking:
  SHIPPED-UNTESTED 2026-09-04 (commit `b049763e0`), owner console harness (GER, `ger_armor.1001`) not yet run, one Historical Normal/Hard campaign save owed afterwards; nothing else changes.
- Redesign 2026-09-06 (owner order: "il doit terminer les doctrines tiers 1, donner à l'Allemagne
  schwerpunkt, et enlever 80 d'xp terrestre"): `ger_armor.1001` is now a ONE-SHOT gift
  (`fire_only_once`, 1-day MTTH, no on_weekly pulse) on a FIXED date `WA_AI_CONFIG_after_ger_land_doctrine_gift`
  (date > 1940.1.1 - a calendar date on purpose, mastery gain is balanced by humans; replaces
  `WA_AI_CONFIG_after_barbarossa_doctrine_deadline`). Immediate: `WA_AI_DOCTRINES_finish_land_tier_1`
  (the step effect re-run up to 4 times until the observation trigger reads complete, WARNING log
  otherwise), then if `tier_2_armour` is empty `set_sub_doctrine = schwerpunkt` + `army_experience = -80`
  (owner's price; `armor_subdoctrines.txt` lists `xp_cost = 100`). The trigger no longer requires
  tier 1 incomplete, so the tier-2 gift lands even when tier 1 was already done. ASSUMED: a
  `set_sub_doctrine` / `add_mastery` is visible to `has_completed_track` inside the same effect
  (harness `wa_doc.2` measures it). Harness: `wa_doc.3 <TAG>` added = the whole gift, gate mirror
  no longer reads all-done. Verification lines below still name the 1941 saves of the first design:
  read "1940.1.2+" for "1941.3+" and "1939" for "1941.1"; the console readings are otherwise unchanged.
- Added 2026-09-06 (owner order: "ajoute un event de safety comme ger_armor.1001 qui, au moment de
  barbarossa (la date) donne à GER les doctrines tiers 2 qui lui manquent"): `ger_armor.1002`, same
  gate shape, on `WA_AI_CONFIG_after_1941_6` (date > 1941.6.1 - owner: three weeks before the
  historical jump-off "pour laisser le temps à l'event de trigger", no dedicated trigger). Immediate:
  `WA_AI_DOCTRINES_finish_land_tier_1` then `WA_AI_DOCTRINES_assign_land_tier_2` (each EMPTY
  `tier_2_infantry` / `tier_2_artillery` / `tier_2_armour` gets its SELECT-preferred subdoctrine,
  German default otherwise; `tier_2_operations` excluded, MEASURED needs `tier_3_infantry`).
  No mastery; owner order 2026-09-06 "80 d'xp enlevé par doctrine": each assignment charges
  `army_experience = -80` (same price as the 1940 schwerpunkt). Harness: `wa_doc.4 <TAG>` mirrors it; report gains
  `after-t2-deadline`, `tier2-all-sub`, `t2-gate-open`. Untested like the rest of the subject.
- Owner order 2026-09-04: "add a cheat for GER AI : when 4 months before historical barb date, it
  should have completed all land doctrines of tier 1 : if not, give mastery to finish them, so
  that it can unlock the focuses to add mastery to tier 2 before the barb start".
- Intended behaviour: from 1941.2.22 an AI Germany holds every tier-1 land doctrine track
  (`tier_1_infantry`, `tier_1_artillery`, `tier_1_armour`) complete within weeks, so the mastery
  its spring-1941 focuses grant (`WA_add_mastery_*` cascades to the first INCOMPLETE track) lands
  on tier 2. `tier_1_operations` is NOT part of the target: MEASURED its subdoctrines require
  `has_completed_track = tier_3_armour` (`operations_subdoctrines.txt`), a late track with a
  tier-1 name.
- Symptom (MEASURED, campaign `bd2612e8`, monthly saves, GER on `auftragstaktik`): at 1941.3
  `tier_1_artillery` 159.5/200 mastery (1 of 2 rewards) and `tier_1_armour` 182/200 (1 of 2);
  both complete only by 1942.1; tier 0 all complete, `tier_1_infantry` complete since 1941.1.
  Daily mastery gain Jan-Jun 1941 reads 0 to 0.002 on every land track (peacetime stall,
  ASSUMED cause: training weighted 0.03). `mastery_bank` = 0 everywhere (WA `MASTERY_BANK_MAX
  = 0`). Doctrine state lives in the save's top-level `doctrine={ countries={...} }` block,
  entries unkeyed, index = `countries={}` order + 1 (reproduce: scratchpad `doctrine_extract.py`,
  subagent reading 2026-09-04).
- Shipped 2026-09-04: CONFIG window
  `WA_AI_CONFIG_after_barbarossa_doctrine_deadline` (date > 1941.2.22); OBSERVATION trigger
  `WA_AI_DOCTRINES_has_completed_land_tier_1` (`WA_AI_DOCTRINES_land.txt`); effect
  `WA_AI_DOCTRINES_complete_land_tier_1` (new `WA_AI_DOCTRINES_effects.txt`): one step per land
  line per call - finish tier 0 (`add_mastery` 200, or `set_sub_doctrine` if the track is
  empty), else assign the tier-1 subdoctrine the existing `WA_AI_LAND_DOCTRINES_SELECT_*`
  triggers prefer, else `add_mastery` 200 on tier 1; event `ger_armor.1001` (`events/WA_AI_GER.txt`,
  `is_triggered_only`, fired every 7 days by `on_weekly_GER` in `100_wa_on_actions.txt`, gate = tag GER +
  `is_ai` + `WA_AI_CONFIG_securities_enabled` + the window + NOT the observation trigger); harness
  `wa_doc.1 <TAG>` / `wa_doc.2 <TAG>` (`WA_TEST_doctrines.txt`, `events/wa_test_doctrines.txt`).
- Gate decision (owner, 2026-09-04): new CONFIG class `WA_AI_CONFIG_securities_enabled` =
  Historical Normal + both Hard buttons - a "security" keeps the WW2 sequence on track, unlike a
  `cheats_enabled` assist (Hard only, e.g. `ger_armor.1000` Sealion). Off only on Historical Easy
  and Competitive Normal.
  No `is_historical_focus_on` gate: on an ahistorical path the catch-up is harmless (principle 1).
- Timeline at the real cadence. The pulse is `on_weekly_GER`: exactly 7 days apart. (First cut
  was an MTTH-1-day repeating event with a 7-day cooldown flag; MEASURED 2026-09-04 boot test,
  error.log `ger_armor.1001: Event is set to trigger every day` - the engine polls such an event
  daily, the only repeating MTTH-1 event in `events/WA_AI_*.txt`; replaced by the on_action the same
  day.) 200 mastery per pulse, 2 rewards x 100 per track (DERIVED from `DEFAULT_REWARD_MASTERY =
  100`, not overridden; MEASURED `tier_1_artillery` 159.5 mastery = 1 reward and tier-0 tracks
  200 = 2 rewards agree):

  | pulse | date (7 d) | worst case per line (tier 0 empty) | measured bd2612e8 case |
  | --- | --- | --- | --- |
  | 1 | <= 1941.3.1 | tier 0 subdoctrine assigned | art +200 -> done, arm +200 -> done, inf skipped |
  | 2 | <= 1941.3.8 | tier 0 +200 -> complete | trigger reads done, event stops |
  | 3 | <= 1941.3.15 | tier 1 subdoctrine assigned | - |
  | 4 | <= 1941.3.22 | tier 1 +200 -> complete | - |

  Lines advance in parallel; worst case done by 1941.3.22 (first weekly tick up to 7 days after
  1941.2.22, then 3 x 7 days), ~13 weeks before 1941.6.22. If the reward cost were higher than
  100 (ASSUMED define), each extra 200 costs one more pulse - still done by May. The event
  re-evaluates `has_completed_track` every pulse, so nothing is over-added. The date of the first
  tier-2-relevant GER mastery focus on bd2612e8 is NOT measured (no focus timeline pulled); the
  assist only needs to finish before it.
- Reviews 2026-09-04: architecture CONCERNS, applied - effect header cut to 5 lines, the
  unconditional `log =` lines justified in the header (<= 12 per campaign, read by the harness;
  not gated on `WA_AI_logging` on purpose), timeline redone at 7/14-day pulses. Lessons CONCERNS,
  applied - harness recipe says tag into a real non-GER country first (08-27 addendum: the
  observer context poisons country-valued triggers), the "twice" expectation reworded (one pulse
  for an assigned line, two for an empty one), event comment says why Country layer and not an
  archetype. Both reviewers: `set_sub_doctrine` bypassing a tier-1 `available` stays ASSUMED
  until the wa_doc.2 closure on an EMPTY line; on bd2612e8 all three lines were assigned, so the
  shipped path there is `add_mastery` only. Noted, not done: `WA_AI_DOCTRINES_*` has no row in
  AGENTS.md "Generic Systems" (meta-work, owner call).
- Impact analysis. New files + additive appends only; no existing trigger/effect/strategy
  modified. Readers of the new CONFIG window: 1 (the event). Readers of the new observation
  trigger: the event and the harness. `WA_AI_LAND_DOCTRINES_SELECT_*` are READ, not changed (their
  own readers = the subdoctrine `ai_will_do`). Non-GER countries: never reach the event. Human
  GER: `is_ai = no`. Regression risk: a GER that had NOT chosen tier-1 subdoctrines would have
  them chosen by the SELECT triggers (its own preference logic) - MEASURED on bd2612e8 GER had all
  three assigned by 1941.1, so on that path only `add_mastery` runs. Cost: 200 army XP worth of
  mastery per line, no XP spent.
- **ASSUMED** (engine, not save-observable): `set_sub_doctrine` bypasses `xp_cost` and
  `available` (doc: "activate (unlock and assign)"); a `country_event` fired from an on_action
  evaluates the event's `trigger` and does nothing when it reads false (vanilla relies on it in
  every `is_triggered_only` event that carries a `trigger` block); `has_completed_track` = every
  reward unlocked (the same
  reading `WA_add_mastery_*` already relies on); `add_mastery` on a track with 1 reward left and
  +200 unlocks the reward and completes the track in one tick.
- Verification (owner console, harness contract): load a Historical Normal/Hard GER-AI save dated
  1941.2.23-1941.6 (bd2612e8 `1941.3_Mar.hoi4` qualifies unless it ran Easy; the `gate` line
  tells): `event wa_doc.1 GER` must read `scope : 1 1 1 1 0`, then `gate : is-GER=1 is_ai=1
  securities-enabled=1 after-deadline=1`, and `art t1 done=0` / `arm t1 done=0` on the 1941.3 save.
  Then `event wa_doc.2 GER` once: `art t1 done=1  arm t1 done=1`, VERDICT `tier1-all-done=1
  trigger-says-done=1 gate-open=0`, and `logs/game.log` carries two
  `[ger-barb-doctrine-catchup] ... +200 mastery tier_1_*` lines. Control: the same on a 1941.1
  save reads `after-deadline=0 gate-open=0`; on a Historical Easy save `securities-enabled=0
  gate-open=0`.
  `tier1-all-done` != `trigger-says-done` = the observation trigger is wrong, stop.
- Campaign probe (Historical Normal/Hard run): in the `doctrine` save block, GER `tier_1_*` tracks read
  `rewards=2` on the first save after 1941.3.1; a tier-2 track shows mastery > 0 from a focus
  after that date.
- Closed when: the harness reading above is pasted here, then one Historical Normal/Hard campaign save
  after 1941.3 with all three GER tier-1 tracks at `rewards=2`.

### coal-prospect-loop — PARKED (2026-09-07)
- Parked 2026-09-07 by the agent, not by an owner decision, to admit the owner's
  `light-support-conversion` order under the WIP limit — move it back to OPEN in one line if that
  is the wrong pick. State at parking: SHIPPED-UNTESTED since 2026-09-04, owner console harness
  run owed; nothing else changes.
- Scope: owner report 2026-09-04 (National-Projects tooltip: GER running 11 "Expand X Coal Basin"
  at once, 55 civs). Intended behaviour, two levers under one slug: (A) a coal state is prospected
  at most twice (excavation4 tier, then excavation5 tier) and never again; (B) a supplier prospects
  for an ally only while that ally is short AFTER its imports — an ally the trade AI parks at ≥ 0
  is supplied, not needy.
- Symptom, MEASURED (campaign `5d2a391c`, 117 monthly saves 1936.2-1945.8, `mods=world-ablaze-beta`
  — DERIVED same build family, hash `80a3` vs local `3eb1`): GER's `coal_prospecting` fires cycle 1
  in 1941.1 (the month `excavation4` completes), pauses 27 months (flag = 1 needs `excavation5`,
  `start_year = 1943`), then runs cycles 2-5 BACK-TO-BACK from 1943.8 — state 4's `coal_developed`
  reads 1 → 4 → 5, the next instance is taken the day the previous completes (flag date 1944.9.7,
  cycle 5 ≈ 1944.9.8), each cycle 30 d longer (`coal_duration` 60 → 210), each re-adding the
  state's full coal (E. Rhineland: 5 × 254 = 1270 instead of 508). GER's OWN need is never true:
  `wa_ai_needs_coal = 0` on all 117 saves, effective coal min +8170 (1936.6) → +17206 (1945.2). Sole
  weight = the cooperative leg: HUN/ITA/ROM(/FIN/BUL) at `wa_ai_needs_coal = 3` in EVERY save 1941.1
  → 1944.12, held by the writer's import arm (`resource_imported@coal > 40`), while HUN sits at +81,
  ROM +9 (supplied). 5 of the 11 targets (Wallonie, Lublin, E. Mazowieckie, Serbia, Upper Bohemia)
  are RBE/RPO/RSE/RCZ-held at 1945.2 and still counting down — a taken instance is not re-validated
  (ASSUMED engine; no `cancel_trigger` in the block).
- Cause (A), MEASURED: of 126 prospecting decisions in `_resource_prospecting.txt`,
  `coal_prospecting` is the ONLY one whose `remove_effect` increments a flag (`modify_state_flag
  value = 1`, :114) with no `NOT = { has_state_flag value = N }` stop; the 37 tiered siblings all
  carry one (`develop_liaotung_iron_ore_deposits` :3533 is the shape it copied, cap dropped).
  Introduced whole by the upstream squash `ac1dbf19f` (2026-07-06) replacing 16 `fire_only_once`
  per-state decisions; hand-written (the `ai_will_do` replacer splices only the `ai_will_do` span).
- Cause (B), MEASURED: `WA_AI_allies_need_<r>` read "ally at needs = 3" and the writer
  (`WA_AI_misc_effects.txt:566-577`) ratchets any importer above 40/month to 3 — it measures import
  DEPENDENCE, not unmet need. That leg has legitimate readers (synth research, construction scoring
  :213, PC admission :158, the overextension brake already pairs a balance term for this reason),
  so the writer is untouched and the consumer that misread it is fixed.
- Change: (A) `common/decisions/_resource_prospecting.txt` `coal_prospecting.target_trigger` gains
  `NOT = { has_state_flag = { flag = coal_developed value > 1 } }` — `>` not `= 2` so a save already
  at 4-5 stops at its next selection (an instance in flight completes once more, ASSUMED engine).
  (B) all nine `WA_AI_allies_need_<r>` (`WA_AI_RESOURCE_NEEDS_triggers.txt`) gain
  `check_variable = { resource@<r> < 0 }` inside `any_other_country` — the ally's effective balance
  (net minus unmet, i.e. demand its imports do not cover). Owner ruling 2026-09-04: deficit-after-
  imports semantics, all 9 resources.
- Impact analysis. Readers of `coal_developed` / `coal_duration`: this decision file and
  `100_wa_on_actions.txt:98` only. Callers of `WA_AI_allies_need_<r>`: the prospecting `ai_will_do`
  blocks only (trigger file scope note). Reach: every country with excavation4/5 and an array state
  (no tag, no date — historical and ahistorical identical). Regression risk, STATED: the coop leg now
  fires only under market shortage. Sweep MEASURED on `5d2a391c` (4 saves, 895 needs=3 rows, 116
  faction-legs true today): 48 legs stay (allies ≥ 1 quantum short: USA alu/rubber/chromium −344
  to −825, GER chromium −314 / iron −95, ITA steel −226 / coal −598, CAN bauxite −85..−115), 68 go
  false — 37 with every member parked in [0, quantum), 31 with a member in SURPLUS (all 7 oil legs:
  ENG/SOV/JAP at +61..+941 oil counted as critical). Coal: 3 of 15 legs survive (quantum 100).
  Bound (f): chatter lives in the sub-quantum band (NEG→PARK flips 12/57 shallow vs 4/66 deep, at
  6-12-month sampling; the 2-day writer cadence is ASSUMED chattier) and a flicker fires a decision
  that then runs ≥ 60 d — but every prospecting decision is now capped per state (A here, the 37
  sibling caps, the 85 one-shots), so the worst case is an early firing of a bounded run, never a
  loop. Checkers: worklist / constants / ai_layers all exit 0; `0` is a sign test (same file reads
  `resource@<r> < 0` 9× already), `value > 1` is this decision's own tier count — no constant.
- Rejected alternative (g), quoted from R65 (`CHECKLIST_R_ARCHIVE.md:1161`, 2026-08-17): "also
  requiring the ally to be in deficit (`resource@coal < -40`) — the wa-lessons-reviewer showed it
  would delete the leg rather than narrow it, since importing pushes the ally's balance back toward
  0." Mine covers it because the leg's own question is "does an ally need help": an ally whose
  imports park it at ≥ 0 HAS been helped — the objection describes the case the leg must be false
  on. Measured, it narrows rather than deletes: 48 of 116 legs remain, exactly the allies still ≥ one
  quantum short after importing. The prior exit line of `prospecting-coop-solvency` ("counters still
  growing for an importing member (HUN-like)") asserted the opposite and is replaced (row below).
- Verification, owed to the owner: (1) F9 boot (decision file + trigger file parse only at launch);
  (2) resume `1945.2_Feb.hoi4` of `5d2a391c` as GER: the decisions tab lists NO `coal_prospecting`
  target whose state has `coal_developed > 1` once its running instance completes (the 6 GER-held
  states all read 4-5 → none re-selectable), and the civilian-factory tooltip's National Projects
  block drains from 11 basins to 0 over the following ~7 months; (3) next campaign probe
  (save-visible, no console): no state in `global.coal_states_array` carries `coal_developed > 2` or
  `coal_duration > 120`, AND at least one coal state reaches `coal_developed = 2` (control: cap, not
  kill); (4) coop probe: a supplier's prospecting counters (`decisions <TAG> --match prospecting`)
  are flat while every faction member at needs = 3 reads effective ≥ 0, and still climb for a member
  at effective < 0 with imports > 0 (ITA-1944-like). Tell-tale of over-blocking: an ally at effective
  < 0 for ≥ 3 saves with a supplier in the faction that never prospects.
- **Campaign `d1c51a6c` scored 2026-09-04 (build carries `6308759d3`): probe (3) PASS, probe (4)
  PASS on its main leg, control leg VOID.** MEASURED (streaming state-block scan, all 50 coal-key
  states, 1943.6/1944.6/1945.2/1945.8): max `coal_developed` = **2**, max `coal_duration` = **120**
  in every save; states at 2: 0 → 26 → 32 → **36**; states above 2: **0**. GER's 11 targets all at
  2 from 1944.6, `coal_prospecting` TOTAL 11 → 22 → 22 → 22, zero live instances — flat by CAP
  EXHAUSTION (DERIVED: nothing left to prospect regardless of the ally gate). Coop leg at 1944.6:
  every Axis member at needs = 3 reads effective ≥ 0 (HUN +40, ROM +27, BUL +248) while GER is
  flat — consistent with the `resource@coal < 0` gate. Control leg: no country in the probed set
  matches "effective < 0 AND imports > 0" (ITA at −383 has imports 0; ITA is in the United
  Nations here) — cannot discriminate over-blocking on these saves. Over-blocking tell-tale
  NEGATIVE: ITA at effective < 0 on three saves, but its faction suppliers DID prospect (USA 7 →
  12, ENG at cap). `coal_duration = 60 + 30 × coal_developed` in 200/200 cells (one mechanism, not
  independent evidence). Counter calibration: ENG reads `count = 1` on four states at dev = 2, GER
  `count = 2` — the flag table is load-bearing, the counter corroborates only.
  **Anomaly, outside this subject**: ITA state 114 sits at `coal_developed = 1`, decision
  `available days=0`, for 28 months while ITA reads needs = 3 / effective −383 → −43 — one cycle
  under the cap, offered, never taken; not the cap, not the ally gate (ITA's own need). Candidate
  for ITA's `ai_will_do` / activation terms — proposed, not admitted.
- Closed when: (1) and (2) are pasted here and pass, then (3) and (4) pass on one campaign; OR (2)
  fails and the in-flight-instance behaviour ships a `cancel_trigger` under this slug.
- Owner ruling 2026-09-22 (campaign `02795c2d`, GER 1943.10.25: 11 basins / 55 civs for ROM at
  effective −279 while GER OFFERS 5 284 and sells 2 533, ROM imports 0 with 84 civs, ITA imports
  1 778 on the same market): the coop leg must detect an EXPORT SHORTAGE — faction offer
  (`Σ resource_exported@<r>`, = `to_export`) below the members' deficits (`Σ resource@<r> < 0`) —
  not a member in deficit. No token reads the sold amount, so the rule UNDER-detects; **the owner
  prefers under-detection to over-detection** (a false fire is 5 civs × 60-210 d of useless
  investment, a miss is a slower ally). Proposed line only. Controls MEASURED on `02795c2d`
  1943.10.25 (all 5 factions × 9 resources, faction `to_export` vs Σ negative effective):
  NEGATIVE = Axis coal, offer 5 655 / sold 2 533 / deficit 296 (the current leg fires here);
  POSITIVE = chinese_united_front aluminium, offer 12 / deficit 54, CHI at −47 while IMPORTING
  39 — an ally buying and still short with nothing left to offer, the only case extraction can
  help. Every other shortage row is sub-quantum (Axis iron 18 vs 24, comintern iron 0 vs 9) or an
  ally that does not buy at all (JAP aluminium −109 / imports 0 / offer 83), so the rule also
  needs the ally's deficit ≥ 1 quantum. `sold` is 14-50 % of `offer` in every faction: the
  market is glutted, the offer test under-detects by construction. The ITA 1944 candidate of
  `d1c51a6c` is VOID (no save kept; owner recalls the deficit came from Italy's side-switch).
- Change (C), owner order 2026-09-22 ("écris la règle dans WA_AI_allies_need_coal"), coal only:
  `WA_AI_check_resource_needs` (`WA_AI_misc_effects.txt`, 2-day pulse) writes
  `WA_AI_coop_export_shortage_coal` = 1 iff Σ(ROOT + members) `resource_exported@coal` <
  Σ(other members) negative `resource@coal` and that deficit ≥ 1 quantum (`cic.coal`);
  `WA_AI_allies_need_coal` = ROOT offers coal AND that variable = 1. The old member-in-deficit
  body and the coal block of the DISPROVEN `WA_AI_coop_can_supply_*` estimator are removed (only
  reader gone); the other eight resources keep change (B). Callers: the three `coal_prospecting`
  ai_will_do sites only. Reach: every faction member with excavation4/5 (no tag, no date).
  Regression risk, STATED: a real coal shortage whose buyers are parked at ≥ 0 by imports is now
  missed — accepted (under-detection ruling). Layer baseline NUMBER-LEAK 340 → 339 refreshed.
  Sweep of the rule, MEASURED on 12 saves × 3 campaigns (`02795c2d` 1943.4/.7/.10/.11,
  `84ae4038` 1939.1/1941.1/1942.9/1944.6, `b28209dd` same dates), scratchpad `faction_offer.py`:
  NO coal faction row ever reads offer < deficit with the deficit ≥ 1 quantum — offer 4 420-19 107
  against deficits 2-296, sold 14-75 % of offer everywhere. The old leg fired on Axis 1941.1
  (ITA −62 importing 1 333, ROM −175), 1942.9 (FIN −91, ROM −30), 1944.6 (BUL −200) — all glut,
  not shortage. So on every campaign measured the coal cooperative leg is DEAD by design and only
  the reactive leg (own need) prospects coal; a coal POSITIVE control does not exist in the save
  dir — the rule's fire path is unmeasured (the aluminium row is the shape, not the resource).
  Verification (5), save-visible, gauge consistency only (the gauge is a 2-day snapshot, an
  instance runs 60-210 d, so "live instance ⇒ gauge = 1 in the same save" is NOT a valid test):
  on every scored save, for every faction, `wa_ai_coop_export_shortage_coal` on each member equals
  the ledger verdict recomputed from `to_export` and negative effective (≥ 1 quantum) — 0 where the
  offer covers, 1 where it does not; and every `coal_prospecting` instance TAKEN between two saves
  (TOTAL counter rises) by a country at `wa_ai_needs_coal < 2` has the ledger verdict = 1 in one of
  the two saves. Tell-tale of over-blocking: a faction at ledger verdict 1 for ≥ 3 saves with no
  supplier's counter rising.
  OIL, owner order 2026-09-22 ("avec les changements pétrole aussi"): same rule, same shape
  (`WA_AI_coop_export_shortage_oil`, quantum `cic.oil` = 20, `WA_AI_allies_need_oil` = ROOT offers
  oil AND variable = 1; the oil block of the DISPROVEN estimator removed). Sweep MEASURED on the
  same 8 saves × 3 campaigns: no faction member ever reads effective oil < 0, so neither the old
  nor the new oil coop leg fires anywhere measured; verification (5) applies to oil verbatim.
  Observation, outside this subject (not admitted): `WA_AI_check_resource_needs` also sets a
  write-only country FLAG named `WA_AI_allies_need_coal` (and eight siblings, `WA_AI_misc_effects.txt`
  "allied resource needs" loop) — same name as the scripted trigger, no reader in `common/`.

### posture-v3 — PARKED (2026-09-09)
- Parked 2026-09-09 on the owner's order (admission of `air-budget`, WIP limit: 8 under OPEN for 4); move it back to OPEN in one line when its owed item lands. State at parking: SHIPPED-UNTESTED since 2026-09-04 (UNTESTED-STALE); code committed, the owner console harness run is the only thing owed - paste it here and move to TESTED, no session work pending.
- Owner order 2026-09-04 ("vas-y pour les points 1 à 5" on the posture-formula review). Intended
  behaviour: the weekly offensive-posture verdict counts the whole contact line without a cap,
  weighs armoured AND mechanised divisions, never sends a globally strong army balanced into local
  inferiority, can reach the grind against a major, instruments its exchange rate, pursues a
  collapsing enemy, and is consumed by every AI country (the Comintern included).
- Symptoms, MEASURED (campaign `5d2a391c`, scratchpad `5d2a391c_effectifs_et_buffers.md` §1.6 and
  the 12-row limits table of the review): SOV `posture_vs_GER` = 1 on 12/17 quarters with NO
  consumer (Comintern had no exec/grind pair); USA `posture_vs_GER` = 1 in continuous execution
  with 59 vs 106 divisions in France at 1944.9 (pairwise pass skipped the local scan); the old
  ladder capped at 24 points above 20 divisions per state; armour-only bonus x2.5 for three tanks,
  x1.25 for twenty-four, mechanised invisible (46 % of the 1945 US army); `post_grind_n` SOV = 0
  all war (GER pool 1.86 M never under the absolute 500 k bar); `post_exec_xr_lt25` at 76-91 % of
  level-1 weeks against a ~1:1 cumulative ledger (artefact suspected, never instrumented).
- Change (this commit), five points:
  1. `WA_AI_MILITARY_posture_count_state_divs` (`WA_AI_MILITARY_posture_effects.txt`): 15-rung
     all-types ladder with band midpoints up to >100 (no cap), +50 % mobile weight per armoured
     and per mechanised division (two 6-rung ladders); `local.max_states` 12 → 40. The single-call
     `num_divisions_in_states` form was REJECTED: its `states = {}` list is literal in every usage
     (install and WA), the contact set is a runtime array - ASSUMED it cannot take one.
  2. The local scan always runs (cost gate removed) and its pass 1 also walks the enemy's SUBJECTS'
     controlled states at war with us (lessons: `every_controlled_state` excludes subject soil - the
     eastern line runs through RBL/RUK states); new `local.inferior = 1.0` / `inferior_hold = 1.2`
     (enter/hold pair); verdict inputs as flags (`_post_pairwise_ok`, `_post_local_ok`,
     `_post_local_inferior`, `_post_bars_ok`); **level 3** = pairwise pass ∧ local inferiority vs a
     MAJOR ∧ not local_ok; the four loops carry an explicit `break = _post_break_` reset at the head.
  3. Relative dry test: `manpower.grind_enemy_mp_per_div = 3` (thousands per fielded division,
     replaces `grind_enemy_mp = 500000`), `grind_mp_edge` 4 → 2 applied to faction pool PER
     fielded division (`_post_faction_div` accumulated in the faction loop); `xr.veto` follows the
     edge to 0.5 (recorded coupling 1/edge). **Bar vs the motivating series, DERIVED from
     `5d2a391c`:** GER 1.86 M / 301 div = 6.2 k per division at 1945.8 (5.2 k at 1944.6) - ABOVE the
     3 k bar, so the grind vs GER still rests on the exchange-rate route; the bar fires on an enemy
     that is genuinely bleeding (pool < 3 k per division at maximum mobilisation), which GER was not
     in that campaign (pool rising). Point 3 makes level 2 reachable, not automatic.
  4. Verbose per-enemy diagnostics (`WA_TEST_post_*_<TAG>`, written only under the country flag
     `WA_TEST_posture_verbose`) + harness `WA_TEST_posture.txt` / `events/wa_test_posture.txt`
     (contract v1; `wa_post.1` report, `.2` weekly on, `.3` tick, `.4` off): own bars, one line
     per major enemy with the shipped verdict/diagnostics AND an independent coarse contact-line
     count (own state walk, own ladder, no shared helper).
  5. **Level 4 pursuit** (`surrender_progress > brake.surrender_hard` ∧ a capability term that
     discriminates on the enemy's own population: `WA_AI_MILITARY_posture_enemy_army_is_broken`
     = the absolute alive.* bars for a MAJOR only, or for any enemy a pool under 3 k per fielded
     division or a hollow line; ignores the air veto) and the
     consumers moved to `common/ai_strategy/WA_AI_MILITARY_DEFAULT_FRONT_posture.txt` (execute =1
     balanced 340 / careful =2|3 careful+manual 340 / pursuit =4 rush+manual 350), gates
     `WA_AI_MILITARY_should_posture_execute/careful/pursuit` (`FRONT_gate_triggers.txt`),
     `posture_has_grind_target` → `_has_careful_target` (2|3) + `_has_pursuit_target` (4). The
     six faction blocks `ALLIES/AXIS/CHINA_FRONT_exec|grind_vs_*` are DELETED (their only readers).
     The family yields (§6.2 ownership, `WA_AI_MILITARY_country_owns_front_control_scripted_opening`,
     body mirrors the owning gates) to the Country-layer scripted openings of the three countries
     that had NO faction pair before: JAP's China choreography (`chinese_war_1-4`), ITA's Ethiopian
     war blocks, SOV's Winter-War / Poland invasion-time rushes - their openings keep their own
     execution type exactly as before.
     `WA_TLM_post_exec_n` now counts levels 1 AND 3 (both executions); level 4 has no metric yet.
  Docs: `WA_AI_MILITARY_SYSTEM.md` §9 (consumers row, levels, a `[posture-v3]` paragraph),
  `WA_AI_MILITARY_TYPES_REFERENCE.md` (priority ladder note).
- Impact walk (principle 3): every AI country at war reaches the calculus weekly (unchanged
  population); consumers now reach EVERY AI country instead of Allies/Axis/China members - the
  Comintern, neutrals at war, and ahistorical factions gain execute/careful/pursuit blocks at
  priority 340/350: the tier the deleted CHINA_FRONT pair held (340), so the surviving CHINA_FRONT
  careful-exec blocks (330 vs JAP, 320 vs collaborators, not posture-gated) stay outranked exactly
  as before; for Allies/Axis the tier rises from 300 to 340 with NOTHING between 100 and 340 in
  those files (front_control ladder measured: 10000 / 500 / 330 / 320 / 100 / 0), so their
  precedence is unchanged. Whether the engine overrides whole blocks or per field when two
  front_control entries meet is ASSUMED (§6.1.1). Populations the family newly reaches, walked:
  JAP (own faction, never had a pair) - yields to its China choreography through the ownership
  trigger, so 1937-45 vs CHI is unchanged, and it gains the family vs USA/ENG/SOV land fronts
  only outside those windows (never, in practice: `chinese_war_3` holds for the whole China war);
  ITA 1936 vs ETH - yields to the Ethiopian blocks (the F-item war keeps its scripted rush);
  SOV vs FIN 1939 and POL 1939 - yields to the invasion-time rushes; SPA/SPR (civil war) - the
  posture calculus skips enemies under 5 states and both civil-war sides hold far more, so a
  verdict exists and the family arms at 340 above `SPA_*`/`SPR_*` Country blocks (priority 0):
  behavioural change ASSUMED small (both sides at level 1 execute balanced where the scripted
  blocks already said execute) - probe (vi) below. CHINA_FRONT survivors (`careful_exec_vs_japan`
  330, `_vs_collaborators` 320, not posture-gated) stay under the family at 340 as under the
  deleted pair.
  Historical: GER 1941-42 scripted Barbarossa openings (priority 0) were already outranked by the
  AXIS pair at 300 - unchanged; SOV now executes vs GER whenever its verdict is ≥ 1 (level 1 on
  12/17 quarters of `5d2a391c`) instead of only inside the 140-day `ai_barb_timer` window;
  `SOV_counterattack` (Country, priority 0) is now redundant while armed - left in place, one
  proposed cleanup line below. Ahistorical: a country in no faction at war with a major gets the
  family for the first time. Regression risks, stated: (a) level 3 makes a globally strong but
  locally outnumbered attacker careful - it can slow a scripted opening whose local count is
  thin (mitigation: the openings run at their own execution type only when no posture block is
  armed; a careful verdict is still `execute_order = yes`); (b) level 4 can rush into a rump the
  bars misread as broken - both `surrender_hard` AND a capability term are required; (c) the
  always-on scan costs up to 40 states x 27 rungs x (1 + coalition members) trigger evaluations
  per enemy per week - ASSUMED negligible at weekly cadence, no measurement; (d) the mobile weight
  and the taller ladder move the local ratio for every country - a front that used to read 1.0
  under the cap can now read its true value in either direction.
- Level 1 ↔ 3 boundary: enter under 1.0, hold until 1.2 (no weekly flip around a single bar).
- Reviews 2026-09-04: lessons CONFLICT → resolved (subject soil in pass 1 + harness; level-4
  capability term discriminating per population; `xr.veto` re-coupled at 0.5; explicit `break`;
  docs; impact walk extended; harness STOP re-fire target, type-token probe, dry-bar table);
  architecture CONFLICT → resolved (family re-tiered 340/350 above the China
  careful blocks; dates/campaign ids/measurements stripped from the new code comments and the two
  FIX history blocks retired into subject-named rules; §6.1 tier table, §9 and the TLM §5 rows
  updated; `wa_post.2`/`.4` now retract the `WA_TEST_post_*` diagnostics so `shipped-fresh` cannot
  print a stale week; trigger renamed `_enemy_army_is_broken`); lessons: see below.
- Bound claim, (f) table for the consumer swap (weekly pulse vs engine `enable` re-evaluation,
  cadence ASSUMED): t0 = commit loaded, first weekly pulse publishes levels on the new scale (a
  country holding a stale 2 keeps it one week - level 2 is still a valid careful verdict);
  t1 = the engine re-evaluates enables: the Default family arms on the same per-enemy variables
  the faction pairs read, so no country loses its execute for more than one pulse; t2 = steady.
  No re-swap path exists (the faction blocks are deleted, not gated off).
- Harness: `event wa_post.1 SOV` from the observer tag; `event wa_post.2 SOV` for the weekly
  exchange-rate readings (point 4) - never `tag` the country under test (weekly pulse is is_ai-gated).
- **Owner run 2026-09-04 04:07, fork `5d2a391c` 1945.4.1, fired after `tag SOV`** (`wa_post.1`
  then `wa_post.2`, pasted): scope `1 1 1 1 0`; own `eq=0.930 manpower_k=1390 divisions=426
  posture=1 should_update=0 hard_brake=0 still_operational=1 hold_the_line=0`; vs GER `verdict=1
  divisions=307 manpower_k=576 at-max-conscription=1 surrender>0.45=0 army_broken=0`, independent
  contact line `enemy=12 ours=13` states, coarse count `enemy=168 ours=224` (1.33: between the 1.0
  inferiority bar and the 1.5 entry bar, so the level 1 is the pairwise route - consistent);
  vs ROM `2/2` states, `27 vs 27`; RK Norwegen `0 vs 12`; every other enemy no contact; all
  verdicts 1; `own states reading armor=8 mechanized=0` (SOV fields no mechanised divisions -
  the `type = mechanized` probe needs USA). shipped-* all 0 / `shipped-fresh=0` on both runs.
  Reading: the harness itself PASSES (scope, independent walk, shipped verdicts read); the
  shipped-side diagnostics are VOID on this run - `should_update=0` while at war = SOV was human
  (tagged), so the weekly pulse never ran for it; the verdicts printed are the frozen last AI
  values. Recorded in the recipe and as a WARN line in the report. Stays SHIPPED-UNTESTED until
  a run fired as `event wa_post.2 SOV` from the observer has produced one weekly series with
  `shipped-fresh=1`. Also noted: GER `manpower_k=576` on the owner's GER-played fork vs 1 860 on
  the BHU line (different branch, not a contradiction).
- Probes (campaign): (i) SOV holds a `front_control` execute vs GER outside the barb window
  (`imgui show ai-strategy` on SOV: `WA_AI_MILITARY_DEFAULT_FRONT_posture_*` listed); (ii) USA
  vs GER reads level 3, not 1, on a save where its France contact count is under the German one
  (harness `indep` line); (iii) SOV ground recovery faster than the `5d2a391c` reading (8 SOV
  states in 26 months from the 1943.6 peak) on a scored campaign; (iv) no level-4 verdict against
  an enemy above `alive.min_div` divisions (harness `army_broken=0` ⇒ verdict ≠ 4); (v) eight
  weekly `xr` rows on the fork before any level-1 exchange-rate veto is proposed; (vi) the Spanish
  Civil War outcome and date within the F-item band on the next scored campaign; (vii) the harness
  `own states reading mechanized` column > 0 for USA on a 1944+ save (the `type = mechanized`
  assumption) - a 0 there retunes the mobile ladder to `armor` only.
- Proposed, not admitted: delete `WA_AI_MILITARY_SOV_counterattack` / `_coordinate_offensive`
  (dead: `coordinate_offensive` has no setter; the counterattack is outranked by the Default
  family) - legacy-gate trace first; a `WA_TLM_post_pursuit_n` metric (TLM doc §7 process).
- **Campaign `d1c51a6c` scored 2026-09-04 (build carries `664a94bc9`; 116 saves 1936.2-1945.8):
  probes (ii), (iii), (iv), (vi) PASS; (i), (v), (vii) NOT CHECKED (console/fork only).** Detail:
  scratchpad `d1c51a6c_subjects_report.md`. MEASURED verdict series (`var <TAG> "^wa_ai_military_posture"`,
  12 quarterly saves 1941.9→1945.8): **every level of the new scale fires** — level 3 on GER vs SOV
  (1942.9-1943.9), GER vs ENG (1943.3), ENG vs ITA (1942.3, 1943.9), USA vs ITA (1943.9), USA vs
  JAP (1945.3→), JAP vs PRC (all war); level 2 on USA vs GER (1944.3-1944.6, the post-D-Day
  exchange), GER vs SOV (1942.3, 1944.3); level 4 on POL/YUG/NOR/PHI/INS (0-2 divisions or
  annihilated), GER vs FRA (5-11 divisions), SOV/USA/ENG vs ITA (18-26 divisions, 4 states). (iv)
  PASS: no level-4 cell against an enemy above `alive.min_div` = 40. SOV vs GER reads **1 on every
  save 1942.9→1945.8** (0 at 1941.9/1942.3), never 2/3 — matches the DERIVED bar note above (GER
  1.86 M / 248 div = 7.5 k per division > 3 k; SOV `wa_tlm_post_grind_n` = 3 vs `exec_n` 2143).
  GER reads 0 (hold) vs SOV from 1944.6 and vs ENG/USA from 1945.3 while losing ground.
  (ii) PASS on the basis the scan actually uses (own + faction members + subjects at war with the
  enemy, vs enemy + its subjects): western bucket (metropolitan France + Benelux + western German
  states, `plans.py ALL --where`, closure exact) 1944.9 Allies **203** vs German side **128** (1.59),
  1945.3 **250** vs **201** (1.24 — above `inferior_hold` 1.2, so level 1 held; USA alone is 166 vs
  GER 193, which is why a USA-only count reads as a false FAIL — the probe wording must say
  coalition). USA vs GER = 1 at both dates. (iii) PASS: `control owner:SOV` 152/187 SOV-held at
  the 1943.6 peak (RBL 18 / GER 12 / ROM 5) → 155 (1944.6) → **189/189, 2772/2772 provinces**
  (1945.8) — all 35 states in 26 months vs 8 on `5d2a391c`; back-loaded (3 in the first 12 months,
  32 in the next 14). Exchange (`losses.py`, peace-ledger corrected): SOV/GER losses 1.29 over
  1943.6→1944.6, **0.42** over 1944.6→1945.8. (vi) PASS: `SPR_franco_won` 1939.4.3. TLM at 1945.8
  (live, `last_t` 114): exec_n SOV 2143 / USA 3188 / GER 4087 / ENG 3306; grind_n 3 / 20 / 38 /
  10; `xr_lt25 / xr_n` 85 / 80 / 87 / 76 % — the exchange-rate sample sits in the most favourable
  band everywhere, the artefact suspected in the symptom list is still uninstrumented on a
  campaign (probe v owed on the fork). Recorded, not defects: (a) SOV/USA/ENG keep `vs_ita = 4`
  after ITA's 1944.1.20 defection and GER/JAP/ITA keep `vs_phi/ins/nor = 4` on annihilated tags —
  the documented post-peace lingering, inert because every consumer and `_has_pursuit_target`
  gate on `has_war_with`/`any_enemy_country`; (b) JAP's family FROZEN from 1945.4 (`last_t` 111,
  all live-enemy verdicts 0 from 1945.3) — DERIVED candidate: `wa_ai_fielded_eq_ratio` 0.856 at
  1945.8 against `enter.min_eq_hold` 0.85, i.e. the equipment gate cleared the posture; (c) USA's
  overall tracks the highest single pairwise value (1→3→2→1→3), by construction. Also MEASURED on
  this campaign, outside the subject: D-Day 1944.2.8 (4 months early), Paris liberated 1944.12.23,
  and at 1945.3 the French front is an interleaved checkerboard (19 contested states, GER still in
  Brittany and the Massif Central behind Allied-held Champagne/Paris) — France reads 58/60 French
  by 1945.8. Stays SHIPPED-UNTESTED until the harness weekly series is pasted.
- Closed when: harness output pasted (both the report and one weekly series), and probes
  (i)-(iv) pass on one scored campaign.

### usa-pacific-hoard — PARKED (2026-09-09)
- Parked 2026-09-09 on the owner's order (admission of `air-budget`, WIP limit: 8 under OPEN for 4); move it back to OPEN in one line when its owed item lands. State at parking: SHIPPED-UNTESTED since 2026-09-04 (UNTESTED-STALE); code committed, the owner console harness run is the only thing owed - paste it here and move to TESTED, no session work pending.
- Owner order 2026-09-04: "à aucun moment, tant que USA est en guerre en Europe et vs le Japon,
  l'armée US ne doit avoir plus de 50 % de son armée (quand au-dessus de 75 divisions) dans le
  Pacifique". Intended behaviour: a two-ocean US army above 75 divisions keeps at most half of
  itself in Pacific island garrisons.
- Symptom, MEASURED (campaign `5d2a391c`, `plans.py USA --where` + type-5 order re-parse): 119 of
  193 divisions (62 %) under 15 scripted `put_unit_buffers` island orders at 1945.5, 26 on fronts;
  buffer share 44 % (1943.6) → 62 % (1945.5), instance ids unbroken since 1943.9.13. Cause:
  `WA_AI_MILITARY_COUNTRY_USA_THEATRE_buffer_pacific` (11 orders, Σ ratio 0.64, 0.54 non-yielding)
  + `_buffer_philippines` 0.25, both armed while `WA_AI_MILITARY_pacific_high_risk` (= at war with
  JAP) holds — nominal 0.89 of the whole army, no cap, no distance term. Evidence: scratchpad
  `5d2a391c_effectifs_et_buffers.md` §2.
- Change (this commit): `constant:wa_ai_theatre.usa_pacific.cap_min_div = 75`
  (`common/script_constants/wa_ai_theatre.txt`, new category); one-way monthly latch
  `WA_AI_MILITARY_update_pacific_share_cap_latch` (flag `WA_AI_pacific_share_cap_latched`,
  `has_army_size > constant`, anglo-major gated, `WA_AI_misc_effects.txt`, called from the monthly
  block of `WA_AI_misc_on_actions.txt`); observation `WA_AI_MILITARY_is_two_ocean_war_with_large_army`
  (latched ∧ `pacific_high_risk` ∧ an uncapitulated enemy with a European capital); gates
  `should_usa_buffer_pacific` / `_low_army` / `_philippines` take its `NOT`, twins
  `should_usa_buffer_pacific_capped` / `_philippines_capped` take it; blocks
  `WA_AI_MILITARY_COUNTRY_USA_THEATRE_buffer_pacific_capped` (order_ids 9120-9130, Σ 0.37, same
  states and pool flags) and `_buffer_philippines_capped` (9131, 0.12) — Pacific nominal sum 0.49.
  Doc: `documentation/WA_AI_MILITARY_ECONOMY.md` E4d (exclusive-family counting rule for E4c);
  registry SKILL row for `wa_ai_theatre.txt`.
- Reviews 2026-09-04, both CONCERNS, all required items applied or answered here: lessons —
  the Philippines twin keeps its own reachable-and-contested terms (applied), a latch instead of
  a bare 75 edge (applied), the probe stated as REALISED share (below); architecture — E4c
  worst-case count settled by E4d (the file's worst case stays full 0.54 + skeleton 0.50, a
  pre-existing co-fire below 110 divisions, outside this subject), `has_army_size` shape
  (applied), header sentences + registry row (applied).
- Bound claim, (f) table at the two cadences (latch monthly; `enable` re-evaluation cadence
  ASSUMED engine-side): t0 = first monthly tick with num_divisions > 75 → flag set; t1 = the next
  strategy re-evaluation: the 3 full-family blocks retract (`abort_when_not_enabled`), the 2
  capped blocks arm — whether the 15 existing garrison orders shrink to the new ratios or
  persist until re-planned is the engine boundary (ASSUMED; the Hawaii pair 596/597 surviving the
  `_low_army` disarm at 110 divisions says an order CAN outlive its block); t2 = steady: nominal
  0.49 (0.31 non-yielding). No re-swap: the latch is one-way. Below 75, or on one ocean, nothing
  changes.
- Probes (campaign): (i) realised share — buffer / `num_divisions` ≤ 0.50 on every save where
  USA is at war with a European-capital enemy AND `pacific_high_risk` AND `num_divisions` > 75
  (`plans.py USA <save>`); (ii) churn — the Pacific buffer instance ids stable across the
  consecutive saves after the crossing (`plans.py --oob` + type-5 re-parse); (iii) USA front
  divisions at 1944.9-1945.5 above the `5d2a391c` reading (26-68 of 193-209).
- Harness: `event wa_uph.1 USA` from the observer tag (`events/wa_test_usa_pacific_hoard.txt`,
  contract v1; PASS shape in the event header).
- **Owner run 2026-09-04 04:07, fork `5d2a391c` 1945.4.1, fired after `tag USA`** (pasted): scope
  `1 1 1 1 0`; `facts: num_divisions=191 cap_min_div=75 latched=0`; `indep: size-over-bar=1
  pacific-risk=1 enemy-in-europe=1`; `ship: two_ocean_large_army=0 gate full=1 capped=0 low_army=0
  philippines full=1 capped=0 home_threatened=0`. Reading: PASS shape for the UNLATCHED state (full
  family armed, capped family silent, never both) — the cap state itself is not yet observed:
  `latched=0` because the latch runs in the monthly `is_ai = yes` block and the run happened both
  mid-month and with USA tagged (human). MEASURED consequence, recorded in the recipe and as a
  WARN line in the report: never `tag` the country under test; fire `event wa_uph.1 USA` from the
  observer after the game has crossed a month boundary with USA as AI. Stays SHIPPED-UNTESTED
  until that second run reads `latched=1 full=0 capped=1`.
- Proposed, not admitted (outside subject): `_buffer_pacific` (0.54) and `_buffer_pacific_low_army`
  (0.50) still co-fire below 110 divisions in a Pacific-only war (nominal 1.04); the owner's idea
  "buffers sized by distance to the front" is the generic form of this cap — to explore.
- **Campaign `d1c51a6c` scored 2026-09-04 (build carries `29af55d4c`): probes (i), (ii), (iii) all
  PASS.** MEASURED: USA flag `WA_AI_pacific_share_cap_latched` set **1943.8.1.1**; two-ocean
  condition holds from 1941.12.5 (GER war in USA's block; JAP 1941.12.4 in JAP's; ITA carried by
  RIT/RBE… after 1944.1). (i) buffer/deployed (`plans.py USA` + `army USA`, closure exact on 13
  saves): 1943.6 **0.554** (65 div, pre-latch) → 1943.8 **0.494** (42/85, six thousandths under
  the bar on the latch save) → 0.380 → 0.324 → 0.313 → 0.294 → 0.299 (1944.6) → 0.189 → 0.155 →
  0.154 → 0.194 (1945.5) → 0.168 (1945.8): 11/11 qualifying rows ≤ 0.50. Pacific-only buffer
  share 48/184 = 0.261 (1944.6) → 42/320 = 0.131 (1945.5), the mass moving Hawaii 19 → 7 toward
  Okinawa/Iwo Jima/Saipan/Palau/Philippines. (ii) the 10 type-5 orders (4 Pacific `ads=102`
  instances 7/8/428/429, created 1941.12-1942.10) are byte-identical across 1943.8/9/10 — zero
  churn; the −7 buffer swing at 1943.9 is membership rotation out of the Hawaii armies. (iii) front
  divisions 1944.9-1945.5 = **202 / 172 / 196 / 207** of 254-320 vs the `5d2a391c` 26-68 — 3-8×
  (90 % inherited via army group; the `5d2a391c` figure may carry the `orders_group`-only artefact,
  so the comparison is generous). DERIVED: the latch did NOT drain the garrison — buffer flat 36 →
  42 → 35 → 36 across the crossing while deployed went 65 → 111; the share fell by denominator
  growth, exactly the (f)-table t1 reading (existing orders outlive the block swap). Recorded:
  engine `areadef` (ads=100) 30 → 3 over 1944.6→1944.9 while scripted buffers stay at 52 to the
  end; NO_ORDER spike 39 at 1945.3 (5 armies) → 20 → 6. Monthly sampling cannot exclude an
  excursion above 0.50 between saves (ASSUMED). Stays SHIPPED-UNTESTED until the harness run reads
  `latched=1 full=0 capped=1`.
- Closed when: harness output pasted (PASS shape) and probes (i)-(iii) pass on one scored campaign.

### reserve-capacity — PARKED (2026-09-05)
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build through `cddb2f605d`, normal = historical difficulty DERIVED): NOT MET. Header says UNCOMMITTED - stale, `61badd1a02` is in the build. (i) RAJ bank 40 at war entry on 22 MIL / 220 k army men (bank set by `national_focus/india.txt:3479`, outside the ladder); (ii) ROM 54 divisions OK but fill 0.744; (iii) YUG 20 and ROM 12 straight months at fill 1.0 while tier-vetoed with bank 10 (MEASURED; tier read on installed factories, DERIVED).
- PARKED at creation (WIP limit: 4 non-PARKED subjects, owner to free a slot). State: both changes
  in the working tree, UNCOMMITTED; no harness owed (`WA_reserves_*`, < 40 lines, no
  `WA_TEST_reserves`); campaign probes wait for a save newer than the fix. Reviews 2026-09-05:
  architecture CONCERNS (rule-7 comments trimmed, regression cases stated below), lessons CONCERNS
  (forward walk done, t-table below, non-comparability note, lessons supersession appended).
- Owner orders 2026-09-05: "corrige la coquille ×10 et remets le seuil d'origine" ; "sépare le veto
  en deux triggers".
- Symptom, MEASURED (`8bf94908`, BHU observer, monthly saves): ROM deployed 36 → 67 (1940.6, peace)
  → 92 (1941.6) → 142 (1943.6) → 145 (1945.6) divisions, "Reserve Divisíon" 50/92 → 97/142;
  `reserves` 80 (1939.6) → 0 (1943.6); `wa_ai_fielded_eq_ratio` 0.55–0.68 from 1942.1 vs HUN
  0.998–1.0 on the same 104 MILs (1945.6: ROM 145 div, HUN 60); 1941.6 the 50 reserve divisions
  read mean org 5.6 with 46 on a front order; `wa_tlm_llr_starving_n` 244. Manpower pool 1.97 M
  and flat: not the constraint. Scratchpad `rom_reserves_diagnosis.md` (six boxes).
- Cause 1, MEASURED (git): `WA_reserves_meets_recruitment_threshold` multipliers 2000/100 (std) and
  1000/50 (SOV) since refactor `2c9028075` (2026-02-05), against its own header 20000/1000 and
  10000/500 and the pre-refactor per-level triggers (`3b711ef39^`: bank 10 needed army > 399 999
  / > 25 000 rifles). Forward walk: no commit in `2c9028075..HEAD` touched those four lines
  (`git log -G`). DERIVED: ROM 1939.6 ≈ 330 k army men clears the loose level-70 bar (339 999) and
  would have stalled at bank 10 under the intended one.
- Cause 2, MEASURED (code): the MIL-tier capacity bars sat inside `WA_reserves_is_expeditionary_only`,
  whose `NOT any_home_area_neighbor_country { has_war_with = ROOT }` term makes the whole trigger
  false in a neighbour war (YUG 1941.4, SOV 1941.6) — the tiers were never evaluated for a
  continental war. `[reserve-quality]` v2 was calibrated on USA/CAN/RAJ/ENG, all overseas wars; the
  "GER 243/107 → open (veto moot, home neighbour at war)" cell recorded that escape as design.
- Change 1: multipliers restored to 20000/1000 and 10000/500 (`WA_reserves_triggers.txt`).
- Change 2: split. `WA_reserves_is_expeditionary_only` keeps has_war / no surrender / no neighbour
  at war / ENG materiel archetype (now AND terms, no OR). New `WA_reserves_is_over_capacity` =
  the three MIL tiers only, no war-state and no surrender term. `deploy_reserves_infantry` carries
  a second factor-0 modifier on it, escaped like the first by `WA_reserves_should_deploy_undersized_army`.
- Walk, ROM (DERIVED from the MEASURED cells): t0 1939.6 36 div / 31 MIL — tier 2 needs > 40, batch
  1 passes (→ 46), restored ladder leaves a bank of ~10 so that is the whole wave; t1 1940.6 46 div
  ≤ 49 MIL → vetoed; t2 1941.6 54 MIL: tier 2 no longer applies, tier 3 needs > 80 → open again
  for whatever bank remains (0 under the restored ladder; under the old ladder the veto alone would
  have capped ROM near 80–90 instead of 145). The ladder is the binding lever for ROM; the veto is
  the guard for a bank that fills anyway (a major's, or a minor grown past 400 k army men).
- Hover residue, accepted: a country at bar+10 has no hysteresis (dump → veto → losses → dump) —
  the same "reserves replace losses" residue accepted for the 30-division bar (`[reserve-quality]`).
- Blast radius, MEASURED (`8bf94908` 1939.6 / 1941.6 / 1943.6, every tag with `reserves` > 0): the
  veto changes exactly one at-war cell, ROM 1941.6 (50 banked, 92 div, 54 MIL). YUG 1939.6 fires at
  peace (10 banked, 22 div / 18 MIL). CHI, every warlord, FIN, GRE hold `reserves = 0`; POL/BEL are
  exiles with 0 divisions; RAJ 1939.6 sits exactly on tier 1 (20 div / 21 MIL, not > 20). CZE (50)
  and VIC (10) are dead tags carrying a frozen bank.
- Regression risk, stated: (a) the peace path (`early_reserve_mobilization_flag`) is now vetoed for
  an over-capacity country — YUG 1939 is the measured case; (b) a collapsing minor
  (`surrender_progress > 0`) stays vetoed until attrition brings it under its tier bar — the exit is
  the field army, not VP loss, chosen (lessons: `surrender_progress` is not a capability test);
  (c) bank sizes are NON-COMPARABLE across this commit: every bank read so far (ENG 40 on
  `5d2a391c`, USA 30, the v2 calibration cells) was measured under the 10×-loose ladder —
  `eng-reserve-partner` probe (i) must be re-based on the bank this ladder yields (ENG needs
  > 399 999 army men for bank 20).
- Closed when: a campaign on this build shows (i) no country under 100 MIL holding `reserves` > 20
  at its war entry unless `has_army_manpower` > the restored bar for that level; (ii) ROM deployed
  ≤ 60 divisions at 1943.6 with `wa_ai_fielded_eq_ratio` > 0.85; (iii) no tier-vetoed country with
  a bank > 0 reads `wa_ai_fielded_eq_ratio` > 0.9 for 6 consecutive months (that would say the
  tiers under-read its industry — the assumption-gone signal named in the trigger header).
- Probes: `var TAG "^reserves="`, `army TAG`, `buildings TAG --match arms_factory`,
  `var TAG "^wa_ai_fielded_eq_ratio="`, `plans.py ROM --templates` (reserve template count).

### hq-role-capture — PARKED (2026-09-04)
- Parked 2026-09-04 (owner decision): slot freed for `coal-prospect-loop`. Readings (1)-(4) below
  remain owed; nothing else changes. Reopens at the same state (SHIPPED-UNTESTED) when pasted.
- Scope: owner question 2026-09-02 ("pourquoi l'IA allemande considere qu'elle a 15 divisions de
  chars lourds ?"). Intended behaviour: an army-HQ division template is never counted as a combat
  role, so the AI's Current-vs-Wanted gap for a real combat role reflects the divisions it fields.
- Symptom, MEASURED (campaign `eaf1d1ea`, saves `GER_1942_08_26_01` and `GER_1943_12_09_22`, owner
  `imgui show ai_division_production` + `plans.py --templates`): GER `heavy_armor` Current = 15.0 at
  1942.8 and 19.0 at 1943.12, equal to its army-HQ division count on both dates, while every real
  tank division sat in `light_armor` / `medium_armor`. Same save 1943.12: SOV reads `heavy_armor`
  4.0 = its 4 real Heavy Tank G divisions, correct.
- Cause, MEASURED (save `division_template` blocks carry a `role="..."` key):
  a template stores a role ONLY when the AI designed it. Every history-authored template - the AOK,
  the SS divisions, the 20-width infantry, the Airborne - stores NONE, and the engine classifies
  those at runtime. Full 1943.12 GER reconciliation: stored roles give infantry 153 / light 7 /
  medium 11 / mountaineers 13 / heavy 0; the runtime pass adds +44 to infantry, +5 to mountaineers
  (SS Gebirgsjager) and **+19 to heavy_armor (the AOK)**, and leaves 16 unclassified (Motorized 6,
  SS Motorized 6, SS Kavallerie 4). 184 + 84 = 268 = `Nr Active Divisions`. The runtime rule itself
  is an ENGINE BOUNDARY - not in any readable file.
- FAILED first attempt, recorded so it is not retried: adding the `hq_role` that WA's
  `replace_path="common/ai_templates"` drops (vanilla `generic.txt` `hq_generic`) CANNOT work. The
  AI never designs an `is_army_hq` template, so nothing ever stores `role="hq_role"` - the owner's
  `imgui show ai_templates` reads "There is no existing template with correct role" on GER AND SOV.
  The role declaration is kept anyway (vanilla declares it, its purpose there is undocumented, and
  `upgrade_prio 0` makes it free); its header now states this measured limit.
- Change (Option B, owner-ordered 2026-09-02): every army-HQ template in
  `history/general/taog_hq_template.txt` now carries FOUR line battalions - the Soviet shape, the
  one the runtime classifier does NOT put in a combat role. 14 blocks rewritten (7 countries x the
  motorized/infantry halves): USA 2->4, SOV 4->4, GER 1->4, ENG 2->4, FRA 3->4, JAP 2->4,
  generic fallback 2->4. Per-country support flavour untouched. `WA_AI_TEMPLATES_hq.txt` target
  count aligned 2 -> 4 for consistency.
- Impact analysis. Reach: every TAOG country with an army HQ, historical and ahistorical alike -
  the gate stays `WA_AI_CONFIG_DIVISIONS_uses_motorized_hq`, no tag or date added. Cost, STATED:
  an HQ division goes from 1-3 to 4 line battalions, so its manpower and equipment bill rises
  (`hq_motorized` = 1200 manpower, 2 combat width each) - GER pays 3 extra battalions x 19 HQs.
  That is the price of the fix and must be read in the next campaign, not assumed negligible.
- Residual risk, ASSUMED: GER's HQ differs from SOV's in TWO ways, line count (1 vs 4) and support
  count (3 vs 1). This change equalises only the first. If GER still reports a non-zero
  `heavy_armor` Current with no heavy tank division, the support set is the remaining lever.
- Verification, owner-reported PASS 2026-09-02 ("ca a marche") - reported verbally, the panel
  numbers were NOT pasted, so the subject stays SHIPPED-UNTESTED until reading (3) below (which
  is save-visible and needs no console) is attached. Readings still owed:
  (1) `imgui show ai_division_production` GER - `heavy_armor` Current equals the number of divisions
  whose template actually contains `heavy_armor` battalions (0 or 2, not 19);
  (2) same screen on one infantry-HQ country for the `hq_infantry` branch;
  (3) a save shows every `is_army_hq` template with four line battalions and no `role=` key -
  save-visible, no console needed;
  (4) boot test - the history file parses only at launch.
- Reading (3) PASSED 2026-09-04 (`5d2a391c`, build commit `91c0f4287` confirmed live; `eaf1d1ea`
  excluded — its last save predates the fix by ~3 minutes): MEASURED at 1944.6, direct read of the
  top-level `division_templates={}` block — all six checked army-HQ templates (GER
  Armeeoberkommando, ENG Army HQ, USA Field Army HQ, SOV Shtab Armii, JAP Gun Shireibu, FRA
  Quartier General d'Armee) carry exactly 4 line battalions and no `role=` key, matching
  `history/general/taog_hq_template.txt` exactly. Readings (1)(2)(4) (owner
  `imgui show ai_division_production` + boot test) remain owed.
- Closed when: readings (1)-(4) are pasted here and pass, OR (1) fails and the support-set lever
  ships under this slug, OR the owner accepts a written no-fix ruling.

### armor-prod-category — PARKED (2026-09-04)
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build through `cddb2f605d`, normal = historical difficulty DERIVED): NOT MET. Original criterion MET (GER 224 armour factories of ~530 at 1941.6); GER medium SPAA 0/12 and medium TD 0/10 at 1942.7; fielded/(fielded+need) under 0.8 on 4 of 5 majors (GER medium SPG 0.01, ENG light TD 0.00, JAP medium SPAA 0.00, ITA medium inf-support 0.06; main chassis USA light 0.34) - DERIVED from the report. Note: the section's 60/60 weights are stale, the build runs DEFAULT 100 / GER top-up 35.
- **2026-09-19 — GER armour category top-up shipped, owner order ("ajoute un factor de 60 pour les
  armor en plus de `WA_AI_PRODUCTION_DEFAULT_armor_category_push` pour GER"). Code ships under a
  PARKED subject (`armoured-waves` precedent 2026-09-10): the OPEN list is already at 9 against a
  limit of 4, so no slot could be freed for it. The behaviour is UNVERIFIED.**
  - Owner symptom, their reading: GER never reaches its wanted armoured-division count because too
    few factories sit on tanks.
  - New file `common/ai_strategy/WA_AI_PRODUCTION_COUNTRY_GER.txt` — the hand-written Country-layer
    home that `WA_AI_PRODUCTION_COUNTRY_GER_TANKS.txt`'s GENERATED header already pointed at and
    that did not exist yet. One block, `WA_AI_PRODUCTION_COUNTRY_GER_armor_category_top_up`:
    `allowed = { original_tag = GER }` (Country-file addressing, legal), `enable =
    { WA_AI_PRODUCTION_armor_category_push = yes }` — the SAME decision trigger the DEFAULT push
    reads, so the top-up can never be armed while the base push is not — and
    `ai_strategy = { type = equipment_production_factor id = armor value = 60 }`.
  - **ASSUMED, and it is the whole load-bearing assumption**: two entries of the same `type` + `id`
    from two different strategy blocks SUM, giving GER 160 against every other armour country's
    100. Additivity per id is MEASURED only for `role_ratio`
    (`WA_AI_PRODUCTION_armor_budget.txt` header); no engine doc states it for
    `equipment_production_factor`. Killing read: a save where GER's armour lines request no more
    factories than on a build without this file — then the entries do not sum, one wins, and the
    lever is inert.
  - **DERIVED, stated because it bounds what this can achieve**: the last reading (`5d2a391c`,
    2026-09-04) had GER's tank lines at `active == requested` (151/152 at 1941.7). A factor raises
    `requested`; it cannot raise `active` past the free factory pool. If the pool is already
    saturated, this converts into rank in the engine's list order and nothing more — the
    `air_factory_balance` 70 of 1939.2-1941.6
    (`World_Ablaze_production_air_strategies.txt`) is then the next lever, not a bigger factor.
  - Scale, **MEASURED** (mod files, this session): `medium_armor_battalion_line` needs 25
    `medium_tank_chassis` (`common/units/armor_tanks.txt:121`); the medium ladder runs 6/7/8/9/10/12
    such battalions, i.e. **150-300 chassis per division**. `max_military_factories = 75` is per
    production LINE, not per archetype (install `common/units/equipment/_documentation.md`), so it
    is not a ceiling on the category — the AI runs several chassis lines in parallel.
  - Ratchet, justified widening: `check_ai_layers --update-baseline` raised LAYER4-NON-DECISION
    **338 → 339**. The one new occurrence is this block reading
    `WA_AI_PRODUCTION_armor_category_push`, a trigger whose name carries no `_should_`/`_can_` verb
    and whose existing reference from `WA_AI_PRODUCTION_DEFAULT_armor_category_push` is already
    frozen debt. Copying the shape of the frozen block beside it is the same trade this subject
    took on 2026-09-01. The debt-RETIRING alternative — renaming the trigger to
    `WA_AI_PRODUCTION_should_push_armor_category` across its 11 sites (definition, DEFAULT block,
    8 negations in `WA_AI_PRODUCTION_maintenance_triggers.txt`, `WA_TEST_maintenance.txt`) — was
    not taken: it is a rename of a shared gate well outside the owner's ask, and it is offered as
    its own follow-up.
  - Checker state, reported as found: `check_constants.py` exit 0. `check_ai_layers.py` and
    `check_worklist.py` both exit 1 on **pre-existing** errors that this change neither caused nor
    touches — NAME-COLLISION `is_strategic_chromium_exporter` (present in HEAD,
    `WA_AI_RESOURCE_NEEDS_triggers.txt` vs `WA_AI_CONFIG.txt`), the 9-subject WIP overflow, and
    three stale `SHIPPED-UNTESTED` subjects.
  - Verification OWED: **boot test** — a new `ai_strategy` block parses only at game launch.
    Then, on a GER save at war, the armour lines' `requested` totals against a build without this
    file; and the reading this subject actually wants, wanted-vs-fielded armoured divisions.
- 2026-09-09 `[air-budget]` phase 3 moves the arbitration this subject measures: the air category
  factors are now ONE block per type at 100 (fighter was 25, the other bomber lines summed their
  per-line 100s), so the air pull against `armor` 60 changes. The "tank share of military lines vs
  4aeb8327" baseline is re-cut on the first campaign after that commit before any verdict here.
- Parked 2026-09-04 (WIP limit, `modern-chassis-tier` re-enters). Code SHIPPED `eefd8b5ea`; its only
  exit is the campaign probe below (three post-fix runs read so far: `d8467fcf`, `5de66942`,
  `5d2a391c` — variants up on GER/SOV/JAP/ITA, run-to-run noise ±0.1-0.3, no verdict yet). Unpark
  when a run is scored against the Closed-when line.
- Slug renamed from `armor-prod-war-floor` on the owner's 2026-09-01 instruction to drop the
  chassis floors: the subject's mechanism is now the `armor` CATEGORY demand factor, and the
  code markers read `[armor-prod-category]`. Everything below the rename is the original
  measurement chain, kept because it is what motivated the change.
- Scope: owner request 2026-09-01 ("les pays investissent trop peu sur leurs besoins blindés —
  augmente le focus industriel sur la prod de matos, pas le besoin en divisions"). Intended
  behaviour: a country at war whose armour role is open keeps a wartime-sized share of its
  military industry on the medium-tank line instead of letting the engine's deficit heuristic
  pull it onto small arms.
- Symptom, MEASURED (campaign `4aeb8327`, GER, production-line parse + `stock.py` + `tlm`):
  tank lines fully funded in all three saves (`active = requested` — the bound is the engine's
  perceived NEED, not allocation); tank factories FALL 76 (1941.5) → 61 (1941.9) while
  military lines grow 492 → 518 and small-arms lines surge 106 → 156 — the pull lands exactly
  at Barbarossa's opening; tank share 15.4 % → 11.8 % of military lines; fielded armour 10 of
  220 divisions (4.5 %) against a 20 % role budget; the peace floor (15, band 150-399) does
  not bind (GER runs 46-59 above it).
- Change (this entry): wartime floor tiers — `WA_AI_PRODUCTION_tank_min_factories_medium_war`
  (150-249, floor **30**), `_medium_high_war` (250-399, floor **45**), `_large_war` (400+,
  floor **60**); peace triggers gain `NOT = { has_war = yes }` so tiers are exclusive. The
  medium band is split at 250 (lessons repair) so no floor exceeds ~20 % of its band's low
  edge — `equipment_production_min_factories_archetype` ignores availability (vendored
  `documentation.info`), which is also why the small band (<150) keeps its single 5-factory
  floor at war. During a small-arms deficit the floor outbids the deficit heuristic by design —
  that is its purpose — and coexists with the infantry-12/truck-10 floors: worst case at a
  band's low edge, all floors together hold ≤ ~35 % of the military base. Plus
  `equipment_variant_production_factor medium_tank_chassis` **75 → 150** in
  `WA_AI_PRODUCTION_build_medium_armor`. ASSUMED (doc-stated only, `documentation.info:485-493`;
  the lessons log records that file's prose being wrong once on production semantics): value =
  % increase of the perceived needed factories, and stacking with `focus_on_medium_armor`'s
  +75 on the same id is additive (225 total). Owner verification below is what upgrades this.
- Cadence walk (war-start flip): t0 declaration of war — peace tier's enable goes false
  (`abort_when_not_enabled` retires it), war tier arms the same evaluation; t1 next engine
  production reallocation — medium line ≥ 45/60, the 59→46 slide becomes impossible while the
  floor binds; t2 peace — tiers swap back, floor returns to 15/30. A major ground under 150
  military factories falls out of both upper bands into the small tier automatically (band
  terms unchanged), so a capitulating industry is never forced to hold 45 tank factories.
- Ratchet, justified widening: `check_ai_layers --update-baseline` raised
  LAYER4-NON-DECISION 330→333 and NUMBER-LEAK 351→356 — the war twins copy the shape and
  band literals of the six frozen-debt floor triggers beside them; renaming only the twins or
  extracting bands only for them would split the family's style without retiring its debt.
- Stockpile interplay, ACCEPTED surplus: the medium stock already grows (1.7k→3.1k) while
  training pace limits fielding, and a need-blind floor plus a bigger factor will grow it
  faster. Accepted because (a) while wanted divisions ≫ fielded (39 vs 15, ≈14k tanks of
  unfilled demand at ~600/division) the "surplus" is a real queue buffer — equipment on hand
  is what lets the engine put more divisions in training at once; (b) once the gap closes, the
  war floor's residual (30-60 factories) is wartime attrition-replacement capacity. If a
  campaign shows a five-digit medium stock with the wanted-gap closed, the floor is feeding a
  pile nobody drains — that reading retires or shrinks the war tiers.
- Verification OWED, owner (upgrades the ASSUMED factor semantics): live game with a
  medium-focus major, `imgui show ai-division-production` / production tab — the medium line's
  requested factories visibly jump when the 150 build loads vs the 75 build, confirming the
  engine honours the value and the +75 stack. Campaign probe (floors/factors do not serialise,
  production lines do): a save with a major at war shows its medium-tank-chassis line(s) at
  ≥ its band floor (30 / 45 / 60), and across the war-opening saves the tank-factory total no
  longer dips below the floor; secondary read: tank share of military lines rises vs the
  4aeb8327 baseline (15.4 % / 11.8 % / 13.4 % at 1941.5/1941.9/1942.1). Boot test owed with
  the next batch (new ai_strategy blocks parse only at launch).
- **ADDENDUM 2026-09-01 (owner, screenshot GER 1 June 1941): floors dropped, category factor in.**
  New MEASURED evidence changes what the lever must be. GER at 498/498 military factories, all
  allocated: guns 249, tanks **85**, planes 164. Its tank lines REQUEST 107 and are served 85
  (Panzer III L 60/75, Panzer IV F 21/26, StuG 3, Flakpanzer 1, Panzerjäger 0/1, a second
  Pz III L line 0/1). Two separate gaps against the owner's 140-factory target: the demand is
  33 short, and 22 more are lost in the allocation because the pool is saturated. DERIVED, and
  it retires the previous entry's lever: the war floor for the 400+ band was 60 on
  `medium_tank_chassis` while GER already ran 81 (Panzer III + Panzer IV are both medium
  chassis) — a **no-op for the country it was written for**.
- Cause of the allocation half, MEASURED (script): the air strategies carry TWO levers — a
  category `equipment_production_factor` (25-100 on fighter / cas / interceptor /
  tactical_bomber) AND a per-variant factor (100-200 on airframes) — while
  `WA_AI_PRODUCTION_DEFAULT_tanks.txt` carried only the per-variant factor. Tanks competed with
  one weapon out of two.
- Change (this entry): **lever A only, floors removed.** New OBSERVATION-free gate
  `WA_AI_PRODUCTION_armor_category_push` (tanks enabled + `use_armor_templates`, no industrial
  bands — a factor scales the engine's own need, so it needs none) driving
  `WA_AI_PRODUCTION_DEFAULT_armor_category_push`:
  `ai_strategy = { type = equipment_production_factor id = armor value = 60 }`. `armor` is an
  equipment CATEGORY (`common/script_enums.txt:132`), so one entry covers every chassis plus the
  assault-gun / TD / SPAA / infantry-support variants — exactly the owner's "chars / variantes
  spécialisées" scope. DELETED with it: all six `medium_tank_chassis` floors (peace 5/15/30 and
  the war tiers 30/45/60 shipped hours earlier) and their six band triggers. The
  `mechanized_equipment` floors are untouched — they are not a tank chassis.
- **REGRESSION RISK, stated because the deletion causes it (AGENTS principle 3e).** The floors
  existed for a measured failure: campaign `9be92c89`, USA slid 116 → 25 tank factories on a
  GROWING industrial base and JAP ran 2-4, because tank archetypes had ranking factors but no
  minimum allocation. Nothing now protects that case: a factor multiplies a need the engine
  computes, so a country whose computed need collapses to near zero gets 60 % of near zero.
  The owner accepted this trade explicitly ("en retirant les planchers chassis"). The probe
  below is what would catch a recurrence; restoring the peace tier is a one-block revert.
- Stacking, ASSUMED: the category factor (60) and the per-variant `medium_tank_chassis` factor
  (150, kept from the previous entry) apply to the same lines. No engine doc states whether a
  category and a variant factor sum, multiply, or one wins. `documentation.info` is the only
  source for the factor semantics at all, and the lessons log records that file's prose being
  wrong once on production semantics.
- Ratchet: `check_ai_layers --update-baseline` LOWERED LAYER4-NON-DECISION 333 → **328** and
  NUMBER-LEAK 356 → **347** — below where both sat before the war-floor entry (330 / 351),
  because six band triggers with their `num_of_military_factories` literals are gone and the
  one replacement trigger carries none.
- Verification OWED (unchanged in kind, new in target): the owner's own reading is the criterion
  — GER at ~500 military factories should show **~140 factories on tanks + specialised variants**
  in the production window, against the 85 measured at 1 June 1941. Save-side: the tank lines'
  `active` and `requested` totals, per class, at 1941.1 / 1941.7 / 1942.1. Boot test owed (new
  `ai_strategy` block, parses only at launch). If the campaign shows tank lines running BELOW
  their requested factories, the bound is allocation, not demand, and lever A is the wrong tool —
  that reading brings back a floor, this time on the `armor` category rather than one chassis.
- **ADDENDUM 2026-09-02 (owner: "les stratégies de production ne suivent pas le besoin" —
  variants first).** MEASURED, campaign `8c42d288` (63 monthly saves 1939.9→1944.11, 7 majors,
  save parse — Armour Ledger): the MAIN chassis runs full or in surplus (GER medium
  fielded/need 0.89 with stockpile 1.2× need, light 0.96 / stock 2×; USA medium 0.97; JAP
  0.91) while EVERY specialised variant of EVERY major sits in field deficit — GER StuG 0.56,
  light SPAA 0.41, medium SPAA 0.57, medium TD 0.66; ENG medium SPAA 0.30; USA medium SPAA
  0.45; ITA medium SPAA 0.52; JAP medium SPG 0.21. Correction to the previous addendum:
  `stock.py` sums stockpile + divisions + training queue; GER 1942.1 real stockpile of medium
  chassis is 479 (fielded 3 267 of 3 268 need, 516 in training), not 4 131 — the medium line
  was full, the variants starved. Two causes, MEASURED in code: (1) the variant factors were a
  fraction of the chassis factor (medium 150 +75 focus against SPAA 25 / StuG 45 / TD 60 /
  light SPAA 15), so the engine's template-proportional need was distorted a second time toward
  the chassis; (2) the variant gates read the armour ROLE — `build_light_armor_spaa` required
  `use_light_armor_templates`, false for everyone after 1940.1.1
  (`WA_AI_CONFIG_switch_from_light_to_medium_armor`), while the medium templates 6104 / 6106 /
  6109 / 6111 / 6112 / 6115 carry a LIGHT SPAA / SPG / infantry-support company — GER 1942.1
  on 6109 had no armed strategy for the SPAA its template demanded (2 factories, fill 0.15).
- Change (this entry, owner-directed: existing triggers + weights, no scripted computation, no
  factory floor): **parity rule** in `WA_AI_PRODUCTION_DEFAULT_tanks.txt` — every variant of a
  class carries its chassis factor (light 45, medium 150, heavy 60, modern 90), the three
  `focus_on_<class>_armor` blocks apply to the whole class (chassis + variants) instead of the
  chassis alone, and the duplicate heavy-assault line inside `build_heavy_armor` is dropped (it
  stacked to 90 with `build_heavy_armor_assault`). Values stay literals: `@` inside an
  `ai_strategy` payload is unverified (no vanilla or Expert AI file uses it) and `constant:` is
  not resolved there — parity is a stated rule in the file header, checked by eye.
  The modern infantry-support block stays commented as before:
  `WA_AI_TEMPLATES_has_modern_inf_support_unlocked` is an empty `OR` (no modern infantry-support
  tech exists, MEASURED `WA_AI_TEMPLATES_triggers.txt:1654`), so arming it would push an
  archetype nobody can build. Vanilla's own uses of this factor type sit in −100..60 (MEASURED,
  install `common/ai_strategy/*.txt`); WA now stacks up to 150 + 75 + 60 on the medium class —
  ASSUMED the engine honours the > 100 regime, nothing recorded either way.
  **Component gates** in `WA_AI_PRODUCTION_tanks.txt` — the 19 variant triggers read
  `WA_AI_TEMPLATES_use_<class>_<variant>_armor`, the very term the template ladders use (armour
  templates on + unlock), never the role. One narrowing to name: the assault-gun component
  triggers close on ANY lower-class SPG unlock (`WA_AI_TEMPLATES_triggers.txt:409`, `:416-417` —
  medium assault off once light OR medium SPG is researched, heavy assault off on light / medium /
  heavy SPG), where the old production gate closed only on the same-class SPG; this follows the
  template, which stops fielding the assault gun at the same point, so gate = demand. Chassis
  triggers, the light-support run, the category +60, mechanized blocks and floors: unchanged.
  DERIVED from `documentation.info` (factor = % of perceived need): a factor on an archetype no
  fielded template needs multiplies zero — the wider gates cost nothing.
- ASSUMED: `max_military_factories = 75` on every armour archetype (`tank_chassis.txt`) caps a
  line's request whatever the factor — the medium chassis already sat at 75 requested on
  `8c42d288` 1942.1, so the parity raise moves the VARIANTS, not the chassis; category and
  variant factors stack additively; under a saturated factory pool the
  engine serves lines in list order (GER 1942.1 StuG 8 of 11 requested, list position 13) — a
  larger variant request raises the variants' rank in that arbitration, which is the only
  save-visible mechanism left for them; if the next campaign shows variant lines still under
  their requested factories, the bound is allocation and this lever is spent.
- Verification OWED: boot test (ai_strategy parses at launch); next cloud campaign, Armour
  Ledger on its saves — every variant of GER/ENG/USA/ITA/JAP with need > 0 reaches
  fielded/need > 0.8 within 24 months of first need while the main chassis stays > 0.85; GER
  1942: StuG and SPAA lines at or above their requested factories.
- 4th post-fix reading, 2026-09-04 (`5d2a391c`, build commits `f5c342451`/`4c214b0ad`/`eefd8b5ea`
  confirmed live): MEASURED GER tank-family production lines (active/requested factories):
  257/283 @ 1941.1 (459 total mil factories), 151/152 @ 1941.7 (494 total — the ~500-factory
  bracket the original criterion names), 118/118 @ 1942.1 (548 total), 319/320 @ 1944.6 (655
  total) — every checkpoint runs at or within 1 factory of its own requested total, i.e. no
  starved tank-family line on this campaign; GER 1942.1 StuG-analog 38/38, medium SPAA 4/4, both
  AT requested (satisfies the GER-1942 clause of the `8c42d288` reading verbatim). Criterion (a)
  (~140 factories on tanks+variants at ~500 total) reads 151/152 at 494 total — above target.
  Caveat, stated honestly: this is an ALLOCATION proxy (active==requested), not the fielded/need
  ratio the Closed-when line actually asks for across GER/ENG/USA/ITA/JAP — `military_lines`
  carries no `num_needed` field, so the Armour Ledger fielded/need metric used in the `8c42d288`
  addendum was not re-derived this session. Still no verdict: the multi-country
  fielded/need > 0.8 reading remains the open half of Closed-when.
- Closed when: the campaign reading above holds on one cloud campaign, plus the original
  criterion (a major at ~500 military factories running ~140 on the armour category by mid-1941).

### bof-commonwealth-posture — PARKED (2026-09-02)
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build through `cddb2f605d`, normal = historical difficulty DERIVED): NOT MET. Code in build, mechanism intact after posture-v3. P1 FAILS: RAJ 4 + AST 3 front divisions stand in Gabès (665, held by FRT) at 1940.4/5/6 on orders created 1939.10.12, facing an ITL not yet at war; Europe leg clean. P2 PASS (9617/9618 manned, RAJ 3-6 / ENG 1+1). P3 trivially PASS (no RAJ Kuwait order). P4 PASS (no Suriname order). Owner imgui on RAJ still owed.
- Parked 2026-09-02 (WIP limit, `light-support-conversion` re-enters on an owner order; parked by the
  agent as the oldest OPEN subject with no console run pending — owner may swap). State at parking:
  OPEN — campaign `a2ad5f20` scored, Leg C PASS, Leg B mechanism PASS / Kuwait unsolved (options a-c
  owed to the owner), Leg A FAIL with root cause measured (Maghreb held by FRM/FRN/FRT subjects)
  and repair unshipped; the `imgui show ai-strategy` ENG sizing read is still owed.
- **Campaign `a2ad5f20` scored 2026-08-31** (cloud, BHU observer, 117 monthly saves 1936.2-1945.10,
  unbranched, difficulty normal = Historical). **BUILD CONFIRMED LIVE by positive control**: ENG's
  `protect_home_THEATRE` siblings (102 orders on 118/116/336) present while state 309 appears in
  ZERO ENG orders of either class in all 8 sampled saves, ENG at war — the deletion is in. Sequence
  near-historical (war 1939.9.20, Italy DoW 1940.6.5, France 1940.6.16, Barbarossa 1941.6.22.11,
  Pearl Harbor 1941.12.11, Torch 1942.10.1, D-Day 1944.6.7). Commonwealth armies grew normally
  (ENG 37→101, RAJ 49→47 peak 56, AST 10→22, SAF 1→18); ENG ends holding 75/77 states. No
  catastrophic regression anywhere.
- **Leg C (tripwire) — PASS on mechanism.** Both orders created **1939.9.22 (RAJ) / 1939.9.29-30
  (ENG)**, i.e. ~8.5 months before the Italian DoW, against "days to three weeks" before the
  widening. Frontier manned throughout the BoF (East Africa 7→12 divisions 1939.12→1940.5, Egypt
  +Libyan border 9→13), and the orders retire correctly at the Italian entry, converting to front
  /invasion (East Africa 9→22 at 1940.7). Outcome roughly historical: British Somaliland lost
  1940.7 (historically Aug 1940) but **retaken by 1940.10** vs March 1941 historically; AOI main
  position collapses 1941.8→1941.12 (historically Nov 1941), a 2-3 province rump surviving to
  1944.3. Open sizing question, NOT resolved: ENG schedules only **1-2** divisions per tripwire
  order against RAJ's **5-6** — a ratio is not recoverable from a save, so whether ENG's 0.12 is
  being consumed elsewhere needs `imgui show ai-strategy` on ENG, not another campaign.
- **Leg B (Gulf intent term) — PASS on mechanism, the Kuwait problem is UNSOLVED and the lessons
  reviewer's CONFLICT is now MEASURED.** Intended half works: IRQ carried **no wargoal and no
  justification** against ENG through 1941.4 (probe `section IRQ diplomacy --grep "wargoal|justif"`
  returns zero lines; positive control — GER/ITA/SOV all return blocks on the same save), so RAJ's
  Kuwait order scheduled **1-2** divisions instead of the surge's ~6-7. But the (f) table's ASSUMED
  premise — "the coup path carries war/wargoal before the surge matters" — is **FALSIFIED**: IRQ
  went neutral→war on **1941.4.24** with zero warning in the wargoal/justification channel, so the
  surge can arm at most 23 days before the shooting. Kuwait fell: controller GER already in the
  **1941.6.1** snapshot (baseline `8c0fea4c`: GER by 1941.9.20), recovered permanently 1943.3.
  Two different campaigns are NOT an A/B, so the 3-month difference is not attributable — what IS
  attributable is that the intent term cannot deliver force in this case. Options for the owner:
  (a) restore the massing→surge path but scoped to a masser that is not ENG-guaranteed / not a
  subject, (b) size the surge on the approach force rather than on intent, (c) accept the fall.
- **Leg A — FAIL, root cause MEASURED, my bug.** The African brake never covered the ground it was
  written for: **the Maghreb is controlled by French SUBJECTS — FRM (Morocco), FRN (Algeria), FRT
  (Tunisia) — not by FRA** (`control` over the 10 Maghreb states, all five BoF saves: FRM 4 / FRN 3
  / FRT 2 / FRA 1, no province-label disagreement). `WA_AI_MILITARY_is_western_bulwark_african_ground`
  reads `CONTROLLER = { WA_AI_CONFIG_MILITARY_is_western_european_bulwark }` = `original_tag = FRA`,
  which matches only state 1061 Bizerte. **Gabès (665) is CONTROLLED by FRT** — the claim is kept on
  control, not ownership, because the two diverge exactly in the Vichy/Torch window this leg avoids;
  never in the set. Result:
  **5-7 dominion divisions front-ordered at Gabès in every pre-fall save** (1939.12: AST 2 SAF 2 RAJ 3;
  1940.6: RAJ 4 AST 1 CAN 1), clearing only after the capitulation. Fix shape: the archetype must
  cover the bulwark's BLOC (add `is_subject_of` the bulwark), the same shape
  `WA_AI_MILITARY_is_french_africa_flank_quiet` already uses for Vichy. Same defect on a second
  front, out of v1's reach by construction (`is_on_continent = africa`): RAJ holds **front-ordered
  divisions inside the French Syrian mandate** — Halab 3 + Deir-az-Zur 1 at 1940.5, Rif Dimashq 1
  at 1940.6 (Levant controller **FRS**, also a FRA subject — same defect, second theatre).
- **Leg A repaired 2026-08-31 (owner order "vasy corrige"), v2 in the working tree.** New CONFIG
  archetype `WA_AI_CONFIG_MILITARY_is_western_european_bulwark_bloc` = the bulwark OR
  `OVERLORD = { bulwark }` — read through OVERLORD (18 existing uses in this repo) so it follows
  the archetype instead of naming a second tag; the state trigger is renamed
  `_is_western_bulwark_colonial_ground` and its geographic term widened from
  `is_on_continent = africa` to `NOT = { is_on_continent = europe }`, which picks up the Levant
  and keeps the metropole to the european leg so no state is vetoed twice. Verified before
  writing, not assumed: `relations 1940.5_May --tag FRA` lists subjects **FRC FRI FRJ FRM FRN FRO
  FRP FRS FRT FRV FRW**, and `control 554,680,677,901,553,665,458 1940.5_May` reads FRS 4 / FRT 2
  / TUR 1 — so both theatres resolve through OVERLORD.
- **Both reviewers ran on v2; both returned blocking items, all applied before commit.**
  Architecture CONFLICT (ECONOMY 2.4 rule 4, a veto reaching a homeland defender): the bulwark's
  own colonial subjects have NON-European capitals (MEASURED: FRM 461, FRT 458, FRS 554) and are
  Allies members through their overlord, so they passed the brake's audience and v2's first draft
  would have vetoed them off **their own soil**. Fixed in the control panel, not the block:
  `_is_overseas_guest_refused_by_bulwark` now also excludes the bloc. Lessons CONFLICT (the R34
  shape — a situational suppression whose only exit is a French event chain, while `NOT europe`
  handed it Indochina): fixed by bounding the geography to `africa` + `middle_east`. Also applied:
  `is_subject = yes` guarding OVERLORD (the only shape the repo's own WA_AI precedent uses), the
  (g) sentence in the `_bloc` header, and the two stale honesty claims (block `policy:` line and
  `WA_AI_MILITARY_SYSTEM.md` §24) re-worded to state the exclusion that actually shipped.
- **(f) walk of the colonial leg, per theatre and per phase** (the bound claim the lessons review
  required). Audience at every phase = overseas Allies guests **minus the bulwark bloc**.
  t0, war start with the gate closed: covered set = Maghreb (FRM/FRN/FRT) + Levant (FRS) ground the
  bloc CONTROLS; RAJ/AST/NZL/CAN/SAF refused there; Indochina, the Caribbean and the Pacific are
  outside the set **by continent**, so no veto exists there at any phase. t1, `fall_of_france` /
  bulwark capitulated / disjointed idea shed / non-historical difficulty: the gate opens and the
  whole block, colonial leg included, stands down — Torch and Vichy fronts are never touched.
  t2, the ahistorical branch where neither t1 term ever fires and Japan enters: the leg stays armed
  but still only over africa + middle_east, so the Asian fronts the dominions must hold are
  unreachable by it — this is what closes the R34 exit concern. Residual, accepted: while the
  bulwark still stands, a guest wanting to defend the bloc's Djibouti or Levant ground is refused,
  which is the rule the brake exists to state.
- **Leg B closed 2026-08-31 (owner order: "le signal idéologique avec le délai le plus long").**
  The premise the lessons review called CONFLICT is now not merely falsified but explained:
  **Iraq can NEVER hold a wargoal against ENG.** MEASURED in script — `IRQ_anglo_iraq_treaty`
  (`common/ideas/iraq.txt`) carries `rule = { can_not_declare_war = yes }`, and the focus
  `IRQ_the_habbaniya_incident` (`common/national_focus/iraq.txt`, `ai_will_do` 100 gated
  `date > 1941.3.11`) fires `irq_armor.805`, which removes the idea and `declare_war_on ENG` with
  `generator = { 656 }` in the SAME tick. Kuwait is not coveted — the war is fabricated around it.
  Every alternative tell (faction membership, loss of the ENG guarantee, loss of the treaty idea,
  the habbaniya flag) changes on the war day at **zero lead**; MEASURED campaign chain:
  `IRQ_dreams_of_iraq` 1940.4.4 → fascism 33 % (1940.9) → 43.15 % (1941.1) → 55.15 % (1941.3) →
  government flips ~1941.3.20 → war 1941.4.24. Fix: `_gulf_approach_massed`'s intent OR gains
  `WA_AI_MILITARY_is_in_an_enemy_ideological_camp` — the masser already governs by, or polls above
  0.45 for, the ideology of a power ENG is fighting. That is the longest-lead signal available
  (~2 months vs ~35 days for the government flip alone), it is tag-free and setup-agnostic, and
  0.45 is the same bar the seizure of power is itself gated on. **Neutrality is deliberately not
  enumerated** (unlike the Italian-entry pair, which asks whether two named majors align): it is
  the absence of a camp, and enumerating it would re-create the original false positive by reading
  every neutral neighbour's home army as hostile. Verification for the next campaign: on a save
  between the 0.45 crossing and the Iraqi declaration, RAJ's Kuwait order carries the 0.15 sizing
  (~7 divisions), and before that crossing it still carries 1-3.
- **Leg A1 re-diagnosed and extended 2026-08-31 (owner order: "je veux 0 sur la période voulue").**
  The earlier reading — "-100 is not a full veto" — was WRONG, or at least unproven: the residual
  has a simpler cause. MEASURED per-division attribution (`plans.py --where/--armies/--fronts/
  --oob`, 4 saves, closure test 12/12 PASS, no army-group inheritance, `NO_ORDER`/`UNATTACHED`
  absent): the 7 sightings are **4 front + 3 not-a-front**. The 4 are ONE order — RAJ Army 10,
  front instance 68, path Alsace-Lorraine + **Moselland + Baden + Württemberg**, i.e. straddling
  `france` and **`germany`**, and NO block in `common/ai_strategy/` put a negative
  `front_unit_request` on `germany` for a dominion. **Fix, after the owner asked whether the Raj
  could simply be kept out of Norway and Tunisia too — it can, and that is the better question:
  the five french area keys are REPLACED by one
  `state_trigger = { WA_AI_MILITARY_is_european_ground_barred_to_guests }` at -100.** An enumerated area list is always one theatre short — the measured leaks were a Rhine
  front in `germany` and Norway staging in `scandinavia`, neither named, and the Winter-War
  expedition to Finland is the same shape waiting to happen — and a per-state test also settles a
  front whose path straddles two areas, which was the open engine question. One targeting key, so
  no double-count and no value past the E2 floor. **Deliberately NOT mirrored into the RAJ Country
  veto**: that block's gate is `has_war = yes` alone, so it would be permanent and would keep
  Indian divisions out of Europe in 1944-45; the faction brake stands down at `fall_of_france`.
  The Tunisia half of the owner's question is already carried by the colonial leg (Gabès is FRT).
  The other 3 sightings are unreachable by ANY front lever and are not defects:
  AST Nord-Pas-de-Calais + RAJ Vlaanderen are on **Norway** army orders (and both states are
  German-controlled at that date), CAN Provence is on a **Tunisia** order, and the RAJ Provence
  "buffer" is assigned to our OWN Egyptian tripwire (order 9618, states {452,960}) sitting at the
  Marseille port en route — cutting it would re-open the Libyan frontier §20 exists to man.
  Bucket (d) expeditionary lending is EMPTY with a positive control (JAP←PGC 6-9 divisions lent in
  the same campaign, so the mechanism is live and the dominions simply never entered it).
- **Literal zero is not reachable and the probe was wrong to ask for it.** A division crossing a
  province cannot be forbidden by any `ai_strategy` type, so a `--where` headcount will always show
  transit. The probe now counts FRONT ORDERS whose path lies in France/Benelux/the Rhine
  (`plans.py --fronts` + `--armies`), which is the thing the brake can actually control.
- **(f) walk of the european leg — prevented is not evacuated, and the honest claim is weaker than
  "4 of 7 disappear".** t0, the block arms (guest at war, gate closed): the -100 lands on every
  European state at the front **except soil the mission owner OWNS** — its islands, Malta,
  Gibraltar, Cyprus — which stays defensible by the whole Commonwealth. t1, next AI
  front-reassignment tick: the request for those fronts is suppressed, so no NEW dominion division
  is asked for. t2, next monthly save: **whether RAJ's
  existing Army-10 Rhine order dissolves or merely stops being reinforced is UNKNOWN** — the
  lessons-log rule for the sibling case (`garrison` negative) is that a negative PREVENTS, it does
  not EVACUATE, and there is no measurement either way for `front_unit_request`. So the defensible
  prediction is "no new dominion front in Europe", not "the existing one vanishes"; if the campaign
  probe shows the order surviving, the remaining lever is a `put_unit_buffers` catcher parking the
  refused guest at home (the §23 mechanism, MEDIUM risk, not shipped). **ASSUMED, source-labelled:**
  "-100 is a full veto" is `WA_AI_MILITARY_ECONOMY.md` §3 E2, a NORMATIVE repo rule, not an engine
  measurement — nothing in the log settles it empirically.
- **Sea Lion carve-out (owner catch 2026-08-31, "ajouter une exception pour le royaume uni en cas
  de sea lion" — and the trigger renamed with it).** The British Isles ARE European ground, so the
  continent key as first written would have vetoed the whole Commonwealth off the defence of
  Britain: the ECONOMY 2.4 starvation shape, reachable precisely by compounding it with risk (1)
  below. `_is_european_ground` → `_is_european_ground_barred_to_guests`, now excluding
  `WA_AI_MILITARY_is_mission_owner_soil`. The old name was also simply wrong — it read as a
  geography fact while the trigger encodes a policy. On the historical path `fall_of_france` opens
  the gate long before any landing, so this is insurance for the ahistorical branch, not the common
  case. **OWNER only, and the CONTROLLER disjunct was dropped in review**: the first draft carved
  out ground the mission owner merely OCCUPIES, which un-barred an ENG-occupied Norway or a
  liberated bridgehead — the exact continental soil the gate exists to keep guests off, reachable
  in the very branch this insurance targets. Owner survives an occupation, which is the case that
  matters. Verified rather than assumed (the trap that made the colonial leg inert): the British
  home states read `owner = ENG` in `history/states` and ENG 9/9 by state and 46/46 by province in
  the 1940.6 save — no subject-tag layer like the Maghreb's FRM/FRN/FRT. The carved set is the
  owner's whole European holding, **not the Isles alone**: Malta 116 and Gibraltar 118 are
  `owner = ENG` (MEASURED), and the review adds Cyprus 183 — a Levant-theatre state the colonial
  leg's `middle_east` bound does not reach. Two residuals accepted: an ANNEXED Britain (owner no
  longer the mission owner) would leave guests barred from liberating it, and a non-British guest
  owning European soil — a US bridgehead on the ahistorical branch — is vetoed off its own ground;
  the trigger header names both as the assumption to watch. The only script path that ends the
  carve-out is the REN release (`common/decisions/GER.txt:6146-6169`, `transfer_state` 119-133),
  whose `controls_state` precondition means Britain is already lost end to end before it fires.
  Two deliberate choices, recorded so they are not silently "fixed": **(i) the rejected generic.**
  The bulwark bloc test one commit earlier uses `OVERLORD = { archetype }` because it asks a
  COUNTRY-scope question ("is this country in the bulwark's bloc"); this one asks a STATE-scope
  identity question ("is this soil the mission owner's"), and every member of the brake's audience
  is that owner's subject, so the archetype is equivalent and shorter. The asymmetry is intended.
  **(ii) Irish soil is NOT carved out** — states 113/134/135 read `owner = IRE`, so a guest stays
  barred there, which is the brake's intent: Ireland is not the mission owner's ground. Also
  deliberate: the sibling `_is_western_bulwark_colonial_ground` keeps a geography-shaped name
  because its body IS a geography-plus-ownership fact, where this one carries a policy carve-out.
- **Accepted risks, recorded rather than bounded (both raised by the lessons review).** (1) The
  european leg's only exits are France-shaped (`fall_of_france` / capitulated / out of faction /
  disjointed idea shed / non-historical difficulty). On an ahistorical branch where France SURVIVES
  and keeps a disjointed-government idea indefinitely, overseas guests stay vetoed off CONTINENTAL
  European ground with no bound — British soil now excepted, which was the dangerous half. One-line
  fix if the rest bites: add a calendar or "bulwark no longer at war" limb to
  `_western_bulwark_accepts_guests`. (2) Leg B's camp
  test has no path for a masser that is ideologically aligned but NEUTRALITY-ruled with its camp
  polling under 0.45 — the Nationalist-Spain shape from the lessons log, where fascism never passed
  neutrality. Its wargoal limbs are blocked too, so such a masser arms no surge at all.
- Open engine question, ASSUMED, owner-settleable in one screenshot: which area the engine matches
  a front to when its path straddles two (now moot for this leg, since it targets per state). `tag RAJ` + `imgui show ai-strategy` mid-battle — if the
  Rhine front already resolved to `france`, the `-100` was reaching it all along, the new `germany`
  entry is a no-op, and the only remaining lever is a `put_unit_buffers` catcher parking the
  refused guest at home (the mechanism §23 proved on CAN; MEDIUM risk, unresolved two-order
  arbitration, not shipped).
- **Leg A1 (benelux) — PARTIAL.** Dominion presence in metropolitan France/Benelux is down to
  **1-3 divisions per save** (RAJ Moselland + Alsace-Lorraine 1940.3/1940.5, RAJ Vlaanderen +
  Provence 1940.6, AST Nord-Pas-de-Calais 1940.6) but never zero, with both the Country -100 and
  the Faction -100 armed. **RETRACTED 2026-08-31, same day:** this bullet first read that as
  "`-100 is a full veto` is FALSIFIED". The per-division attribution below shows the residual is
  ground the vetoes never named (`germany`) plus transit, so the strength of -100 is UNTESTED by
  this campaign, not disproven. Nothing here supports escalating the value.
- Unrelated anomalies surfaced by the same pass, NOT admitted as subjects (one line each, per the
  admission rule): Axis held **Marsa Matruh 1943.2-1944.1** (14 months) and Libya was not cleared
  until 1945.6-10 — far downstream of a 1939-40 positioning change, cause unknown; **SAF drops 6→1
  divisions between 1939.12 and 1940.3** and only rebuilds in 1943-44; ENG home defence fell 16→11
  across the May→June 1940 saves with Yorkshire never refilled (the 5 divisions went to the BEF and
  Alexandria, not to Africa — regression risk (1) NOT realised).
- Scope: owner order 2026-08-31 ("Implémente A, B et C" on the save_demo Discord report,
  campaign `0700e591`, save at 1940.6.1, Historical Normal). One subject for the three legs of
  one intended behaviour: during the Battle of France the Commonwealth stands in Egypt / East
  Africa / the Gulf at the right size — not in France, not on the French side of the Maghreb,
  not seven divisions deep in Kuwait. Code committed + pushed 2026-08-31 (`4d11dbe1d`).
- Symptom, MEASURED (save_demo, plans.py --where + order dump): RAJ 6 front divisions in
  Île-de-France/Picardie/Provence and 4 at Gabès (+ AST 1) with the bulwark gate CLOSED
  (difficulty=normal → Historical); RAJ Kuwait scripted order carried 6 scheduled divisions
  (the 0.15 surge tier — IRQ, neutral, no wargoal, holds 3 divisions in Dhi Qar, which is all
  `gulf_approach_massed` asked); ENG scripted a 0.10 garrison of state 309 = SURINAME under a
  `# middle_east` comment (order created 1940.5.12, 2 divisions scheduled); the Italian-entry
  tripwire (§20) armed only days before the declaration (collapse limb) at ratios 0.06/0.04.
- Leg A (France/Maghreb): `benelux` added to the RAJ Country veto
  (`WA_AI_MILITARY_COUNTRY_RAJ_FRONT.txt`, its measured hole); colonial leg added to the faction
  brake — `state_trigger = { WA_AI_MILITARY_is_western_bulwark_colonial_ground = yes }` at -100
  (STATE-scope observation trigger: `NOT is_on_continent = europe` + CONTROLLER is the bulwark
  BLOC) in `WA_AI_MILITARY_ALLIES_overseas_guests_wait_for_bulwark`. **v2 2026-08-31 after
  campaign `a2ad5f20` measured v1 inert** — v1 asked `CONTROLLER = { _is_western_european_bulwark }`
  (= `original_tag = FRA`) over `is_on_continent = africa` and matched only Bizerte; see the
  campaign bullet above for the measurement and `WA_AI_MILITARY_SYSTEM.md` §24 for the rule. ASSUMED (stated in
  the brake's own header since 2026-08-27): -100 fully suppresses engine default assignment —
  save_demo shows RAJ on French fronts WITH the brake armed, so either the reporter's build
  ("WA Beta GITHUB", revision unverifiable from the save) predates the 27/08 brake or -100 is
  not a full veto. Owner imgui (`imgui show ai-strategy` on RAJ during a BoF) settles which;
  if the brake was armed and beaten, the value needs escalation, not more areas.
- Leg B (Gulf/Caribbean): Suriname `ai_strategy` block DELETED from
  `WA_AI_MILITARY_COUNTRY_ENG_THEATRE.txt` (nothing else pools its order 7; intended state
  unrecoverable). `WA_AI_MILITARY_gulf_approach_massed` gained an intent term (war OR wargoal
  OR justifying against ENG) — the 0.15 surge tier no longer arms on a neutral's peacetime
  army; ratio deliberately NOT lowered (the 0.15 sizing encodes the measured 1941 Kuwait fall,
  1 guard vs 7). Deviation from the tier author's design, named: their "massing alone is the
  reason" now requires intent; mine covers their 1941 case because the coup path carries
  war/wargoal before the surge matters, and the 0.05 watch + `_imminent` (massing kept there)
  still pre-position. (f) timeline at real cadences (per lessons review, the historical shape
  MEASURED on `8c0fea4c`): t0 pre-coup — watch 0.05 ≈ 2 div standing in 656, `_imminent`
  armed; t1 coup→hostility (historical Golden Square: coup 1941.4, war 1941.5.2; worst case a
  wargoal-less event war = surge arms only at t_war) — surge 0.15 arms, ~5 more divisions
  travel from India/Levant ≈ 4-8 weeks; t2 the measured fall took ≥ 3 months after t1 (state
  656 friendly at 1941.4.28, GER-controlled only by 1941.9.20) — arrival window ≥ fall window
  even in the worst case, floor never empty. ASSUMED, not save-decidable: WA's coup path
  actually produces a wargoal/war (an ahistorical masser that never justifies gets no surge
  ever — the probe line below watches for exactly that). Residual accepted: ENG's ~1 division
  in Kuwait is an ENGINE areadef order (Kuwait/Abu Dhabi/Qatar) — no script writes it, not
  addressable without an ENG-wide garrison suppressor.
- Leg C (pre-positioning): third OR limb in `WA_AI_MILITARY_italian_entry_likely` — the German
  homeland power (new CONFIG archetype `WA_AI_CONFIG_MILITARY_is_german_homeland_power`) at war
  with a non-capitulated bulwark — the §20 recorded widening, giving ~10 months of warning on a
  historical timeline instead of days; tripwire ratios 0.06/0.04 → 0.12/0.10 (owner rule:
  pre-positioned, not merely non-empty). Escape hatches unchanged (`NOT home_threatened`,
  audience ENG+RAJ, release on Italian entry). Two OWNER live working-tree tweaks made in
  parallel during the same session were preserved and folded in:
  `western_bulwark_is_collapsing` bar `surrender_progress > 0` → `> 0.4`, and the tripwire
  date fallback `1940.8.1` → `1940.9.1` — both compatible (the new war limb arms earlier than
  either, and `italian_entry_likely` is the collapse trigger's ONLY consumer — grep 2026-08-31).
- Regression risks, stated: (1) leg C parks ~14 ENG+RAJ divisions in Africa from late 1939 —
  if ENG home defence thins before `home_threatened` trips, the ratios come back down; (2) leg
  A's state_trigger brake covers ALL bulwark-controlled African ground incl. West Africa and
  Djibouti — intended (guests have no business there pre-fall), released with the gate; if
  Italy enters BEFORE France falls, the East-Africa faction +150 (area-keyed) and this -100
  (state_trigger-keyed) meet on FRA-controlled Somaliland fronts and cross-target summing is
  ASSUMED (the ai-strategy-window note: whether the engine sums across targeting keys is
  unresolved); (3) leg B may arm the Kuwait surge days later than before on the 1941 coup path
  (intent term) — the watch floor holds the gap, (f) table above. ASSUMED throughout (carried
  from the brake's own 2026-08-27 header): front_unit_request -100 fully vetoes engine default
  assignment — save_demo shows it beaten or absent; the owner imgui check below settles it.
  Tripwire buffers got `subtract_fronts_from_need = no` (lessons review): the default lets live
  front demand eat a yielding buffer, which during the BoF is the whole pre-position.
- Probe (next campaign reaching 1940.6 on this build): pre-fall saves show zero RAJ/dominion
  divisions on metropolitan-France/benelux fronts AND zero on FRA-controlled African states;
  tripwire buffers 9617/9618 exist from ~1939.9 with ENG+RAJ divisions standing in
  551/1096/549/1100/269/659 and 452/960 during the BoF; RAJ Kuwait order carries ≤3 scheduled
  divisions while IRQ is neutral; no ENG order on state 309. Surge-side probe (lessons review):
  on any save where a non-aligned power both CONTROLS an approach state and masses >2 divisions
  in one AND is at war/holds a wargoal vs ENG, the RAJ Kuwait order must read the 0.15 sizing —
  a surge disarmed in that cell is the narrowing over-shooting. Owner imgui (once, any BoF
  save): `imgui show ai-strategy` on RAJ — `overseas_guests_wait_for_bulwark` and
  `RAJ_unit_distribution` listed in Active strategies while RAJ still fronts in France would
  prove -100 is not a veto and the value needs escalation, not more areas.
- Closed when: one campaign (historical difficulty, unbranched) shows all four probe lines
  PASS at a save between 1940.4 and the Italian declaration, and the owner confirms the
  Battle-of-France report symptoms gone (or re-reports with a new save).

### light-support-conversion — TESTED (2026-11-20)
- Owner reported "testé et validé" 2026-11-20 on the Change 15 console verification below (cold
  restart per the recipe). game.log, `event wa_test_tmpl.6 SOV` at 1940.10.28 (MEASURED):
  `scope : 1 1 1 1 0`; `pre : gate=1 brigades=1 divisions=237 ls_target=1 ls_name=Light Support
  Tank template F md_name=Medium Tank template U`; `ghost=0`; `post : brigades=0 divisions=237`.
  error.log carries the four create_unit lines of the sentinel control (expected, the control
  failing) and "Spawned event without any allowed options" (hidden harness event, no option block,
  same as tmpl.1-5). The campaign verification line stays owed.
- **Change 15 `[tank-brigade-swap]` (owner order 2026-11-20, "lance le sujet, tant pis pour work":
  unparked over the WIP limit on the owner's word).** From 1940, each monthly template pulse the
  SOV AI trades up to 2 stranded "Tankovaya brigada" divisions for EMPTY divisions on its newest
  tank template; ends with `WA_AI_TEMPLATES_light_support_park_retired` (sov_armor.981, 1942.1.1).
  - Symptom (MEASURED, owner saves `SOV_1939_12_10_01` / `SOV_1941_05_31_04`, v1.20.0): 21
    divisions on "Tankovaya brigada" (8 LS + 1 mot) at both dates, zero conversion in 17 months;
    the template is `obsolete=yes` since 1936.1.5. Flags: 15010 STABLE at 1939.12, 15007 CONVERT-1
    at 1941.5, `ls_conversion_started` set 1940.5.1. Same as the 73c03fd3 score above (21/21).
  - Cause (DERIVED, file + flags): the brigade's only bridge `..._20_STARTER_MIX` enables on flag
    value 15001; the SOV park sits on 15006/15009/15010/15007.. from 1938 on, so no target matches
    the 8/0/1 shape. The lettered light-support divisions did convert (12 on "Light Support Tank
    template A" 1939.12 -> 12 on "Medium Tank template E" 1941.5, MEASURED).
  - Change: `WA_AI_CONFIG_TEMPLATES_tank_brigade_swap_window` (date > 1939.12.31), constant
    `wa_ai_production.army_composition.tank_brigade_swaps_per_month = 2`, scripted loc
    `WA_AI_TEMPLATES_GetLightSupportTankTemplateName` (Z first, A last, then bare name — owner
    rule), triggers `WA_AI_TEMPLATES_is_tank_brigade_division` (division scope, shape: LS majority,
    no light, no medium battalion) / `_has_light_support_swap_target` / `_has_medium_swap_target` /
    `_should_swap_tank_brigade`, effects `WA_AI_TEMPLATES_swap_one_tank_brigade` (create first,
    destroy only on a landed spawn, MISS log otherwise) and `WA_AI_TEMPLATES_swap_tank_brigades`
    (bounded while loop), called in `WA_AI_misc_on_actions.txt` after `[light-medium-conversion]`.
  - Owner-accepted risk: letters are reused, so the highest letter can be obsolete (MEASURED:
    "Light Support Tank template I" obsolete at 1939.12 while "A" was live; "Medium Tank template P"
    obsolete at 1941.5). A repo comment (`WA_TEST_TMPL_count_lettered_light_infantry_templates`)
    says `has_template` ignores obsolete designs — ASSUMED; if true the ladder skips them. The
    harness `ls_name` line settles it on a 1939.12 save: "template A" = skipped, "template I" = not.
  - Also ASSUMED: `destroy_unit` refunds nothing (each swap loses the brigade's fielded equipment;
    the 1942 retire would have refunded it) - the owner's design ("supprimer ... spawner vide"),
    the loss is its price. The destroyed brigade is random (the install's division-scope triggers
    are `division_has_*`, `unit_strength`, `unit_organization`, `is_unit_template_reserves`, none
    reads combat or location - MEASURED, triggers_documentation.md), so a Winter War brigade can go.
  - Why the bridge died (MEASURED, git): `bb1028c05b` (Ethan156, 2026-09-10) removed the 15009 term
    from `..._20_STARTER_MIX` enable, no reason stated. Not restored: the owner chose the swap, and
    the 73c03fd3 score showed 21/21 stranded with army XP ~0 (the designer path is XP-bound) - the
    swap needs no XP. The STARTER_MIX / 44_TEMPORARY_CONVERT comments still describe 15009: stale.
  - Reviews 2026-11-20: architecture CONFLICT (the brigade shape also matches the generic
    30_MOT / TRANSITION_MOT/MEC 12 LS + 3 mot targets) - fixed: the gate requires the park latch
    `WA_AI_TEMPLATES_sov_light_support_temporary_latched`, where no enabled target has that shape
    (DERIVED from the file), and a spawn that adds a brigade-shaped division sets
    `WA_AI_TEMPLATES_tank_brigade_swap_shape_clash` (no destroy, gate closed for good, CLASH log);
    the medium target proof is now one trigger `WA_AI_TEMPLATES_has_medium_spawn_target`, shared
    with `[light-medium-conversion]` (same terms, moved, not changed); constant comment readers
    fixed. Lessons CONCERNS: ghost-unit risk of a failed `create_unit` - harness `ghost` line spawns
    on the sentinel name, must add 0; meta FALSE branch shown by `ls_target=0` on the 1941.5 save;
    the lessons log says `has_template` does not see decommissioned copies (DERIVED: the ladder may
    skip obsolete letters - the harness `ls_name` line settles it).
  - Timeline (DERIVED, monthly pulse): 1940.1.1 21 -> 19 ... 1940.11.1 0, if a target resolves
    every month; LS names vanish in CONVERT (MEASURED none at 1941.5), the medium fallback carries on.
  - Verification — owner console (restart the exe, no hot reload): load `SOV_1939_12_10_01`,
    observe; `event wa_test_tmpl.6 SOV` before 1940 → `ghost=0`, `gate=0`, brigades/divisions
    unchanged (known-false control); advance past 1940.1.1, `event wa_test_tmpl.6 SOV` → `gate=1`,
    brigades -2, divisions equal pre, no CLASH; `event wa_test_tmpl.1 SOV` swap line
    `window=1 latched=1 retired=0 clash=0 brigades=1`; on `SOV_1941_05_31_04` the tmpl.6 pre line
    reads `ls_target=0` and `md_name` = a live medium template;
    no `[tank-brigade-swap] MISS` in game.log. `imgui show ai_templates` ~1940.3: the spawned
    divisions sit on a non-obsolete template or are moving to one.
  - Verification — campaign: 0 divisions on "Tankovaya brigada" before 1942.1.1; SOV armour
    division count not lower than before the swaps.
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build through `cddb2f605d`, normal = historical difficulty DERIVED): NOT MET. Mission completed before 1941.6 (DERIVED from cooldown); but 21/21 former brigades stay 8/0/1 until the 1942.1.4 retire DELETED them (SOV armour 44 -> 23 divisions 1942.1 -> 1942.6), 12/33 on 7/3/5 at 1940.1, 4 still on 2/0/5 at 1943.1 (MEASURED). Medium-flag timing, phase monotonicity and the positive light budget MET. Harness still owed.
- Parked 2026-09-09 on the owner's order (admission of `air-budget`, WIP limit: 8 under OPEN for 4); move it back to OPEN in one line when its owed item lands. State at parking: SHIPPED-UNTESTED 2026-09-08; owner in-game report 2026-09-09 "les changements locaux marchent", harness output not yet pasted - paste it here and move to TESTED, no session work pending.
- Owner in-game report 2026-09-09, cold boot, working tree without Change 14: "les changements
  locaux marchent". Harness output not yet pasted, so the status stays. Owner live edit the same
  day, in the tree and this commit: the "Tankovaya brigada" deletion is removed from BOTH mission
  effects (complete_effect and timeout_effect) - the OOB brigades keep their units and template
  and bridge through STARTER_MIX under 15009; only the two cavalry templates lose their divisions
  (`delete_units`, templates kept). Change 13's "the deletion stays" ruling is superseded by this.
- Unparked 2026-09-07 on the owner order below; slot freed by parking `coal-prospect-loop`.
- **Change 14 (owner order 2026-09-08 "un event pour l'ia qui, une fois la mission accomplie, si la
  date est avant 1942, supprime tous les chars, puis respawne 30 chars au template 30w, avec 1%
  d'équipement") — delete + respawn replaces the designer-driven 44w -> 30w conversion.**
  - **STASHED 2026-09-09 (owner order)**: taken out of the working tree, not committed, to test
    whether the hot-reloaded build alone explains the missing 30w (lessons entry "A hot script
    reload can also stall the AI's own template upgrades"). Patch = `E:/Projets/HOI4/WA/
    stash-change14/change14-respawn.patch` (`git apply` from the repo root; `git apply --check`
    passed on the reverted tree), full copies of the seven files under `stash-change14/full/`.
    Kept in the tree: Changes 12-13, the mission's units-only deletes, the lessons entry.
  - **DROPPED 2026-09-09 (owner cold-boot control: "les changements locaux marchent")**: with the
    same files and a fresh executable the local changes behave; the missing 30w was the
    hot-reloaded build, not the design (the XP-starvation reading stays MEASURED on the save but
    is not the blocker the owner saw). The patch stays at the path above in case a campaign shows
    the 44w park again; nothing of Change 14 is in the tree or the commit.
  - Why (MEASURED, autosave 1941.2.1 of the owner's game + `imgui show ai_templates` 1940.4.27):
    30 divisions still on "Light Support Tank template A" = the 44w corps (12 LS / 6 L / 4 mot) 27
    months after the mission; no other light-support template; the arrow correctly on the MIX,
    best match 0.28; `army_experience = 10.1`, `army_experience_daily_training = 0.015`; the
    light-support role has 5.7 % of the design lottery (panel weights 71.9 vs infantry 733).
    Engine rule (install `common/ai_templates/_documentation.md`): the AI never creates a
    template, it copies the best match and edits it toward the target; A -> MIX needs >= 15
    single edits at 5 XP each with ~0 XP income. The same reading explains the missing medium /
    heavy rows: books `wa_ai_armor_budget_light=8 medium=8 heavy=4`, flags 6101 / 7105 set,
    targets enabled, and SOV owns no template with a medium or heavy battalion (7 templates in
    the save) - a role row needs an enabled target AND an owned template. Lowering
    `target_min_match` (owner's live edit) changed nothing: the chain has no 30w-like template
    to move divisions to.
  - Shipped: `WA_AI_TEMPLATES_delete_light_support_park_templates` (the A..Z + OOB sweep, moved
    out of the retire effect, plus the scripted name); `WA_AI_TEMPLATES_reset_light_support_park`
    = sweep, `division_template` "Legkaya Tankovaya Diviziya" (exact MIX composition, x/y grid
    with the 4 + 4 regimental supports on the four >= 3-battalion columns), `create_unit` x
    `tank_park_hold_divisions` in `capital_scope` at `start_equipment_factor = 0.01` (manpower
    engine default, ASSUMED full), flags `WA_AI_TEMPLATES_ls_park_reset` + `ls_bridge_done`,
    immediate recalculation of the role target, game.log line; `sov_armor.982` (hidden,
    triggered, once; AI + historical + park country + before 1942 + not retired) fired with
    `days = 1` from the mission's `complete_effect` AI branch after its own sweep - the timeout
    keeps the sweep alone (owner: "accomplie"); new constant
    `wa_ai_production.army_composition.tank_park_hold_divisions = 30` owning both the respawn
    count and the hold's `build_army value = 30` (regex mirror in `tools/constants_registry.json`
    - `constant:` does not resolve in `ai_strategy value =`); harness `lsphase` prints `reset` and
    `30w-template`; doc section rewritten.
  - Interplay: the reset sets `WA_AI_TEMPLATES_ls_bridge_done` and recalculates the role target
    at once, so the flag lands on STABLE 15010 (MIX alone) the day after completion; PONT is
    skipped for the rebuilt park (it bridged a corps that no longer exists). CONVERT-1 on the
    T-34 / KV-1 is unchanged: the rung matches the scripted template at ~1.0, and the FINAL needs a
    medium-like template that the same XP starvation still withholds - NEXT GAP, not fixed here.
    The hold keeps wanted at 30 so the share (8 % = 19) does not decommission the rebuilt park.
    Supports: the six the 1936 Soviet tech set has are in the template; maintenance / field
    hospital / signal are added by `add_units_to_division_template` under `has_tech`
    (`tech_maintenance_company` / `tech_field_hospital` / `tech_signal_company`, MEASURED
    `enable_subunits` join; the AST template uses the same guard).
  - t0/t1/t2 (daily events, 7-day designer pass, monthly calculator; DERIVED):
    | t | flag | enabled targets | park | expected |
    | --- | --- | --- | --- | --- |
    | t0 completion | 15006 | 44_TEMPORARY (44w) | corps + copies, brigades / cavalry deleted | +100 XP paid; a 7-day designer pass may land on this day, harmless: the park is still the 44w corps matching its own target at ~1.0 |
    | t0 + 1 d reset | 15010 | MIX alone | 30 x scripted 30w at 1 % | best match 1.0 (< 1.0 only until the three support techs exist) - nothing for the designer to edit; the MISSION branch is closed by `ls_park_reset` whatever `has_active_mission` reads |
    | t0 + 7 d .. monthly | 15010 | MIX alone | equipment filling from the refunded stock | calculator re-lands on 15010 every pulse (latch + bridge-done, mission inactive) |
    | t T-34 / KV-1 | 15007 / 15013.. | rung + FINAL | rung match ~1.0 | FINAL needs the medium / heavy template - next gap |
  - ASSUMED (i) `division_template` in an event `immediate` accepts `division_names_group`
    (OOB syntax; the boot test tells); (ii) `create_unit` `count = <temp var>` in `capital_scope`
    (form of `WA_AI_DIVISION_spawn_divisions`, meta_effect there); (iii) the disbanded corps
    refunds the chassis the 1 %-equipped divisions then draw. (`days = 1` and the reset flag on
    the calculator's MISSION branch are belt and braces: whatever `has_active_mission` reads on
    the reset day, the value cannot return to 15006 once the park is rebuilt.)
  - Drift risk, stated: the 30w composition is declared twice (ai_templates target and the
    scripted template) and no checker joins them; the only join is the imgui best match 1.0 on
    `30_MOT_LIGHT_MIX`, ASSUMED until the owner's console run prints it.
  - Owner order (same day, after the reviews): the mission's six `delete_unit_template_and_units`
    (complete_effect + timeout_effect: Kazachya / Kavaleriyskaya / Tankovaya brigada) become
    `delete_units` with the same `has_template` guards and `disband = yes` - units go, templates
    stay. Owner order 2026-09-09 "corrige l'event du lendemain": the reset now calls
    `WA_AI_TEMPLATES_delete_light_support_park_units` (delete_units on the two OOB names and the
    scripted rebuild, templates kept) + `WA_AI_TEMPLATES_delete_light_support_engine_copies`
    (the A..Z copies go with their templates); the retire keeps the full template sweep
    (`..._park_templates` = named templates + copies + MISS log).
  - Reviews 2026-09-08: lessons CONFLICT (44w target left over the rebuilt park for <= 3 months
    with 100 fresh XP; three unresearched supports; harness caveat) - all three applied
    (STABLE at reset via bridge-done + recalculation and `days = 1`; guarded supports; caveat
    in the harness comment); architecture CONCERNS (registry regex unbounded past the block;
    drift risk to state) - both applied (the mirror pattern refuses to cross a top-level `}`
    line, so a removed `value` line fails instead of capturing the next block; the line above).
    Second round: lessons CONCERNS (MISSION-branch exit resting on `has_active_mission` timing;
    t0 row wording) and architecture CONCERNS (`ls_park_reset` had no gameplay reader; calculator
    caller list) - all applied: the MISSION branch now reads `NOT ls_park_reset` (its gameplay
    reader), the caller list names the reset, the t0 row reworded.
  - Verification - owner console: restart; load a save BEFORE the mission completes (it fires from
    the completion, a post-mission save cannot replay it); run past completion without tagging
    SOV; `game.log` "rebuilt the light-support park: 30 divisions", and NO
    `add_units_to_division_template Not allowed` / `Trying to fill variant where none exist`
    line (`error.log` too); `sov-tank-mission-active=0` on the flags line; `event wa_abg.3 SOV`:
    `reset=1 30w-template=1 stable-15010=1 bridge-done=1`, park line `hold-30=1`; `imgui show
    ai_templates`: arrow on `30_MOT_LIGHT_MIX`, best match "Legkaya Tankovaya Diviziya" at 1.0
    (or the support-tech-bounded value below 1.0 before those techs); AI production panel:
    `light_armor` current 30 / wanted 30. Controls: timeout path (no rebuild), competitive SOV (no rebuild),
    1942 retire still deletes the scripted template (`retired=1 30w-template=0`).
  - Verification - campaign: SOV division count at mission end = pre-mission - brigades -
    cavalry - corps copies + 30; the 30 sit on the scripted template with rising equipment; the
    medium / heavy rows still absent until the next gap is closed.
- **Change 13 (owner order 2026-09-08, two panel screenshots 1938.11.1 / 1938.11.4) — the park
  survives the mission's end; 30 light-support divisions held until the T-34 / KV-1.**
  - Symptom, MEASURED (owner screenshots, build = working tree of Change 12): 1938.11.1 18:00
    167 active divisions, `light_armor` current 67 / wanted 100; 1938.11.4 124 active (-43),
    the `light_armor` row absent from the AI production panel, infantry current 86.6 -> 98.6.
  - Cause (script lines): (1) `SOV_factions.txt` mission `complete_effect` / `timeout_effect`
    delete "Tankovaya brigada" (21 OOB divisions) and "Kavaleriyskaya Diviziya" (30) with their
    units (`3b865fa8f7`) — 43 <= 51, the rest had already field-upgraded off those names. Owner
    ruling: the 18w brigade and the cavalry ARE dead weight; the deletion stays. (2)
    `WA_AI_TEMPLATES_armored_light_support.txt` `_44_TEMPORARY` enable = 15006 AND mission
    active; the calculator writes 15009 only at the next monthly pulse, so the role had ZERO
    enabled targets for up to a month and vanished from the panel — the row was gone while the
    light book still read 15 (the monthly reconcile precedes the 18:00 screenshot), so neither the
    role_ratio share nor `build_army` can hold a role with no target. Change 12's slot is
    complementary (it funds the FINAL divisions that stay in the light group), not the cure.
  - DERIVED from the 1938.11.1 panel: `build_army id = light_armor value = 100` read as wanted
    100 — the value is a wanted division count. The owner's `value = 30` proposal rests on that.
    CONFOUNDED: that reading was taken with `force_build_armies 300` and the role_ratio slot both
    live, so one data point cannot separate "absolute count" from "additive to the share"; the
    console check below (wanted exactly 30) is the killing measurement and stays blocking.
  - Shipped: `_44_TEMPORARY` enables on 15006 alone (values exclusive by construction since
    Change 11); `WA_AI_PRODUCTION_should_hold_historical_tank_park` (historical, park country,
    mission over, temporary latch, not retired, no major enemy, training allowed, SOV switch
    closed = T-34 / KV-1 not researched and before 1942) gates
    `WA_AI_PRODUCTION_DEFAULT_historical_tank_park_hold` = `build_army id = light_armor value = 30`,
    no `force_build_armies`; harness `wa_abg.3` prints `hold-30` (a reading of the shipped gate,
    not a retype) and `target-live` (set membership over the 17 declared values 15000-15016, not
    an enable evaluation; the STARTER `has_template` terms are not retyped); doc section
    rewritten. Deletion untouched. `tools/ai_layers_baseline.json` NUMBER-LEAK 338 -> 335 updated
    in the same commit: MEASURED the drop is inherited from merge `e670dfd372` (`WA_triggers.txt`
    10 -> 7, `WA_production_strategy_effects.txt` 2 -> 0, `WA_AI_PRODUCTION_air.txt` 0 -> 2), the
    four files touched here count identically at HEAD and in the working tree.
  - Reviews 2026-09-08: lessons CONCERNS (confounded wanted-100 reading; latch dependency;
    `target-live` wording) and architecture CONCERNS (rule 7 comment phrasing; `hold-30` is a
    reading; baseline provenance) - all applied. Latch dependency, stated: the hold needs
    `WA_AI_TEMPLATES_sov_light_support_temporary_latched`, written only while the mission is live;
    a save whose mission ended on a build predating the latch never arms it (no migration owed
    unless such a save is scored).
  - t0/t1/t2 (monthly calculator, 7-day engine selection, daily ai_strategy enable ASSUMED):
    | t | flag | enabled targets | wanted | expected |
    | --- | --- | --- | --- | --- |
    | t0 mission end | 15006 | 44_TEMPORARY (44w, no chain) | 30 (hold arms) | brigades + cavalry deleted by the mission; corps + copies stay in the role; recruits <= 30 - current on the 44w shape |
    | t1 next pulse | 15009 | CONVERT 44w (15) + MIX 30w (10) | 30 | arrow on the MIX; recruits still land on the 44w CONVERT (highest prio) |
    | t2 = t1 + 2 pulses | 15010 | MIX alone | 30 | recruits on the 30w; 44w divisions upgrade to the MIX |
    | t3 T-34 / KV-1 | 15007/15013... | rung + FINAL | share only (hold closes) | conversion window as Change 11 |
    Residual: <= (30 - current) divisions queued on the 44w shape during <= 3 months (ASSUMED the
    queue follows the template's field upgrade); how many of the 30 exist before the T-34 is
    training-time-bound, not script-bound.
  - Verification — owner console: restart the exe; post-mission pre-T-34 SOV save, no tag
    switch; `event wa_abg.3 SOV`: scope `1 1 1 1 0`, `continues=0`, `force-500=0`, `hold-30=1`,
    `light-role-open=1`, `target-live=1`, verdicts 1 1 1 1; the AI production panel must show
    the `light_armor` row with wanted EXACTLY 30 - "30 + share" or a percent refutes the
    wanted-count reading of `build_army` and the 30 is recomputed, not tuned. Controls:
    mission-active save (`hold-30=0`, `force-500=1`), post-T-34 save (`hold-30=0`), competitive
    SOV (`hold-30=0`).
  - Verification — campaign: the SOV division count across the mission's end drops by the OOB
    brigades + cavalry still on their names and by nothing else; `light_armor` current climbs
    toward 30 before the T-34; FINAL shapes carry the park after it.
- **Change 12 (owner order 2026-09-08) — keep the historical Soviet light budget open until 1942.**
  - Owner report: light need falls to zero when the mission ends; two thirds of the LS divisions
    disappear. ASSUMED causal link between budget withdrawal and those deletions; this change
    implements the requested retention policy, not a demonstrated engine-level cure.
  - MEASURED cause in script: `WA_AI_PRODUCTION_build_army_light_armor` vetoed historical SOV
    when `should_continue_historical_tank_park` closed, and also required a live light-template
    use trigger. Both gates could withdraw funding before the park finished conversion.
  - Implemented: exclusive historical-difficulty + CONFIG park-country branch, with the existing
    master gate, `before_global_war_begins` (`date < 1942.1.1`), a carried LS template flag and
    no retired flag. No mission, cap, major-war, expansion or light-template-use condition in
    that branch. No fallback to generic light after the boundary. Generic non-historical-SOV
    behavior is logically unchanged (its old mission exception required historical SOV).
  - Impact: only gameplay caller is `WA_AI_ARMOR_BUDGET_reconcile`; startup and monthly scheduling
    remain unchanged, with template calculation before reconciliation. Harness is the other
    reader. No change to mission continuation, its floor/force bonus, equipment policy, template
    phases, conversion gates or retirement. No new constant, CONFIG declaration or telemetry.
  - `WA_TEST_armor_budget.txt` independently retypes the new light gate. Its split expectation
    also now includes the existing master/expansion gates and SOV medium-switch exclusion;
    its floor expectation matches gameplay's either-cap-unmet condition and retired guard.
    These are measurement corrections, not changes to medium/heavy or floor gameplay.
  - Scenarios: historical SOV post-mission PONT/STABLE/CONVERT-1/CONVERT-2 keeps its ordinary
    light share, including FINAL targets still in that role. Competitive SOV and non-SOV
    countries use the previous generic path. Retired/missing-flag historical SOV closes;
    historical SOV at/after 1942 closes even if its mission remains active. No-training still
    zeros the budget independently of the open-role gate.
  - Regression risk: reopening light redistributes the ordinary tank budget from other open
    roles and permits recruitment in the park role. ASSUMED extra recruitment can compete
    for conversion equipment; no bound or guarantee on division retention/conversion time.
  - Final diff reviews: lessons CLEAR (carried-flag/retired guards, exclusive historical branch
    and retained brakes); architecture OK.
  - Validation (2026-09-08): constants and AI-layer checks exit 0; brace nesting and
    `git diff --check` pass; template-checker selftest passes. Parsed light-gate truth table:
    2 048 boolean combinations match the requested policy, including 1 536 generic cases
    identical to HEAD (offline logic check, not an engine test). Global template check still
    reports 4 HQ suffix errors / 48 warnings; all its inputs are unchanged. Worklist check
    reports 3 existing errors (8 OPEN, two stale untested subjects), confirmed identical by
    running its WORK checks against HEAD in memory. No unrelated tracker or HQ edit.
  - Verification — owner console: restart the game; on the post-mission 1939 save, without
    tag-switching, `event wa_abg.3 SOV` must show scope `1 1 1 1 0`, `continues=0`, `force-500=0`,
    `light-role-open=1`, positive light book if training is allowed, and all four verdicts 1.
    Repeat during conversion (including KV-1-only admission), and at/after 1942 (light book 0).
    Controls: competitive SOV, non-SOV and mission-active one-cap-reached case. The calendar
    gate changes immediately; normal applied books change on the next monthly reconciliation.
  - Verification — campaign: follow the same historical Soviet divisions from mission end
    through medium/heavy conversion; before 1942, a carried unretired park with training allowed
    must retain a positive `WA_AI_ARMOR_BUDGET_light` after reconciliation. Record deployed
    park counts/shapes to test the owner's retention hypothesis. Existing conversion criteria
    remain; this change additionally closes only after these console and campaign checks pass.
- **Change 11 (owner order 2026-09-07 "vas-y, implémente dans l'ordre C, B, A+D, D bis") — every
  bridge of the temporary corps carries its own exit; medium and heavy open on the T-34 / KV-1.**
  Owner intention (same day): mission over → the 44w corps goes to the 30w MIX and STAYS there;
  medium opens when `sov_medium_tank_chassis_3` (T-34) is researched, heavy when
  `sov_heavy_tank_chassis_2` (KV-1) is; the 30w park converts directly into whichever class is
  open. The mission-end budget closure left by this change is superseded by Change 12 above.
  - Symptom, MEASURED (campaign `a100b67c`, BHU observer, 132 monthly saves 1936.2-1947.1,
    unbranched, build of 2026-09-06 evening; full timeline in scratchpad
    `a100b67c_SOV_templates_timeline.md`): mission completed 1938.11 (1156 days early). Then the
    whole park (37 divisions, pinned 1939.06-1941.10, armour budget 0/0/0/0 for 14 months) walked
    6/3/4 → 7/3/4 → 8/3/4 → 9/3/4 as ONE pool (1939.12, 1940.01, 1940.02) — the 7/3/5 MIX was
    never fielded in 132 saves; flag 15007 at 1940.2 on a T-28 medium role (T-34 researched
    1940.6.27, KV-1 1940.6.23); 31 divisions on the 9 med/6 mot FINAL by 1941.02, then 18 of them
    walked back onto light shapes 1941.05-1941.08 (tid 2438 = 3 LS/6 mot/2 art, tid 2488 = 4 LS/
    5 L/5 mot) before landing on the medium role's own template 1941.08; 18 OOB brigades went to
    "Motorized Infantry template A" in 1939.01; `sov_armor.981` fired 1942.1.4 on an
    already-medium park; 12 707 support chassis byte-identical in stock 1942.6-1947.1.
  - Cause (script lines): (C) `WA_AI_CONFIG_switch_from_light_to_medium_armor` — the SOV
    `date > 1941.1.1` branch sat in an `OR` with the generic `date > 1940.1.1`, unreachable (blame
    `1848f569a40`), and `admits_medium_armor` inherited it, so medium opened on the calendar with
    the T-28 instead of on the T-34; (A) `_44_TEMPORARY_CONVERT` (base 15) and `30_MOT_LIGHT_MIX`
    (base 10) both enabled under 15006 + mission inactive, forever — a `replace_with` bridge is a
    one-shot with no memory, re-selected by priority every 7-day pass once the moved divisions no
    longer match it at 0.9, and the designer walks them back toward it; (B) STARTER / STARTER_MIX
    enabled on 15000 / 15001 only, so the brigades had no bridge under 15006; (D) the rung
    (15007/15008) is the same one-shot one level down: once the last LS template died its chain
    stopped firing, the rung stayed selected and pulled the FINAL's divisions back.
  - Shipped (commit on this subject, 2026-09-07):
    - `WA_AI_CONFIG.txt`: the SOV branch of the switch = T-34 or KV-1 or
      `WA_AI_CONFIG_after_global_war_begins` (the no-gap fallback, which is also the retire date
      — for the AI it only closes the role); the generic date branch excludes SOV;
      `admits_medium_armor`'s fallback excludes SOV, SOV admits on the T-34 accelerator or the
      global-war bound (KV-1 alone must not open a T-28 medium role).
      `WA_AI_PRODUCTION_army_composition.txt`: `build_army_medium_armor` no longer opens the
      medium budget slot on the switch for the park country (KV-1 before T-34 funded a slot
      with no template).
    - `WA_AI_TEMPLATES_effects.txt`, type-14 calculator: a five-phase machine for the temporary
      corps — MISSION 15006 (mission active) → PONT 15009 (CONVERT + MIX + STARTER_MIX enabled,
      `light_support_phase_pulses` = 2 monthly pulses, counter `WA_AI_TEMPLATES_ls_phase_pulses`,
      exit flag `ls_bridge_done`) → STABLE 15010 (MIX alone, until the window) → CONVERT-1
      15007/15008 medium or 15013/15014 heavy (rung + FINAL; class and MOT/MEC latched at entry
      in `ls_conversion_heavy` / `ls_conversion_mec`, sticky `ls_conversion_started`; exit = no
      template contains a support battalion any more, flag `ls_conversion_settled`) → CONVERT-2
      15011/15012/15015/15016 (FINAL alone, until the retire event clears everything). Migration:
      a save reloading on 15007/15008 sets bridge-done + started (+ mec) at its first pulse. The
      second monthly call of the calculator for the park country is removed
      (`WA_AI_TEMPLATES_calculate_all_templates`); the generic (pure/MIX) path is unchanged.
    - `WA_AI_TEMPLATES_triggers.txt`: the window opens on medium OR heavy.
      `wa_ai_production.txt`: `army_composition.light_support_phase_pulses = 2`.
    - `WA_AI_TEMPLATES_armored_light_support.txt`: STARTER_MIX enable + 15009; CONVERT enable =
      15009 only; MIX enable = 15001 / 15009 / 15010; rungs 15007/15008 retargeted 8/5/5 → 7/3/5
      with the MIX's RS 4+4 and 9 supports (D bis); two heavy rungs 15013/15014 (same target) →
      two heavy FINALs mirroring the heavy role's 7100 / 7105 shapes; MOT_FINAL + 15011,
      MEC_FINAL + 15012.
    - `WA_TEST_armor_budget.txt`: `flags` line re-typed (mission / pont / stable), new `lsphase`
      line (K, pulses, bridge-done, conv-started/settled/heavy/mec), conv-value knows 15011-15016.
    - `tools/check_templates.py`: the VALUE-NO-TEMPLATE join read `has_country_flag` only as a
      direct child of `enable`; every value that lived only inside an `OR` (all FINALs, the MIX's
      second and third values) was invisible to it. It now descends OR / AND (not NOT); fixture
      entry 1001 moved under an OR so the clean fixture proves it; `--selftest` OK.
  - t0/t1/t2 at the real cadences (monthly calculator, 7-day engine selection, monthly save;
    division moves are equipment-gated and take months — the phases bound the ARROW, and rely on
    the sole target keeping the divisions converging afterwards, see ASSUMED (i)):
    | t | flag | enabled | expected |
    | --- | --- | --- | --- |
    | t0 mission end (`a100b67c` 1938.11→12) | 15009 | STARTER_MIX, CONVERT, MIX | corps template tid 700 = 12/6/4 byte-identical to the CONVERT target (MEASURED) → match 1.0 ≥ 0.9, arrow on the MIX ≤ 7 days (the owner's screenshot of 2026-09-07 saw exactly this fire); brigades via STARTER_MIX (base 15, declared first, selected while "Tankovaya brigada" exists) |
    | t0 + 2 pulses | 15010 | MIX | arrow stays on the MIX; corps and brigade residuals keep moving (stock 12 977 LS + 5 669 L at 1938.11, MEASURED) |
    | t_T-34 (1940.7 here; STABLE lasted 19 months) | 15007/15008 | rung 7/3/5 + FINAL | park on 7/3/5 → match ~1.0 ≥ 0.8 → arrow on the FINAL ≤ 7 days; divisions move as medium chassis arrive (113 in stock 1940.6 → 1 475 at 1941.1, MEASURED: months) |
    | while any template contains a support battalion | same | same | the chain re-fires every pass against that template (MEASURED precedent: `6f52600d` 62 → 92, `a100b67c` 3 → 31 with the LS template alive) — no pull-back possible |
    | first pulse with no LS template | 15011/15012 | FINAL | arrow on the FINAL, nothing left to pull; sticky until the retire |
    | 1942.1.4 | absent | none | `sov_armor.981`: nothing to delete, role closed |
    Bound: the pull-back window is at most ONE monthly pulse between the last LS template dying
    and CONVERT-2 (on `a100b67c` the pull-back needed 2 months to show, 1941.03 → 1941.05).
  - Change 9 replaced (rule g). Its objection: "the rung target is a fixed literal; the fielded
    shape is emergent and changes per campaign, which is the coupling Change 8 was built to
    remove." Mine covers it because STABLE makes the fielded shape non-emergent: the MIX is the
    role's SOLE target from the end of PONT to the window (19 months on `a100b67c`), so the park
    converges on 7/3/5 and the rung target equals it by construction; when STABLE is short (T-34
    before the mission's end) the rung faces a 12/6/4 park and the symmetric pair scored 0.85 on
    the owner's 1943.1 read (12/6/4 target vs 6/3/6 park) ≥ 0.8.
  - ASSUMED, stated: (i) in STABLE and CONVERT-2 the divisions not yet moved keep converging on
    the sole target by ordinary field upgrade with no chain armed — DERIVED from `a100b67c`
    1939.12-1940.02 (the pool moved monthly while the CONVERT chain could not fire: no 12/6/4
    template existed after 1939.11) and 1941.05 (Med G → tid 2438 with the rung selected and its
    chain dead); if false, PONT residuals freeze on 12/6/4 until CONVERT-1, whose rung scores
    ~0.85 against them ≥ 0.8. (ii) The heavy FINALs mirror 7100/7105 so the heavy role captures
    them; the medium FINAL (9 M/6 mec) vs SOV's medium target 6111 (7 M/3 SPG/5 mec) residual —
    a T-34 + KV-1 SOV may still land its converted divisions on a heavy template — is unchanged
    and owner-accepted under Change 8. (iii) `WA_TEST_templates.txt:155` calls the calculator:
    one owner harness run = one extra PONT pulse.
  - Reviews 2026-09-07. Lessons **CONFLICT** (5 required): (1) "show the PONT bridge can fire" —
    answered by the t0 row (tid 700 = 12/6/4, match 1.0); (2) MOT/MEC latched at window entry —
    applied; (3) K bounds the arrow, not the divisions — CONVERT-1's exit is now the containing
    test (the rung is armed exactly as long as its source template exists), K applies to PONT
    alone and ASSUMED (i) carries the residuals; (4) migration for saves on 15007/15008 —
    applied; (5) rule (g) sentence — above. Architecture **CONCERNS**: (1) tag vs archetype in
    CONFIG — comment reworded, the tag is the intent (the tech ids are its own); (2) base-15 tie
    STARTER_MIX / CONVERT under 15009 — sentence added at the CONVERT block, the arrow lands on
    the MIX through either chain; (3) subject re-enters SHIPPED-UNTESTED — done; (4)
    `check_ai_layers` NUMBER-LEAK 348 > baseline 347 is pre-existing at HEAD (MEASURED: recount
    of the HEAD tree via `git show` = 348, the touched files count identically) — not bundled,
    owner to bump or fix on its own commit.
  - Checkers: `check_templates` 0 errors outside the 4 pre-existing HQ slot errors (`--selftest`
    OK); `check_constants` exit 0; `check_worklist` exit 0; `check_ai_layers` exit 1 on the
    pre-existing NUMBER-LEAK above. BOM-free, braces balanced on every touched file.
  - **Boot 2026-09-07 14:18 (owner log) FAILED on `943011b142`**: `parser.cpp: unexpected token
    near line 1410 (constant:...)` — the PONT exit was written `check_variable = { pulses >=
    constant:... }`, and the parser does not take `>=` there (zero `>=` existed in the repo; the
    `> constant:` form of the AIFC core parses). The trigger parser then desynced through the
    rest of the file (`Invalid trigger set_country_flag`, and an error 130 lines later in the
    retire effect). Fixed in the follow-up commit: K-1 computed into a temp and compared with
    `>`; the retire effect's `clear_variable` rewritten as `set_variable = 0` (harmless either
    way). No checker sees a parser error - only a boot does; lesson recorded.
- Verification — owner console, Change 11. (a) Post-mission, pre-T-34 SOV save (`a100b67c`
  1939.x): `event wa_abg.1 SOV` reads `pont-15009=1 bridge-done=0` for the first two pulses then
  `stable-15010=1 bridge-done=1 conv-started=0 light-role-open=0`; `imgui show ai_templates`:
  arrow on `30_MOT_LIGHT_MIX`, still there one month later. (b) Post-T-34 save (`a100b67c`
  1940.7+): `conv-started=1 conv-settled=0 containing-LS=1 conv-value=15007|15008`, `handoff`
  line `era-boundary=1 admits-medium=1`; arrow on `_44_TEMPORARY_TRANSITION_*` then on the FINAL
  within 7 days. NOTE: `a100b67c` saves from 1940.2 on reload with flag 15007/15008 → the
  migration path fires, expect `bridge-done=1 conv-started=1` on the first pulse. (c) Control on
  a 1937 save: `sov-mission-15006=1 pont-15009=0 stable-15010=0 bridge-done=0`.
- Verification — campaign probe, Change 11 (fresh campaign): no SOV division on an 8/3/4 or
  9/3/4 shape after the mission; ≥ 90 % of the park on 7/3/5 within 12 months of the mission;
  `WA_MEDIUM_ARMOR_TEMPLATE` first set the month after `sov_medium_tank_chassis_3` completes,
  never before; zero light-shaped templates created after the first FINAL division; the
  light-support flag never returns to a lower phase value.
- Parked 2026-09-04 by the agent, not by an owner decision, to admit the owner's `posture-v3`
  order under the WIP limit. State at that parking: SHIPPED-UNTESTED since 2026-09-02 (Change 7
  committed, WORK.md updated 2026-09-04 by another session), owner console run owed.
- **Change 10 — NOT SHIPPED. The proposed `upgrade_prio` retarget of the two SOV rungs is INERT;
  the arrow on the FINAL is the `replace_with` chain working, not a priority loss.** Owner brief
  2026-09-04: raise `upgrade_prio` of `..._44_TEMPORARY_TRANSITION_MOT` / `_MEC` above the FINALs'
  so the rung becomes the currently-targeted template. Verified first, per the brief's own
  instruction, and refuted. No file under `common/` was changed.
  - **MEASURED**, install `common/ai_templates/_documentation.md` (1.19.2.0), section *How do AI
    templates work?* and the `infantry_generic` parameter comments — two sentences settle it:
    target-level `upgrade_prio` "is used to determine (deterministically, no randomness involved)
    which of the target templates is the 'currently targeted template'"; and "If two target
    templates have the same `upgrade_prio`, the first one will be preferred (so order matters in
    those cases)". The field IS the arbiter — that half of the brief is right — but declaration
    order DOES break ties, so the brief's DERIVED ("l'ordre de déclaration ne décide pas du
    ciblage") is false and the FINAL's own `# Keep LAST in group` comment is correct.
  - **MEASURED**, `WA_AI_TEMPLATES_armored_light_support.txt`: under flag 15007 exactly two targets
    are enabled — the rung (line 321) and `TRANSITION_MOT_FINAL` (line 380); under 15008, the rung
    (347) and `TRANSITION_MEC_FINAL` (414). Both pairs tie at `base = 10` with the rung declared
    first, so **the rung already wins selection**. **DERIVED**: raising it to 15 changes nothing
    under either reading of the chain — selection recomputed each 7-day pass
    (`DAYS_BETWEEN_CHECK_BEST_TEMPLATE`, `05_defines.lua:1560`) or the switch persisted and prio
    re-evaluated: rung selected → chain fires → arrow on the FINAL, both times. The only field that
    would hold the arrow on the rung is `replace_at_match`, out of scope by owner instruction and
    destructive of the intended rung → FINAL progression.
  - **DERIVED**: the arrow sitting on the FINAL is therefore the chain having FIRED — the signature
    the lessons log already records for a correct chain (`replace_with` entry, 2026-08-29:
    "a correct chain moves the arrow to the replace_with target within one 7-day pass"). It matches
    Change 9's own Verification line, which expects the arrow on the FINAL within 7 days.
  - **The subject's open question is answered by the same reading.** Reaching the FINAL requires
    `match(best, FINAL) >= target_min_match 0.3`. Of the owner's two lines only `Best (all)` =
    0.94118 clears it (`Best (role)` = 0.14766 does not), so the engine's comparison used a value
    >= 0.3. **DERIVED**, corroborated by the log's `FINAL's best EXISTING match` entry, which is
    `Best (all)`-scoped. No second correctif is owed on the 0.3 bar.
  - **ASSUMED, the hole in the argument (architecture review):** two role-level entries share
    `role = light_armor` (`WA_light_armor_role`, `WA_light_support_armor_role`), which the install
    doc calls undefined. If the engine MERGES their target pools, "first declared" becomes file
    load order, `armored_light.txt` loads first, and a base-10 target of that file enabled at the
    same time would win — in that world the bump is not inert. Not claimed either way.
  - **ASSUMED, owed before any further work:** which value `WA_LIGHT_SUPPORT_ARMOR_TEMPLATE` held
    at the owner's 1941.1.2 read. `TRANSITION_MOT_FINAL` enables on 15002 / 15004 / 15007, and the
    first two leave both rungs OFF. **DERIVED** from the calculator
    (`WA_AI_TEMPLATES_effects.txt:1400-1413`): with the SOV temporary latch only 15007/15008 are
    reachable, and MOT (not MEC) means no mechanized branch — so 15007 — but the console read is
    what settles it.
  - **Rivals for the 4-year freeze of the 37 divisions, NOT fixed here.** (1) The equipment gate:
    the doc gates field upgrade on "assuming they have enough manpower and equipment for it", the
    hop is 9 `medium_armor_battalion_line` x 37 divisions, and SOV holds **3** medium / wants 38.
    `UPGRADES_DEFICIT_LIMIT_DAYS` is **365** in WA (`05_defines.lua:1456`, vanilla 60) — the "(90)"
    in the Change 9 bullet and in the lessons log is the pre-`e75346fea` value and is stale — but
    the same lesson records that a live training queue keeps the estimate above ANY such limit.
    (2) Best-match capture: "makes a copy of the best matching template", and `Best (all)` is
    `Medium Tank template H` at 0.94118, so the role's work lands on an already-medium template.
    The lessons reviewer notes this predicts movement onto another class, not a freeze, so it
    ranks second. **Dropped as a rival**: "the role wants 0" — the log carries a MEASURED positive
    control that `role_ratio` want does not gate field upgrades.
  - Reviews 2026-09-04, both on the NOT-SHIP recommendation: architecture **CONCERNS** (editing
    rules 2 and 7 — an inert value edit is a zero-behaviour delta that reads as a decision; four
    bridge blocks carry `base = 15`, not three: lines 58, 86, **112**, 142, and all four precede
    every base-10 target, so none of them overtakes an earlier declaration either), lessons
    **CONCERNS** (no recorded case of a prio raise moving an arrow; vanilla's chain is prio-driven
    because `replace_at_match 1.5` is unreachable, WA's is switch-driven at 0.8). **No CONFLICT.**
  - Checkers (tree unchanged, run as the baseline this entry rests on): `check_constants`,
    `check_ai_layers`, `check_worklist`, `check_skill_refs` exit 0; `check_templates` exits 1 on
    the same 4 pre-existing HQ slot errors in `WA_AI_TEMPLATES_hq.txt`, nothing on the
    light-support file. Full working note: scratchpad `upgrade_prio_refutation.md`.
  - Second session, same day, same brief re-issued: re-read the install doc (lines 15-17, 58, 72,
    108-117) and the file (rung 321/347 first, FINAL 380/414 last, both `base = 10`, only that pair
    enabled per value) independently and reached the same NOT-SHIP. One precision on the 0.3 bar:
    the doc compares the best match TO THE RUNG (the park template, ~1.0 on 8/5/5) against the
    FINAL, before the switch; the two imgui `Best` lines are read AFTER the switch, against the
    FINAL, so neither is the value the engine compared. **DERIVED**: the arrow on the FINAL proves
    the 0.3 bar was cleared; which value cleared it stays ASSUMED and is moot. Reviewers not
    re-run — the recorded verdicts cover the identical decision. Checkers re-run on this tree:
    same results.
- Verification — Change 10 is a non-change; what would REOPEN it: (a) an owner `wa_abg.1 SOV`
  read showing `conv-value` = 15002 or 15004 (both rungs OFF — the diagnosis moves to the generic
  rung at line 246); (b) an `imgui show ai_templates` read where the arrow is on
  `_44_TEMPORARY_TRANSITION_*` with `Best (role)` below `replace_at_match` 0.8 (the park missing
  the bar, a different defect); (c) an in-engine observation that the two `role = light_armor`
  entries share one target pool, which would break the declaration-order argument above.
- **Change 7 (owner order 2026-09-02 "vas-y, corrige : rends la fenêtre de conversion joignable
  sous 15006") — the temporary-corps path reaches the medium conversion window.** Diagnosis
  (six boxes, scratchpad `light_to_medium_diagnosis.md`), campaign `5de66942` (BHU observer,
  1936.2-1945.12, build carrying `42206fcb6`): MEASURED `WA_LIGHT_SUPPORT_ARMOR_TEMPLATE = 15006`
  on all 14 sampled SOV saves, `WA_AI_TEMPLATES_light_support_composition_latched` ABSENT on all,
  31-40 divisions on light-support shapes (tid 1487, 6 LS + 3 L + 6 mot) from 1941.1 to 1945.12,
  medium 0 in 1945.12 while SOV stocked 9 144 medium chassis (1945.1) and fielded 33 modern +
  15 heavy. Owner live read 1943.1.1: `imgui show ai_templates` arrow on
  `_44_TEMPORARY_CONVERT`, best match 0.85186 < replace_at 0.9, replace_with = `30_MOT_LIGHT_MIX`;
  `wa_abg.1 SOV`: `conv-window=0`, `sov-temporary-15006=1`, `light-role-open=0`, verdicts 1 1 1 1.
  Cause (script lines): the 15006 branch of `WA_AI_TEMPLATES_calculate_light_support_armor_template`
  ran before the 15000/15001 branch (sole writer of the composition latch) and before the conversion
  `else_if`, both of which require `_template_value = 0`; the window trigger required that latch;
  and under 15006 no enabled target pointed at a medium FINAL (CONVERT → MIX, MIX no replace_with).
  Rungs 15002-15005 were dead code for the historical park since `42206fcb6`.
  - `WA_AI_TEMPLATES_effects.txt`: the 15006 branch yields to
    `WA_AI_TEMPLATES_should_convert_light_support_to_medium_armor`; the conversion branch emits
    **15008** (temporary latch + mechanized) / **15007** (temporary latch) ahead of the MIX/pure
    values — exclusive by construction, the temporary path never writes the MIX latch.
  - `WA_AI_TEMPLATES_triggers.txt`: the window accepts EITHER latch; the park-fielded term is
    `has_template_ai_majority_unit` OR (temporary latch AND `has_template_containing_unit`) — the
    corps shape 6 LS / 3 L / 6 mot ties the majority vote (the tie ASSUMED in Change 4 is now a
    live risk, sidestepped); guard NOT (temporary latch AND `has_active_mission =
    SOV_the_greatest_tank_army`) — reviews turned the literal into ONE observation trigger,
    `WA_AI_PRODUCTION_historical_tank_park_mission_is_active` (`WA_AI_PRODUCTION_army_composition.txt`),
    now read by the window, the three corps enables and the two run-state gates.
  - `WA_AI_TEMPLATES_armored_light_support.txt` (shape SUPERSEDED by Change 9 below — the
    6/3/6 target and its majority-vote tie note describe campaign `5de66942` only): rungs
    `WA_AI_TEMPLATES_COUNTRY_SOV_LIGHT_SUPPORT_ARMOR_44_TEMPORARY_TRANSITION_MOT` (15007) / `_MEC`
    (15008), target = the shape the corps FIELDS, 6 LS / 3 L / 6 mot (tid 1487, 31 divisions in
    1945.12) — not the 12/6/4 it was built toward (lessons reviewer: a rung target that is not the
    fielded shape lets the designer drift divisions toward it while the switch waits, and 12/6/4
    shares 4 of 22 = 0.18 with the MOT FINAL, under the 0.3 bar). Arithmetic: fielded → rung
    match 1.0 ≥ 0.8; fielded → MOT FINAL 6 mot of 15 = 0.4 ≥ min_match 0.3; fielded → MEC FINAL
    shares no battalion by that count, but the identical hop (6/3/6 mot MIX → 9 M + 6 mec
    MEC_FINAL under 15005) is MEASURED live in campaign `6f52600d` (62 → 92 divisions), so the
    engine score is not the naive share — precedent, not arithmetic, carries the MEC case.
    replace_with = the existing same-group `TRANSITION_MOT_FINAL` / `_MEC_FINAL`, min_match 0.3;
    FINAL enables gain 15007/15008.
  - `WA_TEST_armor_budget.txt`: lsmix line gains `conv-value` / `majority-LS` / `containing-LS`.
  - Timeline (monthly calculator, 7-day engine re-selection): t0 = mission over + medium usable →
    next pulse emits 15007/15008, CONVERT/MIX/44_TEMPORARY disabled by flag-value equality, rung +
    FINAL enabled; t1 ≤ 7 days: rung targeted, 0.85 ≥ 0.8 → arrow to the FINAL (match(best,
    FINAL) ≥ 0.3 ASSUMED — same knob as the light chain that converted GER 1940.7 → 1944.1 in this
    campaign); t1-blocked row: if the deficit valve holds the switch for a pass, the rung target
    IS the fielded shape, so the designer has nothing to edit toward — match stays 1.0 / 0.4, no
    drift; t2 = park empties; the window lingers open while any template still contains a
    support battalion (harmless: only the FINAL is enabled) — ASSUMED that
    `has_template_containing_unit` still sees an emptied or decommissioned template; if it does
    not, the window closes a month early → 15006 → CONVERT/MIX enabled at match < 0.9 (inert),
    and if it reads true again the flag flaps 15006 ↔ 15007 monthly: each 15007 month re-arms the
    rung + FINAL for the divisions still on LS shapes, each 15006 month is today's status quo —
    a slower conversion, never a worse state. Closes on engine template deletion
    (ASSUMED timing) → 15006 re-emitted with CONVERT/MIX enabled and nothing to match. Residual:
    if emptied templates are never deleted, the flag holds 15007/15008 for good — the light chain
    carries the same residual (GER flag 5116 to 1945.12 with zero light divisions from 1944.1).
  - Positive controls from the same campaign (DERIVED): a role at want 0 still field-upgrades
    (GER budget_light 0 from 1940.7, 7 divisions on the transition shape by 1940.7, 0 light
    residue by 1944.1) and the medium role captures the FINAL shape (GER 6M+3MIS+6mec divisions
    became modern after the medium flag moved to 6611 — no light-role template carries modern).
  - Reviews 2026-09-02: architecture CONCERNS (campaign readings stripped from code comments;
    mission literal → named trigger; join-key line extended), lessons CONCERNS (rung target →
    fielded shape with the min_match arithmetic; containing-unit claim labelled ASSUMED with the
    flap row and the second console read) — all applied.
  - Checkers: `check_templates` (no VALUE/TEMPLATE mismatch; 4 pre-existing HQ slot errors
    untouched), `check_constants`, `check_ai_layers`, `check_worklist` exit 0.
- Verification — owner console, Change 7: `event wa_abg.1 SOV` on a post-mission save
  (1943.1 of `5de66942`): `conv-window=1`, `conv-value=15007` or `15008`, `containing-LS=1`, all
  four verdicts 1. Control: the same command on a pre-1942 SOV save reads `conv-window=0`,
  `conv-value=0`, `sov-temporary-15006=1`. Then `imgui show ai_templates`: arrow on
  `_44_TEMPORARY_TRANSITION_*`, best match ≥ 0.8, and within 7 days the arrow on the FINAL.
  Second read ONE MONTH after the first 15007/15008 reading (let the save run): `conv-value`
  still 15007/15008 — a fall-back to 15006 with `containing-LS=1` is the flap, the defect.
- Owner imgui read 2026-09-04 (save 1943.1 of `5de66942` reloaded on `cb5e1977f`): both
  `_44_TEMPORARY_TRANSITION_MOT/MEC` listed, arrow on `TRANSITION_MEC_FINAL` (flag 15008, the
  rung -> FINAL switch fired within the pass), `Best (all)` = `Best (role)` = "Heavy Tank template
  A" at 0.7353 — step 2 PASS. DERIVED: the engine builds the FINAL shape by copying that heavy
  template and moves the light-support divisions through the rung's field-upgrade path, as
  `6f52600d` measured for the MIX rungs. Steps 1 (`wa_abg.1` conv-value line) and 3 (one-month
  re-read, no fall-back to 15006) still owed; division movement needs a save 4-8 weeks later.
- Owner console 2026-09-04, same save run to 1943.3.24: `wa_abg.1 SOV` reads `conv-window=1
  conv-value=15008  majority-LS=1  containing-LS=1  sov-temporary-15006=0`, verdicts 1 1 1 1 —
  step 1 PASS (the majority tie did not bite). **New defect, owner-observed: the light-support
  divisions turn into HEAVY divisions.** Cause (MEASURED imgui + files): the FINAL's best existing
  match is "Heavy Tank template A" (0.7353) — heavy target 7105 is 9 heavy + 6 mec, RS 5+5 and the
  same support set as the 9 medium + 6 mec MEC_FINAL, while SOV's medium target 6111 is 7 medium +
  3 SPG + 5 mec, RS 3+3, other supports; the engine copies the best match as the field-upgrade
  destination (DERIVED from the install doc: "copy of the best matching template"). Same class of
  fault the light chain fixed with FINAL_MIS: a FINAL whose composition is not the medium role's
  CURRENT target is captured by whichever template is nearest, here the heavy one. Fix design owed
  to the owner (per-medium-value mirror of rung + FINAL, generated).
- **Change 9 (owner order 2026-09-04 "8/5/5 est le nouveau template stable pour les light support
  SOV, il doit etre utilise comme point de depart") — the rungs target the shape the park FIELDS
  in the current campaign.** Symptom, MEASURED (campaign `d1c51a6c`, BHU observer, build carrying
  `cb5e1977f`, 6 saves 1941.1-1945.8, plans.py as a module): the conversion window is ARMED —
  `WA_LIGHT_SUPPORT_ARMOR_TEMPLATE` = 15007 at 1941.1 then 15008 from 1941.4, unchanged for 43
  months — and nothing moves. 37 divisions sit on ONE template, tid 1812 `Light Support Tank
  template F` = 8 light_support_armor / 5 light_armor / 5 infantry_heavy_motorized (18 line
  battalions), flat from 1941.10 to 1945.8 (296 support battalions). No deployment conveyor on any
  of the 6 saves carries tid 1812 or any light-support template: the park is never renewed. Its
  equipment drains — light-support chassis in armies 7 530 (1941.7) -> 858 (1945.8), free stock 0
  from 1943.1, i.e. 2.9 chassis per battalion.
  Cause (script line): the rung target was calibrated on the PREVIOUS campaign's fielded shape
  (`5de66942`, tid 1487 = 6/3/6 — the shape on which the owner's imgui read showed the rung ->
  FINAL switch fire). This campaign fields 8/5/5. The rung target is a fixed literal; the fielded
  shape is emergent and changes per campaign, which is the coupling Change 8 was built to remove.
  - `WA_AI_TEMPLATES_armored_light_support.txt`: both rungs
    `..._44_TEMPORARY_TRANSITION_MOT` (15007) and `_MEC` (15008) retargeted 6/3/6 -> **8/5/5**;
    `regimental_support`, `support`, `replace_at_match` 0.8, `replace_with` (same-group FINALs)
    and `target_min_match` 0.3 untouched; block header rewritten (it stated the old arithmetic).
  - Margin, DERIVED with the header's own convention (shared battalions over the FINAL's 15): the
    MOT hop falls from 6 of 15 = 0.40 to **5 of 15 = 0.33**, still >= target_min_match 0.3 but
    thinner. The MEC hop shares none by that count and rests on the MIX-rung precedent, unchanged.
  - ASSUMED, unresolved: the engine's own match value between tid 1812 and the rung. No save
    serialises it; only `imgui show ai_templates` does.
  - Residual the owner already accepted under Change 8: a country holding medium AND heavy may
    still see the converted divisions land on a heavy template (the 9+6 FINAL's best existing
    match). This change moves the FIRST hop only; it does not touch that second-hop defect.
  - Checkers: `check_constants`, `check_ai_layers`, `check_worklist`, `check_skill_refs` exit 0.
    `check_templates` exits 1 on the 4 pre-existing HQ slot errors in
    `WA_AI_TEMPLATES_hq.txt` (file untouched, already recorded under Change 7); no finding on the
    file changed here. BOM-free, braces balanced.
  - Trade, ASSUMED and stated because the change causes it: under the header's own naive
    convention a park frozen on the OLD 6/3/6 waypoint scores 14 of 18 = 0.78 against the new
    rung, under `replace_at_match` 0.8 — i.e. this retune buys the current campaign's shape and
    may cost the previous one's. The convention is known NOT to be the engine's formula (the MEC
    hop shares zero battalions and converts anyway), so the number bounds nothing; the owner's
    ruling that 8/5/5 is the stable shape is what settles which park is optimised for.
  - Two review points carried, not resolved: the park holds 3 support companies against the
    rung's 4 + 1 regimental, so "captures at 1.0" is ASSUMED, not arithmetic — only
    `imgui show ai_templates` `Best (role)` confirms it; and the hop now demands 13 armour
    battalions where the park fields 9, with free light-support stock at 0 since 1943.1, so
    `UPGRADES_DEFICIT_LIMIT_DAYS` (90) refusing the upgrade is an unmeasured rival explanation
    for any continued freeze.
  - Untouched by this change: the owner-observed heavy-capture defect (the FINAL's best existing
    match is a heavy template). This edit moves the FIRST hop only.
  - Reviews 2026-09-04: architecture CONCERNS + lessons CONCERNS, no CONFLICT. Header repaired
    (the 1.0 claim labelled ASSUMED, the 0.33 arithmetic dropped for the MIX precedent that
    covers both hops); the trade and the two open points are the bullets above. Committed on the
    owner's direct order BEFORE the reviewers returned —
    their verdicts are owed and, if either is CONFLICT, this change is amended or reverted.
- Verification — owner console, Change 9: on a SOV save of the current campaign with
  `conv-value` 15007/15008, `imgui show ai_templates` shows the arrow on
  `_44_TEMPORARY_TRANSITION_*` with best match at or near 1.0 (the rung target IS the fielded
  shape), then within 7 days the arrow on the FINAL. Campaign probe: a save 8-12 weeks later shows
  the light-support division count falling below 37 for the first time since 1941.10.
- **Change 8 — built, then PARKED by owner order 2026-09-04.** Per-medium-value generated
  rungs + FINALs for both chains (`tools/gen_ai_armor_conversion_finals.py`, ~9 000 generated
  lines, reviews applied) live on branch `parked/armor-conversion-finals` (`e26ab824f`), not on
  `ai-rework`. Owner ruling: a massive complexity increase, against the dynamic principles;
  decision owed to the owners. **Side effect ACCEPTED meanwhile**: a country holding medium AND
  heavy may see its converting light / light-support divisions land on a heavy template (the
  9+6 FINAL's best existing match). The Change 7 window stays as shipped.
- Verification — campaign probe, Change 7: a historical-difficulty SOV save ≥ 12 months after
  the mission resolution shows the light-support division count falling toward 0 and former park
  divisions on the 9 medium + 6 mot/mec shapes; `WA_LIGHT_SUPPORT_ARMOR_TEMPLATE` reads
  15007/15008 while any template still carries a support battalion, never 15006 with
  `containing-LS=1` after the mission.
- Was parked 2026-08-31 (WIP limit, `dday-mulberry` entered on an owner task); unparked
  2026-09-02 on the owner order above, slot freed by parking `bof-commonwealth-posture`. State at the
  2026-08-31 parking:
  SHIPPED-UNTESTED — chosen for parking as the most-verified of the armor cluster: its exit-rung
  repair shares the mechanism the `armor-class-handoff` conversion chain PASSED live 2026-08-29.
  Still owed when unparked: the console runs in the Verification lines (wa_abg.1
  lsmix/conv-window, the two imgui reads).
- SHIPPED-UNTESTED (pre-parking): Changes 3-4 touch `WA_AI_TEMPLATES_effects.txt` (harnessed system); the owner
  console runs owed are listed in the Verification lines (wa_abg.1 lsmix/conv-window, the two
  imgui reads).
- Exit rungs repaired 2026-08-29 by the `armor-class-handoff` session, after its live stall
  measurement (owner imgui: match 0.8125 ≥ replace_at 0.8, switch never fires when replace_with
  points OUTSIDE its role group): the four transition rungs (15002-15005) pointed cross-group at
  `GENERIC_MEDIUM_ARMOR_30_MOT/30_MEC`. Retargeted onto two new same-group FINAL templates
  (`..._TRANSITION_MOT_FINAL`/`_MEC_FINAL`, pure-medium compositions, enabled while the flag
  holds any conversion value); exit = medium-role best-match capture, same ASSUMED and probe as
  the light chain, which PASSED live on the Apr-1941 GER save the same day.
- Scope: owner request 2026-08-29 ("vas-y, implémente") — deployed SOV 1936 tank brigades must be
  field-upgradeable to the light-support target template, so the fielded light-support count can
  reach the `[armor-role-budget]` 10k run cap instead of stalling at the army's composition
  ceiling; then (owner rulings, same day) the mission stays as written and historical difficulty
  fulfils all three bars; then the park converts to medium at end-of-run instead of
  decommissioning.
- Symptom (MEASURED, `SOV_1940_03_01_16.hoi4`, campaign 8a14581e): 8 400
  `light_tank_support_chassis` in armies vs 10 782 in stockpile; 23 divisions still on the
  8-battalion "Tankovaya brigada", 6 on the 9+6 target shape. DERIVED: full-strength ceiling of
  the current army is ~9 500 — the 10k cap is unreachable without conversion. Mission
  `SOV_the_greatest_tank_army` active, 670 days left, fails all three bars.
- Cause (MEASURED, install `common/ai_templates/_documentation.md`, target-template section):
  field upgrade only moves a division to a target's `replace_with`; the role's single target had
  `can_upgrade_in_field` but no `replace_with` and nothing matched the brigade shape — no
  destination, so no conversion, ever.
- Change (`common/ai_templates/WA_AI_TEMPLATES_armored_light_support.txt`): new target
  `WA_AI_TEMPLATES_GENERIC_LIGHT_SUPPORT_ARMOR_20_STARTER` mirroring the OOB brigade (8x
  light_support + 1x mot inf), `enable` = flag 15000 + `has_template = "Tankovaya brigada"`,
  prio 15 vs 10, `replace_at_match 0.9` / `replace_with` = 30_MOT / `target_min_match 0.3`.
  Vanilla ENG starter pattern (doc); EAI 5.0 uses enable-gated replace chains on 1.19.2.
- t0/t1/t2 walk (lessons-reviewer requirement; engine evaluation cadence unobservable, ASSUMED
  sub-monthly): t0 = flag 15000 present + brigades exist → starter enabled AND best-match 1.0 —
  gate and match are the SAME template object, so the target flips to 30_MOT the same evaluation
  and brigades convert as manpower/equipment allow (stock: +25 support chassis and 6 mot btns per
  division, 10.8k chassis available). t1 = brigades all converted, template empty: if it lingers,
  flip keeps firing (still the 1.0 match), field upgrade finds no matching division — no-op; if
  the engine deletes it, `enable` goes false the same state — file degrades to today's single
  30_MOT target. t2 residual: divisions sitting on engine-made RENAMED 8+1 copies when the
  original dies are stranded unconverted = exactly today's behaviour, never worse. ASSUMED
  (engine): deployed divisions do not migrate to copies except via field upgrade, so the stranded
  set is plausibly empty.
- Residual (architecture reviewer, ASSUMED): while the brigade exists, prio 15 could steer other
  light-support divisions toward the 8+1 STARTER shape as a detour — campaign probe watches for
  non-brigade divisions on that shape.
- Change 2 (owner ruling 2026-08-29: the mission stays as written; historical difficulty fulfils
  it, competitive will not; lever = build_army): conversion alone cannot cross 10k — wanted for
  the light role is 32 vs current 59 (the 30 OOB cavalry divisions classify into the role,
  DERIVED 29+30=59 from the 1940.3 save), so the AI builds ZERO new light-role divisions and the
  ceiling stays ~9 500. Added: `WA_AI_CONFIG_pursues_historical_tank_park` (CONFIG, original_tag
  SOV), decision trigger `WA_AI_PRODUCTION_should_build_historical_tank_park`
  (`WA_AI_PRODUCTION_army_composition.txt`) = historical difficulty + CONFIG + run open + NOT
  fielded-cap, and gate block `WA_AI_PRODUCTION_DEFAULT_historical_tank_park`
  (`WA_AI_PRODUCTION_DEFAULT_army_composition.txt`, OVERRIDE section): `build_army id =
  light_armor value = 500` + `force_build_armies value = 300` — magnitudes mirror the
  army_expansion_override block above it, the one pair with campaign precedent.
- Change 2 timeline at the real cadences (lessons-reviewer requirement; the race it prices: the
  1942.1.1 run close does not merely miss the bar, it INVERTS it — want → 0 retires the park):
  - t0 = 1940.3 (MEASURED state): 29 armor divisions, 8 400 fielded support chassis, 10 782 in
    stock, 12-factory line running. Equipment is NOT the binding constraint: conversions
    (~+1 700 to fill 23 brigades to 225) plus ~16 new divisions (3 600) draw ~5 300 < stock.
  - t1 (DERIVED, training-bound): 23 in-field conversions fill from stock as reinforcement flows;
    ~16 new 30_MOT divisions train under the force — at ASSUMED armor training ~4–6 months and
    parallel slots, deployment completes mid-to-late 1941. Fielded crosses 10 000 → cap trigger
    closes force and production line off the same measurement = mission bar 1 satisfied.
  - t2 = 1942.1.1: run closes, want → 0, park decommissions. Margin under the ASSUMED rates is
    ~3–6 months; if a campaign shows deployment slipping into 1942, the fix is a longer run for
    the mission country, not a bigger force value. ASSUMED and flagged in the block comment:
    build_army 500 / force_build_armies 300 actually push building past wanted<current — only
    id=infantry has campaign precedent; the owner `imgui show ai_division_production` read
    (light_armor Being Built > 0 with Current 59 > Wanted) is the killing measurement.
- Change 2 known limit: covers mission bars 1 (10k support) and 3 (>29 armor divisions) only.
  Bar 2 (5 000 plain light_tank_chassis in armies) was structurally unreachable — no SOV template
  outside the 30 OOB cavalry divisions (75 lights each) and the 15-per-division recon companies
  carries plain lights; ceiling ~2 900. Change 3 below is the owner-approved answer.
- Change 3 (owner approval 2026-08-29 "vas-y, fais le template mixte"): MIXED composition for the
  historical mission country — one target per role is an engine constraint (install ai_templates
  doc), so fielding both chassis means one template consuming both.
  - `WA_AI_TEMPLATES_triggers.txt`: new `WA_AI_TEMPLATES_use_mixed_light_support_armor` =
    run open + historical difficulty + `WA_AI_CONFIG_pursues_historical_tank_park`.
  - `WA_AI_TEMPLATES_armored_light_support.txt`: the role now holds an enable-exclusive pair of
    finals — pure 30_MOT (9 support + 6 mot, NOT mixed) vs 30_MOT_LIGHT_MIX (6 support + 3
    light_armor + 6 mot, mixed) — and a starter per final (`replace_with` is a static token, so
    each destination needs its own bridge; identical composition and prio 15).
  - Math (DERIVED, 25/battalion, recon 15): mixed division = 150 supports + 90 lights. At ~39
    mixed + the 6 existing pure divisions: supports ≈ 10 750 (incl. 3 550 in infantry), lights ≈
    5 850 with cavalry — both equipment bars cross. Cap interplay: at 150/div the 10k cap needs
    ~43 divisions instead of ~45 — same force lever, same shutdown.
  - Latch (lessons-reviewer requirement 1, was a CONFLICT): the composition is decided ONCE, at
    first arming, in `WA_AI_TEMPLATES_calculate_light_support_armor_template` — flag value 15000
    = pure, 15001 = mixed, latch flags `WA_AI_TEMPLATES_light_support_composition_latched` /
    `_light_support_mixed`. No template enable reads the live mixed trigger, so a mid-campaign
    difficulty change can never re-run the decommission pass on the fielded park (the
    flag-transition lesson). Exclusivity is now by flag-value equality, stronger than the NOT
    pairs the first review saw.
  - RS slack (lessons-reviewer requirement 2): MIX carries 4+4 regimental supports, not the pure
    template's 5+5 — 10 RS on 15 battalions of three types has zero grid-stacking slack
    (designer-deadlock rule). The pure template's inherited 5+5 tightness is pre-existing and
    untouched.
  - Production/fielded timeline (lessons-reviewer requirement 3 — the bars count FIELDED, the
    division math counts SLOTS; they converge only if equipment flows): t0 = latch (new campaign:
    when the run arms; the 1940.3 save: next monthly pulse). Lights needed in armor divisions ≈
    3 600 (39 × 90 + recon); stock already holds ~3 129 and cavalry carries its 2 250
    independently — the light bar is mostly STOCK-funded, the 2-factory line only covers the
    ~500 gap plus attrition. Supports needed ≈ +2 350 net over the measured 8 400; stock holds
    10 782 — also stock-funded. t1 = conversions + ~16 forced builds deploy (training-bound,
    ASSUMED 4–6 month training → mid/late 1941). t2 = 1942.1.1 run close. If a campaign shows
    either chassis starving instead, the named lever is an
    `equipment_production_min_factories_archetype` floor (need-blind, additive — use with a cap),
    not a bigger force value.
  - Residual, accepted: the 6 existing pure divisions cannot chain to MIX (their final is
    disabled under value 15001) and stay 9+6 — the math counts them as pure.
- Change 3 verification: `WA_TEST_armor_budget` gained the `lsmix` line (latched vs live trigger
  vs fielded plain lights) — owner run required, the subject enters SHIPPED-UNTESTED at commit
  because Change 3 touches a `WA_AI_*` scripted effect of a harnessed system. Campaign probe:
  under historical difficulty SOV light-role divisions mount BOTH battalion types;
  `num_equipment_in_armies@light_tank_chassis` > 5 000 before 1942; flag value is exactly one of
  15000/15001 and never flips after first arming.
- Change 4 (owner order 2026-08-29 "quand l'IA bascule aux medium/heavy, les divisions changent
  de template"): the plain-light half shipped in the CONCURRENT session (`06c485bfa` conversion
  window + rungs 5121/5122, `bf2568ae8` un-swap + retarget), whose window EXCLUDES the
  light-support country by design (`NOT light_support_armor_owns_light_role`). This change is its
  light-support twin, end-of-life for the park:
  - `WA_AI_TEMPLATES_triggers.txt`: `WA_AI_TEMPLATES_should_convert_light_support_to_medium_armor`
    = latch flag (memory the country ran the park) + run over + medium class live +
    `has_template_ai_majority_unit = light_support_armor_battalion_line` (retires the window with
    the park; syntax MEASURED vanilla `ai_strategy/SOV.txt:407`) + NOT expansion override.
  - Calculator code-14: else_if branch emits transition values — 15002 pure→MOT, 15003 pure→MEC,
    15004 MIX→MOT, 15005 MIX→MEC (MOT/MEC mirrors the medium calculator's mechanized branch;
    destination names verified post-un-swap: 30_MOT=6100, 30_MEC=6101).
  - Role file: 4 TRANSITION rungs, each targeting the park's own shape (fielded divisions match
    ~1.0 ≥ replace_at 0.8) with replace_with = the medium entry final, min_match 0.3.
  - Same ASSUMED as the light window, in writing: the engine still field-upgrades a role whose
    role_ratio want is 0 — if false, the park freezes instead of decommissioning (still better
    than decommission only if freeze is; the owner console run decides). Second ASSUMED: MIX has
    no strict majority unit (6/6/3) — if `has_template_ai_majority_unit` resolves ties away from
    light_support, the MIX park's window never opens and it decommissions as today (bounded to
    status quo, visible in the harness conv-window bit).
  - Join-key diff (lessons requirement, run by hand): calculator emissions for code 14 are
    exactly {0-clear, 15000, 15001, 15002, 15003, 15004, 15005} (Change 7 adds 15006,
    15007, 15008 — enables: TEMPORARY / _CONVERT / 30_MOT_LIGHT_MIX on 15006, the two TEMPORARY
    rungs + FINALs on 15007/15008); declared enables are 15000
    (STARTER + pure final), 15001 (STARTER_MIX + MIX final), 15002-15005 (the 4 rungs). No
    emission without a declared entry; the conversion branch sets its base value as a direct
    effect first, so no path leaves the trigger open with no value.
  - Lost-race bound (assumption a), in writing: if decommission beats conversion at the run-end
    flip, the outcome sits between today's status quo (all decommissioned) and full conversion —
    a partially converted park, never a broken state; the equipment of decommissioned divisions
    returns to stockpile as today.
  - Window close: conversion empties the park template; it lingers at 0 divisions until the
    engine deletes it (ASSUMED timing). While it lingers the window stays open harmlessly — the
    lingering template IS the 1.0 best-match, so the role target flips to the medium final every
    evaluation and field upgrade finds no matching division (same gate-and-match-same-object
    argument as the STARTER). Engine deletion → majority term false → window closes → flag
    cleared.
  - Non-retroactive: a campaign already past its run end (or predating the latch flag) has no
    park left to convert and keeps its decommission — new-campaign feature.
  - Telemetry, resolved by review: `WA_TLM_armor_roles_open` is defined as "flags the selector
    actually wrote" (registry row v34) and the committed light window already keeps its flag set
    while converting — so the flag holding 15002+ during conversion is the DEFINED semantics, not
    drift. A value guard was briefly added then reverted to keep the two windows consistent.
  - Verification: `wa_abg.1` lsmix line now prints `conv-window`; campaign probe — a SOV save
    post-1942.1 shows former park divisions on medium templates, not decommissioned; the flag
    holds 15002-15005 only while the majority term is true. Owner console run decides assumption
    (a) — the decommission-vs-conversion race has a measured lost precedent, so SHIPPED-UNTESTED
    until observed.
- Change 5 (owner order 2026-08-29 "ajoute un nettoyage de ces divisions passives"): AI-only
  cavalry cleanup in the mission itself (`common/decisions/SOV_factions.txt`, complete_effect +
  timeout_effect): `delete_unit_template_and_units` on "Kavaleriyskaya Diviziya" with
  `disband = yes` (refunds equipment+manpower — MEASURED effects_documentation.md:3493), gated
  `is_ai` + `has_template`. Order matters and is free: the effect fires AFTER the availability
  bars passed, so the cavalry's 2 250 fielded lights still count at the test. A human SOV keeps
  its cavalry. Known cost, owner-accepted: on timeout (~1942.1) 30 divisions leave the fronts
  mid-war; their equipment returns to stock. Probe: post-resolution SOV save has zero divisions
  on the cavalry template (AI) and `politics` shows the mission resolved.
- **Campaign `6f52600d` verdict (2026-08-29, BHU observer, 118 monthly saves 1936.2-1945.11,
  historical difficulty, `wa_tlm_version = 34`, first campaign carrying Changes 1-5): the CHAIN
  works, the MISSION timed out.** MEASURED: mission still `active` with `days=0` at 1942.1.1,
  `re_enable_cooldown` at 1942.2, and no +100 armour-mastery step in the doctrine ledger (positive
  control: ENG +53 the same month) — TIMEOUT, not complete. Bars: fielded support chassis peaked
  **9 078** (1941.8) vs 10 000; plain lights **4 911** (1941.6) vs 5 000; armor divisions 63 > 29
  met. Conversion PASSED: brigada 21 → 0 by 1941.9 while the MIX park rose 15 → 62 (flag 15001,
  latch stamped once 1938.4.1, never rewritten); the pure shape never fielded. Post-run conversion
  PASSED: flag 15005 by 1942.3, medium+heavy park 6 → 92 divisions (1942.6 → 1945.10) on the
  MEC_FINAL 9+6 shape; budget handoff agrees (light 0 / medium 17 at 1942.3). Industry followed
  then over-corrected: support line 0 → 58 factories (1940.9) → 38 (1942.1), terminated by 1942.9;
  the medium ramp lagged 18 months (30 factories 1941.6-1942.9, 84 at 1943.6, heavy took the freed
  capacity first). Cavalry cleanup (Change 5) was a NO-OP: the template left the save between
  1941.6 and 1941.7 (pre-timeout attrition/decommission), so the `has_template` guard was false —
  goal met by another path, not a defect. DERIVED causes of the miss: (1) at 150 supports/division
  the 10k bar needs ~68 filled divisions and the army peaked at 62 — equipment was NOT binding
  (stock 10 184 at 1941.6); (2) the division surge started only with the 1940 budget rung and the
  light share was diluted to 8 in 1941 when medium/heavy opened mid-run (MEASURED
  `wa_ai_armor_budget`: 10 → 8 → 0); (3) the Change 3 math counted ~3 550 supports in infantry —
  the carrying template (`Strelkovaya Diviziya`) was replaced by 1941.3 and that contribution
  evaporated. Residues watched, NOT admitted (owner decision owed): 9 divisions stranded on
  degraded light-support shapes at 1945.10 (strength 50-60 vs 400-600 for the mediums, conversion
  tail 3.5 years); a 24-division "Light Cavalry template A" burst 1942.2-1942.6 in the re-target
  window.
- Change 6 (owner order 2026-08-29 "dans l'idéal, l'ia doit réussir la mission avant barbarossa —
  implémente"): two calibration levers, from the arithmetic above, neither touching the mission
  bars (owner ruling: the mission stays as written) nor the force values (62 fielded vs want ~8
  proves the force already pushes past want).
  - MIX composition 6/3/6 → **7/3/5** (175 supports + 90 lights per division): the 10k bar crosses
    at ~59 filled divisions — the count this campaign reached by mid-1941 — instead of ~68. The
    two TRANSITION_MIX rungs (15004/15005) follow to 7/3/5 so their `replace_at_match 0.8` keeps
    matching the park at ~1.0; a mid-campaign 6/3/6 division matches the new target at 14/15 ≈
    0.93, so parked saves walk up by ordinary field upgrade. Cap interplay: at 175/div the fielded
    cap closes at ~57 divisions — same shutdown lever, comment on the constant updated. RS
    unchanged (4+4 on 15 battalions).
  - Armor-budget light floor, section 2b of `WA_AI_ARMOR_BUDGET_reconcile`: while the run is open
    the light slot floors at `constant:wa_ai_production.army_composition.tank_park_light_floor`
    (= 15, the 1940 rung) and infantry pays the difference — kills both the early-rung brake
    (5/10 pre-1940) and the 1941 dilution. Gate = new DECISION trigger
    `WA_AI_PRODUCTION_should_floor_tank_park_budget` = the build-force gate MINUS the fielded-cap
    term, deliberately: the cap must stop BUILDING, but dropping the WANT at the cap re-arms the
    decommission race on the fielded park (the want→0 inversion this subject already prices). No
    cap term = no flap; engage at role-open + release at run-close = 2 extra transitions per
    campaign, inside the reconcile's entry bound. The file header's "never a second budget lever"
    sentence now names this one gated exception. `WA_TEST_armor_budget` re-types the floor
    (contract rule 4, new `park-floor-add` field in the expect log) so V2/V3 stay honest on the
    park country.
  - ASSUMED, named: that the pre-1940 surge brake IS the budget rung — the coincidence (rung
    10→15 and the factory ramp 8→58 both landing in 1940) is DERIVED, not pinned. If the next
    campaign still shows the surge waiting for 1940 with the floor active from 1936, the brake is
    elsewhere (training slots / deployment cadence) and the next lever is not a bigger share.
  - Reviews 2026-08-29 (lessons CONCERNS + architecture CONCERNS), repairs applied:
    (1) `tank_park_light_floor = 15` reworded as an INDEPENDENT value calibrated to the park —
    the equality with `armor_budget_1940` is coincidence, not derivation, stated on the constant
    (the alternative, a registry mirror, would force the floor to follow every ramp retune);
    (2) the harness now re-types the GATE from its four terms instead of calling the shipped
    trigger, so a gate defect surfaces as a C/D mismatch; (3) early-success walk added below;
    (4) RS-grid reachability discharged empirically below.
  - Early-success walk (lessons req. — no gate term reads mission resolution; monthly reconcile
    cadence): t0 mission completes early (say 1941.4) → complete_effect fires, cavalry cleanup
    runs, floor still armed; t1..run-close (≤ 9 pulses) → light want holds 15, which maps to a
    division want BELOW the ~57-division fielded park (measured this campaign: want ~8-10 ≈
    unbuilt while fielded 62), and the build force + production line are already stopped by their
    own cap term — so the overshoot builds ZERO extra divisions; the floor only prevents the
    want-collapse decommission race, which is its purpose. t2 = 1942.1.1 window close → floor
    releases in the same pulse the light role closes; one retirement set, as in the timeout case.
    Bound: the early-success branch emits no additional entries at all.
  - RS-grid reachability, discharged empirically (lessons req.): campaign `6f52600d` MEASURED the
    engine field-upgrading 92 divisions onto the 9+6 MEC_FINAL shape (15 battalions, 5+5 = 10
    regimental supports) and 62 onto the three-type 6/3/6 MIX (8 RS) from 8+1 brigades — both
    strictly harder cases than one greedy mot→support edit from 6/3/6 to 7/3/5 under the same
    8 RS (fewer RS than the 9+6 precedent, same battalion count, match 14/15 ≈ 0.93). Any grid
    rule that forbade 7/3/5+4+4 would have forbidden what the campaign measured working.
  - Checkers after repairs: `check_constants` / `check_ai_layers` / `check_templates` /
    `check_worklist` all exit 0.
- Verification — owner live check: `tag SOV` then `imgui show ai_templates` (install doc,
  Tips section) on the 1940.3 save — the light_armor role must show the STARTER→30_MOT chain with
  "Tankovaya brigada" as best match. The build_army-forces-past-want assumption is SETTLED by
  campaign `6f52600d` (62 fielded against want ~8): no console read owed on it any more.
- Verification — owner console, Change 6: `event wa_abg.1 SOV` on any pre-1942 SOV save reads
  `park-floor-add` > 0 in the expect line, `light=15`, and all four verdicts at 1. Control: the
  same command on a non-park country reads `park-floor-add=0` with verdicts unchanged.
- Verification — campaign probe (updated for Change 6): divisions on the 8+1 shape falling toward
  0, the MIX park on the 7/3/5 shape, `num_equipment_in_armies@light_tank_support_chassis`
  crossing 10 000 and the MISSION resolving as COMPLETE (gone from `active_timed_decision` with
  the +100 armour-mastery step in the doctrine ledger) BEFORE Barbarossa; zero NEW divisions
  built on the STARTER shape.
- Closed when: a historical-difficulty campaign shows SOV completing `SOV_the_greatest_tank_army`
  before 1941.6, with former brigades fielded on the 7/3/5 MIX shape. Change 7 adds: the same campaign,
  ≥ 12 months after the mission resolves, fields 0 divisions on light-support shapes and the
  former park on medium shapes. (Supersedes the pre-Change-3
  criterion "≥ 1 former brigade on the 9+6 shape AND fielded support > 9 500", which the pure
  shape can never satisfy under historical difficulty — the MIX is what arms there.)
- Out of scope note SUPERSEDED by campaign `6f52600d`: bar 3 (30 armor divisions) was MET (63) and
  bar 2 (5 000 plain lights) peaked 98% under the MIX design — both reachable; mission-side
  alignment is no longer needed.

### armor-budget-ramp — PARKED (2026-08-29)
- PARKED state: code SHIPPED 2026-08-29, owner console run STILL OWED (Verification lines below
  unchanged and still the exit). Parked, not closed, only to keep the OPEN WIP limit at 4 when
  `light-support-conversion` opened; nothing about the fix or its evidence changed. Un-park it by
  restoring the `SHIPPED-UNTESTED (2026-08-29)` heading.
- Scope: owner order 2026-08-29 — the armour share of the wanted-division mix must grow with the
  era instead of jumping to its terminal size the month a country unlocks its first chassis.
  Successor to the CLOSED `armor-role-budget`, which fixed how the budget is SHARED between tank
  roles; this one fixes its SIZE over time.
- Symptom (MEASURED, owner `imgui show ai_division_production`, GER 1939): 84 wanted divisions,
  `light_armor` current 12 / wanted 21, infantry 57 / 55, mountaineers 7 / 8 — infantry `Being
  Built` 0. Owner report: GER never reaches its ~1.5M-men target for the Poland campaign.
- Cause (MEASURED, script): `constant:wa_ai_production.army_composition.armor_budget_total = 25`
  was a single flat number consumed by `WA_AI_ARMOR_BUDGET_reconcile`
  (`common/scripted_effects/WA_AI_PRODUCTION_armor_budget.txt`), so the 1942-sized armour share
  applied from the first month a tank role opened.
- Change: the budget becomes a calendar ladder — `armor_budget_start = 5` (start..1938.12.31),
  `_1939 = 10`, `_1940 = 15`, `_1941 = 20`, `_total = 25` from 1942 (terminal). Ladder in the
  reconcile; the console harness `WA_TEST_armor_budget.txt` re-types it (contract rule 4) and the
  four boundary dates are registry-mirrored (`armor_budget_ramp_boundary_*`) so the two copies
  cannot drift.
- Which of the two states this moves: the role SHARE, not the wanted-division TOTAL. role_ratio
  only redistributes the 84; the total is set by the `WANTED_UNITS_WEIGHT_*` defines and belongs
  to `division-target-scaling`. DERIVED for GER 1939 (one open tank role): 8 armour / 8 mountain /
  67 infantry instead of 21 / 8 / 55.
- The ramp does NOT move manpower, MEASURED 2026-08-29 (sum of `manpower` in `common/units/` over
  each `target_template`): a WA armour division is the same 15 line battalions as an infantry one —
  infantry 1004 = 18 200 men, light armour 5100 = 18 900, mountaineers 2002 = 20 700. Weighted
  average per division 18 625 before the ramp and 18 520 after: 0.6%. Its payoff is EQUIPMENT cost,
  not head-count. Any claim that this subject fixes the owner's 1.5M-men target is false — that is
  `division-target-scaling`'s formula, and `WANTED_UNITS_MANPOWER_DIVISOR = 17250`
  (`05_defines.lua:1358`) is the engine's own statement of the same division size.
- Keyed on the DATE and not on armour tech, because the tech unlock is the event that produced the
  jump. TIME-ONLY BY DESIGN: a country at war in 1937 stays at rung 5 with no war-state override.
- Zero-share floor (DERIVED, every open-role combination at rung 5): 5 / 3+2 / 4+1 / 2+2+1 — no
  slot floors to 0, so the engine's decommission-on-zero-share path is never armed.
- Entry accumulation (DERIVED, monthly cadence, three roles open): Dec-1938 pulse 0 entries,
  Jan-1939 pulse 4, Feb-1939 pulse 0. Four rungs per campaign take the documented bound from ~50
  to under 100 entries per country, against AIFC's ~250/year. Monthly interpolation was rejected
  for this reason and the rejection is written into the effect header.
- Mid-campaign load (ASSUMED — no lesson covers a role want dropping below current): a pre-1939
  save resumed on this build sees the armour want fall 25 → 5 on the first reconcile. Nothing
  recorded says the engine decommissions fielded divisions of a role whose want merely shrinks.
  Probe: owner `imgui show ai_division_production` on a resumed pre-1939 save one pulse after
  load — every armour row still present with a non-zero want.
- Closed when: a harness run (`event wa_abg.1 <TAG>`) on TWO different rungs pasted here shows all
  four verdicts at 1 with `budget=` reading the rung for that year; and a 1939 GER window shows
  wanted `light_armor` near 10% of the wanted total with infantry `Being Built` above 0.

### armor-ladder-integrity — PARKED (2026-09-01)
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build through `cddb2f605d`, normal = historical difficulty DERIVED): literal Closed-when MET (ITA light template K, JAP light A, GER light C carry `light_tank_destroyer_company_regimental`) but the fixed branch is NOT EXERCISED: no country ever sat on 5117-5120 (MEASURED, 7 saves). Harness `wa_test_tmpl.1` still owed.
- Parked 2026-09-01 (WIP limit, `armor-prod-war-floor` enters on an owner task). State at
  parking: SHIPPED-UNTESTED, waiting only on the owner console runs in its verification line;
  no code work pending.
- SHIPPED-UNTESTED as of the flattening ship below: it rewrites seven calculators inside an
  effect an on_action calls, which is exactly the size of change the owner console-test rule
  covers. Owed: `event wa_test_tmpl.1 <TAG>` and `event wa_test_tmpl.2 <TAG>` output pasted here.
  Everything ABOVE that ship was structural and script-verified, and nothing there is owed.
- Scope: owner request 2026-08-29, after the duplicate template names surfaced during
  `modern-chassis-tier`. Intended behaviour: the armour template ladder always selects a template
  that mounts everything the country can actually build, and every template it can select exists
  and is reachable. Found by auditing the ladders mechanically rather than by reading them.
- Defect class, MEASURED: two `ai_template` entries under ONE key inside a role group means only
  one is reachable, and the flag value written for the other selects nothing — the country silently
  keeps its previous template. Four such pairs existed. Nothing in the game logs it.
- Fixed (`903bb73ad`): medium 6108/6109/6110 shared their names with 6105/6106/6107; the
  distinguishing `MEDIUM_ASSAULT` term was missing (their ladder branches carry
  `WA_AI_TEMPLATES_use_medium_assault_armor` and their regimental slot mounts
  `medium_assault_gun_company_regimental`). Light 5105 shared its name with 5107.
- Fixed (`903bb73ad`): medium 6107 and 6110 carried `medium_infantry_support_armor_battalion_line`
  inside their `support` block — a line battalion in a divisional support slot, where all four
  siblings carry `medium_infantry_support_company_divisional`.
- Fixed (`004c2aa4f`): light 5105 and 5107 also shared their ladder CONDITION, so 5107 won the
  else_if chain and 5105 was dead twice over. Traced: `d7e227e49` created 5107 as a duplicate of
  5108; `811e731b5` retargeted it onto 5105's condition. 5105 is now the SPAA-less twin of 5107 —
  the shape the medium ladder already uses with 6105/6106/6107 — with its regimental pair repaired.
  The identification is MEASURED, not inferred: across the armour role the regimental pair is
  invariably ONE artillery-type company (pack artillery, else assault gun, else SPG, by unlock)
  plus ONE anti-tank-type company (anti-tank, else tank destroyer), and 5105 was the only template
  of 74 that broke it — zero artillery, two anti-tank. That is what marks it as the botched copy.
- Fixed (`004c2aa4f`): heavy 7003 deleted, defined but selected by no branch. The 20-width branch
  of every armour class has exactly two variants (mechanized, motorized) and no component
  sub-branches, so it had no home. Inert content that reads as an available variant is a trap.
- Fixed (this ship) — `[light-td-coverage]`: the three TD-bearing light variants all required
  light SPAA, so a country holding light tank destroyers but no SPAA fell to 5101/5102 and fielded
  neither its TD battalion nor its TD company. Added 5117 (TD), 5118 (TD + SPAA), 5119 (SPG + TD),
  5120 (assault + TD), each placed BELOW the variant it is the reduced form of, so no existing
  capability set changes hands. 5119 sits below 5105 on purpose: a country with TDs, SPG and
  infantry-support tanks keeps 5105's infantry support instead of trading it for the SPG battalion.
- Fixed (this ship): restoring 5105's `heavy_anti_air_mot_company_divisional`. Removing its light
  SPAA company left it the only light template with NO air-defence company at all — a defect this
  session introduced and the AA audit caught. Every light template carries exactly one AA company:
  `heavy_anti_air_mot` without light SPAA, `light_self_propelled_anti_air` with it.
- Simulation, MEASURED (light role, all 24 reachable capability sets — SPG and assault are mutually
  exclusive by `WA_AI_TEMPLATES_use_light_assault_armor`, so the space is 2 x 3 x 2 x 2): sets where
  the selected template drops something the country can build went **16 -> 12**, and sets where a
  TD-capable country fields NO tank destroyer went **4 -> 0**.
- KNOWN REMAINING, not fixed, needs an owner decision: 12 of 24 light sets still lose an artillery
  tier (pack artillery instead of SPG or assault gun), an SPAA company, or trade infantry support
  for the SPG battalion. Closing them all is not more branches — the ladder is a 3 x 2 x 2 x 2 cross
  product and hand-writing it is exactly how the four duplicate pairs above got in. The real fix is
  to GENERATE the light 30-width ladder and its templates the way
  `tools/gen/gen_ai_medium_modern_mirror.py` generates the modern-chassis mirror. That is a rewrite of a
  file the collaborator also edits, and it renumbers live values, so it is not started.
- Tooling (this ship, owner request 2026-08-29): the audits below were run by hand and would have
  rotted the moment nobody re-ran them. `python tools/check_templates.py` now holds them
  mechanically — it parses the eleven calculators, rebuilds every if/else_if chain (both the
  sibling and the nested spelling), computes the values each role can actually reach including the
  +100 hospital and +500 chassis mirrors, and cross-checks that set against `common/ai_templates/`
  both ways. Eight rules: VALUE-NO-TEMPLATE, TEMPLATE-NO-VALUE, DUP-CONDITION, UNREACHABLE-BRANCH,
  DUP-TEMPLATE-NAME, SLOT-SUFFIX-MISMATCH, NO-DIRECT-EFFECT, ELSE-SEPARATED. `--selftest` mutates a
  fixture once per rule and fails if any rule does not fire on the input built to break it.
- Non-regression, MEASURED: run against `903bb73ad~1` (a git worktree at the commit before the
  hand fixes) it reports 4 DUP-TEMPLATE-NAME, 4 SLOT-SUFFIX-MISMATCH and 1 DUP-CONDITION — the
  same defects this subject found by reading. The rules are not inert.
- Flattened (this ship): the seven calculators with branches — infantry, mountaineer, marines,
  light, medium, heavy, suppression — are now flat first-match-wins sequences. Each branch is an
  independent `if` that tests `check_variable = { _template_claimed = 0 }` and sets it to 1 when
  it takes the role, so file order IS priority and no branch nests inside another. Zero `else` and
  zero `_weird_debug` remain in the seven. The `_template_claimed` guard is enforced by
  `check_templates.py` (CLAIM-GUARD-MISSING): a branch added later without both halves is an
  ERROR, not a silent overwrite of a higher-priority branch.
- Why it had to be flattened, MEASURED: the nested form was AMBIGUOUS and no syntactic rule
  recovers the intent. An `else` that sits inside one `if` and follows another means "not the
  OUTER if" in infantry/marines/light/medium/heavy, and "not the INNER if" in mountaineer. Read
  one way the five ladders were broken; read the other way mountaineer was broken — handing
  2002/2003 to a country that wants no mountain divisions at all, the decommission trap the
  garrison header describes. The flat form is correct under both readings.
- Equivalence, MEASURED: a boolean sweep of every calculator over every assignment of the
  triggers it reads (35 316 cells; `equiv.py`, an interpreter run against both file versions).
  Against the outer-if reading: heavy/light/medium/marines/suppression/motorized/mechanized/
  light_support all IDENTICAL, infantry differs in exactly one cell (the 1002 fix below), and
  mountaineer differs in the six cells that were the bug.
- Fixed (this ship) — `[templates-motorised-20w]`: infantry 1002 was declared and written by no
  calculator. It is the motorised twin of the 20-width 1001, the shape 1005/1006 already have at
  30 width, so a rich army in marsh or mountain terrain fielded the horse-drawn line and its
  motorised regimental companies went unused. Now selected on `marsh_or_mountain` +
  `can_motorize_support`. 1001 takes no hospital mirror — no 1101 exists.
- NOT resolved, and the flattening does not answer it: the owner ruling that a scripted-effect
  `if` block needs an effect of its own, which is what the six `_weird_debug` sentinels were
  supplying. The flat form gives every block two real effects, so the question no longer applies
  to these seven — but `check_templates.py` keeps the NO-DIRECT-EFFECT rule for whatever is
  written next.
- Harness (this ship): `common/scripted_effects/WA_TEST_templates.txt` +
  `events/wa_test_templates.txt`, contract v1. Its measurement is that
  `has_country_flag = WA_<TYPE>_TEMPLATE` with no `value` term is true exactly when the role holds
  a non-zero value, so a `used=1 set=0` pair on any role names the silent failure directly.
  `wa_test_tmpl.2` runs a real pass and prints pre/post, which a missing claim guard would split.
- Verification: `python tools/check_templates.py` — **0 ERROR, 0 WARN** (was 0/17 before the
  flattening: 16 NO-DIRECT-EFFECT, 3 ELSE-SEPARATED and the dead 1002 are all gone).
  `--selftest` exit 0 with nine rules, each firing on the input built to break it.
  `python tools/check_constants.py`, `python tools/check_worklist.py` both clean.
- Verification OWED to the owner, in an observer game: `event wa_test_tmpl.1 <TAG>` on a major
  reads no `used=1 set=0` pair on any role; on a country with heavy_inf + marsh_or_mountain +
  can_motorize it reads `value=1002`; `event wa_test_tmpl.2 <TAG>` prints pre and post that match
  line for line. Control: `wa_test_tmpl.1` on a 1936 minor before its infantry focus reads
  `admit : ... 0` and every `set=` legitimately 0.
- Campaign-probe attempt 2026-09-04 (`5d2a391c`, build commits `903bb73ad`/`004c2aa4f`/
  `ac7a3e78b`/`1785e5a91` confirmed live): FAILED to find a qualifying case — MEASURED JAP/ITA/GER
  all researched a light tank-destroyer tech by 1944.6-1944.12 (`jap_light_td_tank_3`,
  `ita_light_td_tank_1/2/4`, `ger_light_td_tank_1/2/4`) but field ZERO light-armour templates at
  that point (all switched to medium doctrine); one `light_tank_destroyer` battalion appears
  embedded in a medium-chassis template (JAP) and a cavalry template (GER), never a dedicated
  light-armour one. POL/HUN/ROM/SOV had not researched light TD tech in either save checked.
  DERIVED: likely a doctrine-timing gap — `WA_AI_CONFIG_switch_from_light_to_medium_armor`
  (`date > 1940.1.1`) typically moves majors off light armour before they research light TDs on
  this campaign's timeline — NOT confirmed as a residual defect in the 5117-5120 fix itself.
  Closed-when criterion NOT met on this campaign; needs either a minor that keeps light doctrine
  into its light-TD-tech window, or the owner's own `wa_test_tmpl` harness run.
- Closed when: a campaign shows a light-armour AI that researched light tank destroyers fielding a
  template that contains them (the 4 -> 0 result above, confirmed in a save rather than in a
  simulation).

### swi-militia — PARKED (2026-08-29)
- PARKED state: code SHIPPED 2026-08-28, owner console run STILL OWED (the Verification lines
  below are unchanged and still the exit). Parked, not closed, only to keep the OPEN WIP limit at
  4 when `mech-window` opened; nothing about the fix or its evidence changed. Un-park it by
  restoring the `SHIPPED-UNTESTED (2026-08-28)` heading.
- Scope: owner request 2026-08-28 — "the Swiss tree can't create or recruit any division".
  Intended behaviour: a Switzerland that starts under the Citizen Militia system can actually
  raise, activate and later professionalise that militia.
- Symptom (MEASURED, mod files, no save needed): Switzerland starts with
  `country_lock_all_division_template = yes` (`history/countries/SWI - Switzerland.txt:175`), so
  no template can be CREATED. Separately, the Swiss Citizen Militia — the one template the Swiss
  mechanic is built around — had its whole activation/conversion/penalty chain broken (cause
  below). The special-forces cap is NOT part of this symptom: MEASURED `31/55` on HEAD, 24 free
  battalions (see the fix-2 retraction).
- Cause (MEASURED, script lines): the unit-rename pass split vanilla `militia` into
  `militia_light_horse_battalion_line` / `militia_heavy_horse_battalion_line`. The template
  BUILDER was rewritten to heavy, the three template READERS were left on light —
  `common/decisions/SWI.txt:4246` (`has_template_majority_unit`, gates `SWI_activate_militia`),
  `common/scripted_effects/SWI_scripted_effects.txt` `SWI_turn_militias_into_regulars`
  (`division_has_majority_template`, the professionalisation conversion) and
  `SWI_dormant_citizen_militia` (`common/dynamic_modifiers/bba_dynamic_modifiers.txt:1378-1386`,
  five `modifier_army_sub_unit_militia_light_*` lines). All three matched nothing.
- Fix 1 (SHIPPED, uncommitted): `SWI_upgrade_template_and_divisions` now builds the Swiss Citizen
  Militia from `militia_light_horse_battalion_line` only (6 regiment lines), restoring vanilla's
  single-sub-unit template. Rejected alternative — repoint the three readers at heavy: rejected
  because the template is MIXED after the first upgrade and heavy ties light at levels 2, 6 and
  10 (10H/10L at max), so "majority" would still fail at max level whichever unit the readers
  name, and one dynamic modifier cannot cover two sub-units. Light is also the 1:1 port of
  vanilla `militia` (abbreviation MIL, `need = { infantry_equipment }` only).
- Verification (owner, console, any 1936 Switzerland game): `tag SWI`, then (a) the Swiss Citizen
  Militia template is recruitable and the counter reads 0/6; (b) the decision "Activate Militias"
  is available and not greyed; (c) after `add_ideas`/focus path to `SWI_professionalize_militias`,
  existing militia divisions convert to "Swiss Infantry Division". All three fail on HEAD before
  this change.
- Fix 2 — RETRACTED 2026-08-28, my premise was FALSE. I claimed Switzerland was pinned at
  `31/10` special forces and shipped a `special_forces_min = 24` idea for it. MEASURED (owner
  screenshot, HEAD, Division Templates screen): the readout is **`31/55`** — 24 free battalions,
  the cap was never binding. `SWI_alpine_army` (idea + history line + localisation) reverted;
  only fix 1 remains. Where 55 comes from is still UNKNOWN: it is not
  `max(SPECIAL_FORCES_CAP_MIN 10, 0.02 x 56 regular battalions)` from
  `common/defines/05_defines.lua:116-117`, nor the vanilla `max(24, 0.05 x 56)`, and no other
  `special_forces_min` / `special_forces_cap` source in `common/` applies to SWI at start. The
  lesson is the one this file keeps re-learning: a define read off the file is not the number the
  engine used — read the in-game tooltip before building on it.
- Fix 3 (SHIPPED, uncommitted) — the ACTUAL "cannot recruit", from the owner's third screenshot
  (decommissioned templates shown): Switzerland has 9 templates and 7 are DECOMMISSIONED,
  including `Swiss Citizen Militia` at **0/36** — the AI had raised the cap to 36 via
  `SWI_broaden_militias` and never trained one. MEASURED chain:
  (a) `common/ai_strategy/SWI.txt:213-229` still ships `SWI_template_design` with
      `ai_strategy = { type = template_prio  id = militias  value = 100000 }`;
  (b) the ONLY file that ever defined `role = militias` for SWI was vanilla
      `common/ai_templates/templates_SWI.txt` (`available_for = { SWI }`, target `militia = 9`);
  (c) `descriptor.mod` has `replace_path="common/ai_templates"`, so that file is DELETED from the
      running game, and WA's replacement folder defines no `militias` role at all (roles present:
      cavalry, heavy_armor, infantry x2, light_armor x2, marines, mechanized, medium_armor,
      modern_armor, motorized, mountaineers, suppression).
  DERIVED: the Swiss AI is aimed at a role no file defines, so its wanted militia count is zero
  (install `common/ai_templates/_documentation.md`: "The AI strategy `role_ratio` determines how
  many divisions the AI wants for each role"). ASSUMED, in no doc: that the same missing role is
  also why the engine decommissioned the militia and the other unmatched scripted templates.
  Fix: new `common/ai_templates/WA_AI_TEMPLATES_COUNTRY_SWI_militia.txt` — a `militias` role-level
  entry, `available_for = { SWI }`, `upgrade_prio = { factor = 0 }` (the template is
  `is_locked = yes`; the AI must not spend army XP trying to edit what it cannot edit), target =
  20x `militia_light_horse_battalion_line`, the end state of the scripted template after fix 1.
- Fix 4 (SHIPPED, uncommitted, owner decision 2026-08-28: Switzerland-scoped lever, not a global
  floor and not a re-tune of the weights). MEASURED (`imgui show ai_division_production`, SWI):
  21 active / **4 wanted** — fronts 25 x 0.08 = 2.00, factories 40 x 0.09 = 3.60, manpower
  65 x 0.07 = 4.55, threat 0.72; per-role militias 3/0, infantry 13/4, mountaineers 5/0. Full
  analysis in `division-target-scaling` (COUNTER-EXAMPLE bullet). New SWI-only idea
  `SWI_nation_in_arms` (`common/ideas/switzerland.txt`, `ai_desired_divisions_factor = 10`),
  added unconditionally in `history/countries/SWI - Switzerland.txt` so both DLC branches get it,
  plus name/desc/tooltip in `localisation/replace/afo_focus_l_english.yml`.
  Value derivation, and it is a DERIVED estimate not a measured one: the readout shows wanted 4
  while `SWI_citizen_militia_1` already contributes `ai_desired_divisions_factor = 1`, so the
  observed 4 corresponds to a total factor of about 2; a total of ~12 lands wanted near 24, i.e.
  just above the 21 divisions Switzerland already fields. **10 is therefore a first cut to be
  re-read in game, not a computed constant** — one number to change if the readout lands wrong.
  Carrier is a NEW idea for the same reason fix 2 could not use `armed_neutrality`: that one is
  shared with FIN/GRE and removed by `swiss.1`; `SWI_swiss_neutrality` cancels on war and
  `SWI_citizen_militia_1` is swapped out by professionalisation (which would silently drop 1 from
  the total — harmless at 12, but only because the new idea carries the bulk).
- Verification for fix 4 (owner, any Swiss save): `imgui show ai_division_production` for SWI
  shows `Nr Wanted Divisions` ABOVE `Nr Active Divisions` (target ~24 vs 21), and the per-role
  table gives `militias` a non-zero Wanted. If wanted lands far above ~24, lower the 10.
- Verification for fix 3 (owner, any Swiss save): `imgui show ai_division_production` for SWI
  lists a `militias` row with a non-zero wanted count; `Swiss Citizen Militia` is no longer
  decommissioned and its counter climbs off 0/36.
- Fix 5 (SHIPPED, uncommitted) — owner report 2026-08-28, blank focus title in the Swiss tree.
  Adjacent to this subject, not part of it: it is localisation, not recruitment. It has NO subject
  of its own only because the OPEN section is at the WIP limit; comment tag is `# [swi-loc]`.
  MEASURED: `SWI_purchase_german_planes` renders empty. Its vanilla loc is
  `SWI_purchase_german_planes: "[SWI_purchase_fascist_planes_name]"` — a SCRIPTED-loc indirection.
  `descriptor.mod:66` has `replace_path="common/scripted_localisation"`, which deletes vanilla's
  `BBA_Switzerland_scripted_loc.txt`, and WA never shipped a replacement — so all 25 of its keys
  resolve to the empty string while the vanilla .yml that references them still loads
  (localisation is NOT replace_path'd). Same failure class as fix 3.
  Fix: restored the file verbatim as `common/scripted_localisation/BBA_Switzerland_scripted_loc.txt`
  after checking every symbol it reads still exists in WA — 5 triggers
  (`SWI_country_has_alpine_states`, `_opinion_is_excellent`, `_opinion_is_good`,
  `SWI_dem_usa_valid_to_buy_planes`, `SWI_is_country_to_balance`) and 7 variables
  (`SWI_biggest_fascist`, `_confederation_president`, `_councilor_1`, `_angriest_country`,
  `_influence_target_state`, `_state_being_claimed`, `_last_angriest_country`). All present.
- Verification for fix 5 (owner, Swiss focus tree): the focus above "Ban the Swiss Communist
  Party" reads "Purchase German Planes" (or "Purchase Planes from Fascist Neighbor" when the
  biggest fascist neighbour is not GER), and no other Swiss focus/decision title is blank.
- Observation outside this subject, NOT admitted (one line per the admission rule): MEASURED,
  `replace_path="common/scripted_localisation"` drops **30** vanilla scripted-loc files, ~900 keys
  (largest: `FR_SCRIPTING_FULL_AUTOMATED` 337, `TOA_shared_military_branch` 120,
  `WTT_china_political_struggle` 100, `WUW_GER` 62, `TAOG_AST` 48, `BBA_ethiopia` 46). Switzerland
  proves at least some of that is unintentional. A sweep would need, per file, a check that the
  keys are still referenced and the symbols still exist. Owner call whether it becomes a subject.
- Observation outside this subject, NOT admitted (one line per the admission rule): MEASURED,
  `SWI_expanded_special_forces` (the reward of focus `SWI_expand_special_forces`) is INERT under
  WA's numbers — `special_forces_cap = 0.3` scales the 2% path (`0.026 x 56 = 1.5`), which never
  beats the floor for a country this small. Every percentage-only `special_forces_cap` grant in
  the mod has the same problem. Owner call whether it becomes a subject.
- Closed when: the owner pastes (a), (b), (c), the fix-3 / fix-4 readouts and the fix-5 title here.

### allied-division-stability — PARKED (2026-08-28)
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build through `cddb2f605d`, normal = historical difficulty DERIVED): (a) ENG transit share 0-31 % (median 10) vs baseline 13-45 % MET; USA 7-50 % (median 30) still inside its old band NOT MET; (b) NOT MET soft: USA 1943.6 8 of 43 divisions on 4 thin fronts while 30 sit in reserve holding areas; 1945.3 56 of 248 USA divisions at sea on reserve orders (MEASURED). (c) owner leg owed.
- PARKED 2026-08-28 only to make room for `modern-chassis-tier` under the WIP limit, by the agent,
  not by an owner decision — move it back to OPEN in one line if that is the wrong pick. Chosen
  because it is the only live subject owing the owner NOTHING right now: its Step A defines are
  shipped and its verification is a campaign probe that has not been run, so it waits either way,
  whereas the SHIPPED-UNTESTED subjects each owe a console-harness run. Step B (the hysteresis
  pass) was never started.
- Scope: owner request 2026-08-27: Allied divisions are permanently in transit between fronts
  (cross-theatre shuffling). Rails and naval corridors already cut transit COST; this subject cuts
  transit FREQUENCY. Step A (this ship) = engine theatre-distributor damping, defines only.
  Step B (hysteresis pass on the script oscillators: `home_threatened`, `total_commitment`,
  USA britain buffer, handoff ladders, AIFC dwell) is a separate owner decision, not shipped.
- Symptom (owner-reported, not yet measured in a save). Analysis 2026-08-27 (session scratchpad
  `allied-division-stability-analysis.md`; three-agent sweep): MEASURED — the engine's own comment
  on `NAITheatre.AI_THEATRE_DISTRIBUTION_MAX_PERCENT_UNMET_DEMAND_PER_FRONT` (vanilla 0.5) names
  it the unit-shuffle control ("0 means once a front gets hold of a unit it stays there forever");
  neither WA nor Expert AI 5.0 overrides it or any NAITheatre key. MEASURED — no Allied ground
  block (`front_unit_request`/`area_priority`/`put_unit_buffers`/`garrison`) has an enter/exit
  hysteresis pair; top oscillators ranked in the analysis file.
- State: shipped 2026-08-27, `05_defines.lua`: `AI_THEATRE_DISTRIBUTION_MAX_PERCENT_UNMET_DEMAND_PER_FRONT`
  0.5→0.2, `AI_THEATRE_DISTRIBUTION_SAME_THEATRE_SCORE_MODIFIER` 0.25→0.5,
  `NAI.REASSIGN_TO_ANOTHER_FRONT_FACTOR` 0.5→0.3. `FRONT_MIN_PATH_TO_REDEPLOY = 3` deliberately
  untouched (separate decision — it trades walking for rail transit, which the rail corridors
  serve). Change is global (all nations): a levelling, not an Allied buff.
- ASSUMED, stated: the SEMANTICS of all three defines rest on their engine comments alone
  (lessons ruling: author prose is not a spec) — direction plausible, magnitude unknown, neither
  save-measured; that the Allies benefit most because their fronts span theatres while Axis
  fronts are contiguous; the engine strategy re-evaluation cadence (still untimed). MEASURED:
  vanilla baselines 0.5 / 0.25 / 0.5 verified against the install's `00_defines.lua`
  (:4436/:4433/:3055, 1.19.2) this session; no prior WA or Expert AI override of any of them.
- Verification: F9 boot test owed (defines change). Campaign probes, BOTH required:
  (i) transit share = fraction of ENG+USA divisions whose theatre/state changed between
  consecutive monthly saves (order-disappearance signature per lessons; exclude divisions located
  on enemy-controlled ground; GER as contiguous-front control), compared to the PRE-fix baseline
  MEASURED 2026-08-27 on `24933fb9` (8 saves, per-save counts closed against `savegame.py army`
  exactly): in-transit snapshot (at-sea + hostile-ground / deployed) ENG 13-45%, USA 14-55%,
  GER 0-1% at every save; ENG 1944 worst case 9 divisions in transit across 4 consecutive saves.
  Trap, MEASURED: raw month-over-month state-change does NOT discriminate (GER front-combat churn
  26-67%) — score the SNAPSHOT and rear-class churn (GER buffer 2-19% vs ENG/USA areadef
  25-100%), never raw movement. Hostile-ground is an upper-bound bracket (22 ENG front divisions
  sat 4 months on ITA-held Cairo provinces — stamping vs stuck combat unresolved in a save).
  Extractor: plans.scan + savegame.py division iterators (rebuildable from this description);
  (ii) starvation probe: manning of fronts/invasion orders CREATED after the change (new
  beachheads, new war fronts) — a front born unmanned while idle divisions sit in a quiet
  theatre fails this subject even if (i) improves.
- **Campaign `1ac7e4ea` (first post-defines, 2026-08-27): probe (i) SPLIT — ENG PASS, USA FAIL.**
  MEASURED (8 war saves, closure 24/24 vs `army`): ENG in-transit 0-22 % vs baseline 13-45 %
  (ceiling 45→22, 5/8 saves below the old floor; at-sea 0-5 % — never > 1 division afloat; rear
  churn 20 %, into the GER band); USA 7-64 % with 1944.7 ABOVE the pre-fix ceiling 55 % — at-sea
  alone 21-53 % over 4 consecutive samples incl. **46 % at 1944.4 with no invasion order in the
  save**, rear churn 75 % (19/28 rear divisions at sea across the pair). GER control valid on
  at-sea only (0-3 %); the hostile-ground bracket is VOID for a contiguous power losing ground
  from 1944.10 (its front stands on flipped provinces). Trap re-confirmed: raw churn ENG 62 % /
  USA 64 % / GER 28 % — does not discriminate. **Probe (ii) FAIL, soft**: no order born at 0 div
  and the campaign's sole type-3 order (Madagascar 1942) was manned, but 4 post-1942 fronts held
  at 1-2 divisions with idle pools elsewhere — worst 1945.6: ENG Gabès/Batna front 2 div while
  USA idles 35/56, TWO of them in Batna on the starved front's own path. The defines took on ENG
  and did not take on USA; USA's at-sea shuttle is Step B's sharpest case.
- **USA-shuttle diagnosis COMPLETE 2026-08-27 (six-boxed).** MEASURED: at 1944.4 the 26
  at-sea divisions are 10 buffer + 13 front + 3 areadef, ZERO invasion class; 8/8 tracked
  division ids changed ARMY between every consecutive save-pair, routes Meknes→N.Texas,
  Constantine→Arkansas, Panama→Hawaii (westward) vs N.America→Essex (eastward) — the wrong
  ocean for Normandy, rival "D-Day staging" killed (positive control: 1944.7 buffer-at-sea
  = 1 while 29 front-class cross for the real landing). Org of shuttling ids frozen at 7-15
  for 3 months vs 153 once parked — the shuttle costs the entire recovery curve. Trigger
  inputs byte-identical across 1944.3-5 (control table unchanged): a STANDING demand the army
  cannot satisfy, not a toggling trigger. Mod decision (DERIVED trigger-walks): TWO scripted,
  simultaneously-armed, antipodal, permanently-unmet buffer pools —
  `unit_buffer_for_europe_aggressive` (`USA_THEATRE.txt:725-747`, britain ratio 0.5 = 28
  demanded, 7 delivered) vs `buffer_pacific` (`USA_THEATRE.txt:216-338`, ELEVEN entries on
  ONE order_id 9101, ratios summing **1.92** = 107 divisions demanded of a 56-division army,
  9 of them `subtract_fronts_from_need = no`) + `theatre_boost_pacific` demand raise (:396).
  Aggravators: `order_id = 1` shared by three blocks over three antipodal areas
  (britain 0.5 / usa_east 1.0 / philippines 0.25 — engine behaviour for differing ratios on
  one id UNDEFINED; `REGION_ITALY_THEATRE.txt:25` states the one-id-per-buffer rule and
  ENG_THEATRE follows it with 17 distinct ids, USA_THEATRE does not — **that asymmetry is
  why the defines took on ENG and not USA**); `unit_clumping_fix_3` (`USA_FRONT.txt:385`,
  `always = yes`, −25 on north_africa = USA's only live front, own comment asks for
  campaign-evidence revisit); the dday_prep window's four negatives exactly spans the
  at-sea climb 19→46 %. Engine boundary ASSUMED: arbitration of differing ratios on a
  shared order_id; whether an all-enemy-held states list poisons its pool; per-area
  front_unit_request aggregation. Owner imgui (USA, 1944-shape) names the armed variants.
  **Step B lever menu: (1) split the order_ids; (2) cut the Pacific pool (1.92 →
  realistic, or drop the nine subtract_fronts_from_need = no); (3) enter/exit hysteresis on
  the britain buffer; (4) one-ocean-at-a-time exclusion gate; (5) retire
  unit_clumping_fix_3. 2 and 4 are material and must not ship in the same commit as each
  other.**
- **Levers 1 + 5 SHIPPED 2026-08-27 (owner order "applique les levers 1 et 5 USA").**
  (1) `USA_THEATRE.txt`: usa_east buffer (oh_shit) order_id 1 → 9103, philippines 1 → 9104;
  the four britain variants stay on id 1 (same states/ratio, scenario-exclusive enables =
  one logical buffer). **Causal claim DOWNGRADED per lessons review**: the log MEASURED that
  a shared order_id produces SEPARATE order instances (ENG had two live id=1 orders), so
  "distinct ids cured ENG" is refuted — the split is hygiene per the REGION_ITALY rule, and
  the live unmeasured suspect for the shuttle is the ARBITRATION of summed ratios > 1.0
  (britain 0.5 + usa_east 1.0 + philippines 0.25, Pacific pool 1.92) — unchanged by this
  ship; lever 2 is the ready follow-up if the shuttle persists. (5) `unit_clumping_fix_3`
  DELETED whole (legacy-gates rule; own comment demanded campaign evidence; single
  definition, no other reader; siblings _2/_2_south_italy READ and left — _2 is also
  always-on but on region 161/23 + state 633, not the diagnosed front — noted for a later
  revisit). Honest path for north_africa now: engine default + the un-suppressed
  ALLIES_FRONT +75/+10 bids. Reviews: architecture OK (core:200 weaker-on-purpose sentence
  added; pre-existing observation: order_id 9101 already spans central_pacific AND
  central_america — same undefined pattern, candidate for this subject later) + lessons
  CONCERNS (all applied: causal downgrade above; **F9 boot test OWED before the next
  campaign — the CTD lesson treats ai_strategy BLOCK DELETIONS as launch-test-requiring**).
  Verification (fingerprint, per lessons — not "cured by split"): next campaign, USA's
  put_unit_buffers order instances are STABLE PER OCEAN across consecutive saves (plans.py
  --armies: buffer army membership not flipping between atlantic and pacific states
  month-over-month), buffer-at-sea share in non-invasion months ≤ GER's band, and probe (i)
  USA in-transit range compared save-for-save against this campaign's 7-64 %.
- Closed when: (a) ENG+USA transit share drops vs the pre-fix baseline at matched dates, (b) no
  starvation regression — no active front under-manned while idle divisions sit in a quiet
  theatre (F-items unaffected), (c) owner confirms the in-game impression improved.

### aifc-traction — PARKED (2026-08-29)
- Parked 2026-08-29 (WIP limit, `mot-field-hospital` enters on owner request). State at
  parking: Option A SHIPPED 2026-08-27, unverified — `WA_TEST_aifc.txt` carries the
  independently re-typed election and is waiting on one owner console run. Reopen by
  pasting that output; nothing in this subject is blocked on code.
- **Option A SHIPPED 2026-08-27 (owner order "partons sur A").** Main-enemy election rebuilt: §1c no
  longer elects (strict-max removed); new §1d elects the enemy whose FLOOR-ELIGIBLE candidates
  (pad > `constant:wa_ai_aifc.selection.min_pad` — the constant's documented second role) carry the
  largest SUM of pad bands (`WA_AI_AIFC_helpers.txt`, railway find-or-append idiom, temp books
  cleared head+tail). Kills the residual L3 shape: a single token pad (desert band-2 vs ITA) can no
  longer outvote a distributed real front (France/Tunisia vs GER); floor-ineligible candidates do
  not vote, so 1-division contact chains elect nobody; zero eligible candidates → main_enemy 0 →
  no sector (unchanged safe path). Section 2, §1b filters, validity mirror, FIX-65, ITA/ETH mission
  steering untouched. Headers synced (helpers SELECTION MODEL + FRONT_aifc.txt); harness
  `WA_TEST_aifc.txt` carries an independently re-typed election (per-enemy `eligible-pad-sum` lines
  + elected-enemy line). Accepted residuals: pre-D-Day single-front desert pointer persists (no
  alternative front exists); sum measures border geometry × mass (a pad state counts once per
  adjacent candidate); election flips at sum near-ties cost ~4 permanent type-83 entries per flip,
  ~48/yr worst case — full t0/t1/t2 table in session scratchpad `aifc_scorer_fix_options.md`.
  Reviews on the diff 2026-08-27: architecture OK; lessons CONCERNS (2 items, both applied:
  this WORK.md record; `_aifc_ctrl` loop-head init added). Checkers: constants 0 err/0 warn,
  worklist 0 ERROR. K=2 grace and the two-state dead-band alternative remain UNSHIPPED (designs
  ready in the scratchpad, owner decision pending).
- **Owner console run owed (moves this back to TESTED): `event wa_aifc.1 ENG` on the 1944.6.20+ fork
  (expected: `enemy :` sum lines printed, elected = GER with France/Tunisia mass vs desert ITA sum)
  and `event wa_aifc.2` (GER/SOV: elected enemy unchanged vs pre-fix, anchors still on their main
  front).** F9 boot OWED (scripted-effect edit). Campaign probe (L3 replay): no country keeps a
  byte-identical corridor > 6 months at 0 % held WHILE another enemy carries a larger eligible pad
  sum; GER/SOV anchors still stable 2 quarters (L1 regression watch); L3c retire_n watch unchanged.
- **Owner console run pasted 2026-08-27 (`wa_aifc.1 ENG`, save 1945.7.5) — the merge-bar build
  is live and correct, subject back to TESTED.** Scope header `1 1 1 1 0` (valid measurement);
  elig all green, shipped trigger 1. Key lines: native candidates Western Desert pad=1 /
  Cairo pad=1 / Libyan Desert pad=0 → all anchor-eligible=0 (floor); `exp-gate(native-maxpad
  <=2)=1` — the capability gate OPENED and the ally walk RAN; **`ally-states-with-5+div=0`**
  (new bar printed and enforced: no allied state holds 5+ ENG divisions) → zero merged
  candidates → **NO sector**. That is the shipped design working end-to-end: no decorative
  desert pointer (the old L3 pathology), Layer 4 inert, engine default targeting — AND it is
  the dead-band instance flagged at ship time, now live: ENG at 23 divisions spread 3-4/state
  gets no schwerpunkt at all. The two-state alternative (2 ally states at 3+ ROOT divisions)
  remains the ready lever if the owner wants dispersed liberators served; unshipped.
- **Lever 2 SHIPPED 2026-08-27 (owner order "lever 2 AIFC").** §1b merge admission bar
  (`WA_AI_AIFC_helpers.txt`): `divisions_in_state > 2` → `> @AIFC_PAD_T2` (5+ own divisions
  — the ally state must BY ITSELF be a band-2 launching pad). Kills the Gabès ferry-stop
  admission (4 div). Validity mirror (core:200) kept at > 2 DELIBERATELY — keep-while-valid
  hysteresis, now commented at the site ("do not raise to match"); architecture confirms
  weaker-validity is the safe direction (churn only comes from validity stricter than
  admission). Harness copy re-typed to > 4 + labels 3+→5+ (contract rule 4).
  **Dead-band population, enumerated and OWNER-FLAGGED (lessons item 3): the new bar also
  excludes every measured 3-4-division-per-state expeditionary case** — BUL-Gabès
  (intended), ENG 1944.7 France/Algeria (3-div states — no behaviour change, those
  candidates lost the scoring anyway), and **USA 1944.7 (Loire 4 / Paris 3 / Centre 3 /
  Picardy 3 — the campaign's one clean L3d success: under the new bar that corridor would
  NOT form; a dispersed liberation army spread 3-4/state now falls back to native-only →
  usually no sector → Layer 4 inert, the documented safe path). Accepted reading: the merge
  now serves only CONCENTRATED invasion armies; if the owner wants dispersed liberators
  served, the bar needs a two-state alternative (e.g. 2 ally states at 3+) instead of a
  lower single-state bar (> 3 would re-admit Gabès at 4).** Reviews: architecture OK,
  lessons CONCERNS (all applied; no flap table owed — the bar only REMOVES candidates,
  worst case = today's native-only selection). Checkers: constants 0 err, worklist 0 err.
  Owner console run owed (moves back to TESTED): `event wa_aifc.1 ENG` (fork 1944.6.20+) —
  expected `ally-states-with-5+div` printed and no merged candidate from a < 5-division
  state; F9 boot covers the effect edit.
- **Owner console run 1944.7.14 post-full-restart (`wa_aifc.1 ENG`) — gate constant loaded and
  computing, subject back to TESTED.** Pasted evidence: `native-maxpad=3
  exp-gate(native-maxpad<=2)=0` — the bar prints 2 (constant resolved; the 1944.7.7 run had
  caught it at 0 after a console `reload`, which reloads effects but NOT script_constants —
  the constants-file header's full-restart rule, now demonstrated in an instrument reading).
  The closed arm is CORRECT here, not a failure of the expectation written earlier: the fork's
  war moved — ENG now holds pad-3 native candidates in Egypt (Qattara/Beheira/Dakahlia/Suez),
  a real native front, so skipping the ally walk is the design working. Stored sector 680
  age 4wk = forced re-selection next tick, onto an Egypt pad-3 anchor vs ITA (the main-enemy
  rule picks ITA at max pad 3 with or without the merge this week). **Open-arm end-to-end proof
  still riding**: the run arm (weak native → merged candidate in a STORED sector) is proven at
  the instrument level (harness walk) but not yet in a shipped selection. `wa_aifc.1 ITA`
  1944.7.14 (owner): native-maxpad **5** (Cairo — the fork's Egyptian battle massed ITA
  divisions too) → gate closed CORRECTLY; no tag in this fork still combines a weak native
  front with real ally-soil mass (USA has neither), so the open arm's end-to-end proof rides
  on the next campaign — probe (L3d): a country whose native max pad reads <= 2 while holding
  3+ divisions on ally soil shows expeditionary states in its STORED corridor (aifc.py). Both
  stored sectors re-select next tick at age 4 onto their max-pad anchors (ENG → Egypt vs ITA,
  ITA → Cairo vs ENG) — the Egyptian front becomes schwerpunkt vs schwerpunkt, the intended
  shape of the system.
- **Expeditionary gate fix SHIPPED 2026-08-27 (owner order).** The 1b gate is now
  CAPABILITY-based: new `constant:wa_ai_aifc.selection.exp_gate_pad = 2`; a prepass computes the
  best NATIVE pad and the ally walk runs unless some native pad clears the bar (strict >, i.e.
  skips at pad >= 3). The count arm (`< 3`) deleted whole — empty native set reads best pad 0, so
  the 5709c8b9 token-island and empty cases stay covered. Pad band thresholds declared ONCE as
  file-scoped `@AIFC_PAD_T1/T2/T3` read by both the prepass and the 1c walk (must-match by
  mechanism, not comment); harness re-types them deliberately (independent instrument, contract
  rule 4) and now prints the NEW gate (`native-maxpad` vs bar). Docs synced: FRONT_aifc.txt
  system header, 1b comment rewritten (cost sentence honest: an eligible country with only weak
  native pads pays the ally walk weekly — bounded by its allies' controlled-state count, and it
  is exactly the country the merge exists for; a small-army faction minor below 12 divisions
  never reaches selection at all — the FIX-56 eligibility gate is upstream). Validity mirror
  needs no change (core:191-201 expeditionary arm ungated — FIX-65 lockstep holds).
  Reviews 2026-08-27: architecture CONCERNS (4 items: header sync, @ bands, cost sentence,
  checkers — all applied) + lessons CONCERNS (5 items: prepass init `= 0` present, minor-class
  cost stated here, @ bands, rule-10 gate header sentence in the constant + 1b comment,
  check_constants — all applied). Flap statement (structural, no timeline owed per lessons):
  the gate only ADDS candidates; worst case of a native pad wobbling across the bar is today's
  native-only selection, never worse.
- **Owner console run owed (moves this back to TESTED): re-run `event wa_aifc.1 ENG` on the
  fork.** Expected: `exp-gate(native-maxpad<=2)=1` and, after the next weekly tick, a stored
  sector anchored on Tunisia or a Normandy state vs GER — the shipped selection finally seeing
  the merged candidates. F9 boot: the game loading this build with the harness firing covers it.
- **Owner harness run 2026-08-27 (`event wa_aifc.2`, save 1944.4, all scope headers `1 1 1 1 0`)
  — L2 diagnosis COMPLETE, floor SAVE-PROVEN live, F9 boot OK (the build loaded and the new
  constant resolved in-game).** Key pasted lines:
  `USA: elig all green (shipped trigger reads 1, div=42) | cand_native=0 cand_total=0
  ally-states-with-3+div=0 max_pad=0 | NO sector` — **the six-box for L2**: eligibility passes;
  candidate collection returns ZERO because USA borders no enemy natively AND not one allied
  state on the map holds 3 US divisions (helpers:135 `divisions_in_state > 2` — working as
  designed on a real absence). The cause is UPSTREAM of AIFC: 42 divisions worldwide at 1944.4,
  none massed abroad — the allied-invasion-foothold-deadlock (six-boxed in the campaign header)
  plus the USA army-building gap own it. **Proposed ruling: no AIFC fix for L2 — lowering the
  3-division bar would aim a schwerpunkt nobody can execute. Owner acceptance closes L2.**
  Floor mechanics MEASURED live: `ENG Cairo pad=1 anchor-eligible=0`, `GER Constantine pad=1
  anchor-eligible=0` — pad-1 candidates excluded exactly as designed; FRA control case correct
  (capitulated, 7 div → shipped trigger 0, no sector). **Mass-alignment bonus reading (feeds
  L1)**: GER stored anchor 193 Chernigov = its max-pad candidate (pad 9/13 eligible), SOV anchor
  203 Cherkasy = max-pad 11 — at this date the anchor SITS on the mass; and ENG's main enemy
  now reads GER (Tunisia pad 3 > desert pad 2), so the next re-selection moves its schwerpunkt
  off the 24-month desert pointer onto the front where its divisions stand — the L3 unpinning,
  observable in-game. Full log in the session transcript; `wa_aifc.1 <TAG>` re-runs any tag.
- **Fork run 1944.4 → 1944.5.30 on the floor build (owner, `wa_aifc.2`, 2026-08-27) — the floor's
  live behaviour over ~2 re-selection cycles, MEASURED:**
  (i) **ITA UNPINNED**: anchor moved 456 Upper Egypt (pad 1, now floor-blocked) → 676 Ninawa
  (pad 2, eligible) vs ENG — the floor visibly moved an anchor off a pad-1 state.
  (ii) **ENG mid-unpin**: stored sector still 552 Western Desert vs ITA (age 2wk, a ~May-16
  decision) while TODAY's landscape reads desert pad 1 = floor-blocked, sole eligible = Tunisia
  pad 3, main enemy GER. Prediction, testable in ~2-3 game-weeks (age > 4 forces re-selection):
  the desert anchor cannot survive it — re-run `wa_aifc.1 ENG` then; if 552 persists past
  mid-June with pad 1, that is a floor bypass to diagnose. ASSUMED: whether the May-16 selection
  saw desert pad ≥ 2 (legitimate) — pads move with divisions, not decidable from this log.
  (iii) **GER/SOV/CHI stable AND on-mass**: anchors 193/203/593 unchanged across cycles, each on
  its max-pad candidate (9/9/9) — re-selection now converges instead of hopping.
  (iv) **The residual L1 churn shape, isolated**: JAP sector vs PRC while its max pad reads CHI;
  PRC hopped 936 Henan/JAP → 746/Mengjiang (age 1wk) — hopping continues exactly where several
  enemies hold NEAR-EQUAL pads (6-7). DERIVED: L1's remaining lever is not mass-awareness (done)
  but INCUMBENCY — the current anchor has no defender's bonus, so a 1-band pad wobble flips the
  main enemy. That is the "AIFC dwell" hysteresis `allied-division-stability` Step B names;
  design decision (margin size, keep-while-valid vs score bonus) is the owner's, not shipped.
  (v) USA unchanged (0 candidates, 0 ally states with 3+ of its 44 divisions) — consistent with
  the L2 no-fix ruling; FRA control still correctly gated.
- **Fork reading 1944.6.20 (owner, `wa_aifc.1 ENG`) — desert prediction VALIDATED, and the
  re-selection exposes the residual L3 defect: the expeditionary gate starves ENG of its real
  candidates.** MEASURED: stored sector re-selected ~June 13 to anchor 680 Deir-az-Zur (pad 2)
  vs ITA — the 552 desert anchor is dead as predicted (pad 1 < floor). But the harness's
  unconditional walk shows the real landscape: Tunisia pad 3 (GER) and FIVE post-D-Day French
  states with ENG divisions (Centre/Ile-de-France pad 2 eligible), ally-states-with-3+div = 5.
  **Six-box**: the shipped selection saw NONE of them — `cand_native = 5 ≥ 3` closes the
  expeditionary gate (`WA_AI_AIFC_helpers.txt:119`, `_aifc_cand^num < 3`), so the walk that
  would add Tunisia and Normandy never ran; among the 5 native Middle-East candidates the best
  floor-eligible pad is Deir-az-Zur 2 → main enemy ITA, anchor Syria — a WEEK AFTER D-Day.
  Same failure shape the gate's own comment records (token native contact suppressing the
  fallback; relaxed from "0" to "< 3" — 5 token contacts still starve it). Engine boundary:
  none — pure script gate. **Candidate lever (owner decision): make the gate capability-based,
  not count-based — run the expeditionary merge when the best NATIVE pad is weak (e.g. no
  native candidate above min_pad + 1), so ENG (best native 2) merges Tunisia/Normandy while
  GER/SOV (native pads 9) keep skipping the walk (the FIX-56 CPU concern stays covered).**
  Harness note: its `main enemy` line is computed over ALL candidates (walk unconditional)
  while the shipped selection sees native-only when the gate closes — that display divergence
  is exactly the instrument doing its job, but read it knowingly.
- Scope: owner request 2026-08-27 ("diagnostic masse qui ne suit pas + USA + ENG bloqué dans le
  désert"), from the AIFC passivity measurement (campaign `24933fb9`, quarterly sweep
  1939.9→1945.10, 3 extraction passes; full tables in the session scratchpad
  `aifc_passivity_measurement_24933fb9.md`, delivered to owner). Intended behaviour: the AIFC
  schwerpunkt has operational TRACTION — the sector points at ground the country can attack with
  mass, and the mass is there. Three legs: (L1) the mass does not follow the anchor, (L2) USA
  never gets a sector, (L3) ENG pinned 24 months on an unreachable corridor.
- Symptom (MEASURED, `24933fb9`): corridor capture at t+6mo productive in ~1/3 of 11 snapshots —
  2 objective captures of 22, 3 total stalls (SOV 1942.1 and ENG 1943.1/1944.1 byte-identical
  province split six months later), 2 net reverses (GER 1943.10, 1944.7). (L1) GER 1942.7:
  8/259 divisions (3.1 %) in the named corridor (Novgorod anchor) — the real mass (84 div, 32 %)
  sits at Bryansk/Sumy/Roslavl, the PREVIOUS anchor; GER anchor churn 87 % of quarterly
  transitions, 17 distinct anchors, vs `constant:wa_ai_aifc.sector.max_age = 4` weekly
  re-evaluation. (L2) USA: 0 sectors in 47 war months while its offensive-bonus conditions hold
  88 % of war quarters; armour book installed/retired 7× (only churning tag, r67), never caught
  live on 25 snapshots; its sole surviving `front_armor_score` signal is a stale +400 on dead FRN.
  (L3) ENG: corridor ids byte-identical 1943.7→1945.7 (552 Western Desert vs ITA), 0/71 corridor
  provinces held for 24 months, 12/61 divisions in theatre; `age` reads 1 wk — weekly re-selection
  CONVERGING on the same unreachable state (a stable pointer, not churn). Exonerated by the same
  sweep: the posture brake (`hold_the_line` on 4/132 war tag-quarters, 3 %) and sector presence
  (100 % of war quarters for GER/SOV/ITA/JAP — the machinery runs).
- Rung reached (wa-diagnosis): measurement done, NO script line named for any leg — diagnosis
  INCOMPLETE by contract. Candidate hypotheses (ASSUMED, each needs its killing measurement):
  (H1/L1) AIFC steers only the surplus left after front minimum needs (writes no
  front_control/unit_request — FIX 56, verified inert), so on long fronts the surplus is ~0 and
  Layer 4 modulates nothing; (H2/L1) `max_age = 4` re-selects faster than armies redeploy or
  battles resolve — the anchor outruns the mass; (H3/L3) sector selection scores the LAUNCHING PAD
  (`WA_AI_AIFC_helpers.txt`) but has no corridor-wide feasibility term (own mass vs corridor
  size/ratio); (H4/L2) USA fails the expeditionary pass entry (3 native enemy-adjacent states / 3
  divisions on faction ground, `[offensive-posture]`) or the land-contact-first anchor never sees
  a USA pad — the "no sector" reason is not separable in a save.
- Engine boundary, stated: Layer 4 consumption (file-defined `force_concentration_*` values) never
  serialises, and the share of surplus actually concentrated is engine-internal. Owner
  `imgui show ai-strategy` (force_concentration tree, GER + USA in a war save) is the only view of
  what is armed — needed to separate H1 from H2 and to read USA's Layer 1/2 state.
- **L3 diagnosis COMPLETE 2026-08-27 (code read, MEASURED in source): H3 CONFIRMED — the scorer
  has no feasibility term, and its defender-side terms actively prefer un-attackable ground.**
  `WA_AI_AIFC_score_state` (`WA_AI_AIFC_helpers.txt:373-425`) scores baseline 100 + terrain
  (desert +20) + thin garrison (< 3 div → **+40**, helpers:400-403) + non-core +20 — all
  DEFENDER-side; the only own-force term anywhere is the launching-pad bonus (5/band, cap 60,
  helpers:244-250), and there is **no minimum**: selection proceeds at pad 0-1
  (helpers:226-258 has no floor), and when NO candidate has any pad the fallback scores
  everything rather than selecting nothing (helpers:233-236 — also explains the ITA-vs-SOV
  Mesopotamia anomaly). Nothing compares own mass to corridor size (corridor build
  helpers:301-337 caps at max_states only). DERIVED: an empty desert held by < 3 enemy
  divisions is near the global maximum score (+20 desert +40 thin +20 non-core) precisely
  BECAUSE nobody is there — ENG's 552 Western Desert wins every weekly re-selection with a
  pad bonus of ~5-10 against ~80 of defender-side score, and the validity test
  (`WA_AI_AIFC_core.txt:152-209`) only asks "still enemy-held and still adjacent", so the
  pointer is stable forever. ASSUMED (engine): with no mass, Layer 4's weights modulate an
  engine decision that never attacks — the sector is decorative. Candidate lever (owner
  decision, not shipped): a feasibility floor in section 2 — e.g. skip candidates whose pad
  is 0 when any pad > 0 exists is already half-present via main-enemy election; the missing
  half is a corridor-wide own-mass/enemy-mass term or a minimum pad for ANCHOR eligibility.
- **L3 fix SHIPPED 2026-08-27 (owner order "corrige d'abord ça").** Anchor feasibility floor:
  new `constant:wa_ai_aifc.selection.min_pad = 1` (strict `>`, repo idiom — i.e. pad band sum >= 2:
  two occupied adjacent friendly states, or one holding 5+ ROOT divisions); selection section 2
  now requires it for anchor eligibility, and the `_aifc_main_enemy = 0` "score everything"
  fallback arm is DELETED (not left dead — legacy-gates discipline; main_enemy = 0 implies all
  pads 0, which the floor rejects). No candidate above the floor → no sector → Layer 4 inert,
  engine default targeting (documented safe path). Pad WEIGHT (5/band cap 60) deliberately
  untouched — kept for the L1 diagnosis. Docs synced: helpers SELECTION MODEL, constants header,
  wa-constants-registry SKILL.md row. Checkers: check_constants 0 err/0 warn, check_skill_refs 0.
  Reviews 2026-08-27: architecture CONCERNS (3 items — else-comment both reasons, `selection`
  group documented, combined-commit constants run: all applied) + lessons CONCERNS (3 items,
  resolved as follows). **Flap table (lessons item 1), weekly cadence, country oscillating across
  the floor:** t0 pad drops ≤1 at re-selection → clear → armour reconcile retires the book, emits
  N+1 negations, ledger +N+1 entries, NET 0 (closure save-proven: aifc.py NET OK on all 25
  snapshots of `24933fb9` — entries never leave the type-83 list, only NET closes); t1 pad back
  ≥2 → reinstall, +N+1 entries, NET restored; t2 worst case weekly flap = 2(N+1) ≈ 58
  entries/week at N=28 (~3000/year pathological, vs USA's measured 365 in 10 years) — cost is
  ledger length at armour evaluation only, mis-steering none (one unsteered week per cycle = the
  pre-fix no-sector state). Grace-window sizing data now MEASURED for the next lever: real lapse
  episodes are 1 week (GER 195→195+1 once, ITA once), so a K=2-week retirement grace absorbs
  every measured episode — ship it only if a campaign shows r67 retire_n climbing post-floor.
  **L2 harness SHIPPED 2026-08-27 (contract v1): `WA_TEST_aifc.txt` + `events/wa_test_aifc.txt`.**
  Prints every selection stage for one country — eligibility term by term, native candidates,
  the expeditionary pass run UNCONDITIONALLY with the shipped gate (native < 3) and the
  ally-states-with-3+-ROOT-divisions count reported beside it (the USA discriminator), per-candidate
  pad + anchor-eligibility vs the new floor, stored sector, main enemy. Independent walk
  (duplicates helpers 1/1b/1c/2 limits; shares only the constants, which ARE the bars). **Owner
  console run owed, and it is BOTH tests at once**: `event wa_aifc.1 USA` then `event wa_aifc.1 ENG`
  (do NOT tag into them — tag-switching makes them human; fire with the target from any tag),
  paste the `elig`/`cand`/`sum` lines here. Expected reads: USA — which stage zeroes (H4 settles);
  ENG 1944-shape — cand_total > 0 with anchor-eligible = 0 proves the floor unpins the desert.
  `event wa_aifc.2` = all AI majors at once. F9 boot covers the new event file too.
  **Mission-war walk (lessons item 2):** `WA_AI_MILITARY_ITA_ethiopia_mission_objectives_FRONT`
  (`ITA_FRONT.txt:498`) is gated on `has_war_with = ETH` + mission states only — its
  `force_concentration_target_weight` ±80/−60 literal-state pairs aim AIFC INDEPENDENTLY of the
  scripted sector arrays, so the floor cannot break mission-war steering even at pad 0; ITA's
  AOI buffer additionally stands 9+ divisions adjacent to the mission states at war start
  (pad ≥ 2). **Fallback removal (lessons item 3): removed outright with the rationale in the
  section-2 comment.** F9 boot test OWED (scripted-effect edit + new constant group).
- Coordination: `allied-division-stability` Step B already names "AIFC dwell" as a candidate
  hysteresis — L1's churn measurement is what motivates it; a dwell change ships under ONE slug.
- **Owner imgui 2026-08-27 (MEASURED, save 1944.4): the Layer 4 arming question is settled.**
  GER `force_concentration` trees: `factor` 1 entry +28 points (engine total 15+28 = 43 % of
  surplus may concentrate), `front_factor` 2 entries +50/−50, `target_weight` 2 entries +50/−99 —
  boost and suppression PAIRED exactly as the file designs them (the −99 catch-all is the
  documented value). USA: `factor` +13 (→ 28 %) and **zero `front_factor`/`target_weight` rows**.
  DERIVED: (i) the hypothesis "Layer 4 blocks fail to arm" is DEAD for GER — the values are armed
  and paired, so L1's missing traction is H1 (no surplus to modulate) and/or H2 (anchor outruns
  the mass), which imgui cannot separate (surplus share is engine-internal); (ii) L2 is localised
  to SECTOR SELECTION: USA's Layers 1–2 work (factor armed at +13), the scripted axis never
  exists, so H4 is the only live branch for USA — next discriminator is a scripted probe on the
  expeditionary-pass entry conditions, not the strategy files. ASSUMED: the Target ids 714–717 are
  imgui-internal entry ids for the trigger-keyed Layer 4 blocks, not state ids — un-decoded.
- Verification (probes runnable with this sweep's method — `aifc.py` + `control` + `plans.py
  --where`): (L1) main attacker: >= 25 % of non-garrison divisions in or adjacent to the corridor
  within 2 months of selection, and corridor province gain > 0 in a majority of 6-month windows;
  (L2) USA holds a sector >= 2 consecutive quarters once at war with land contact (1943+); (L3) no
  country keeps a byte-identical corridor > 6 months while holding 0 % of its provinces. Added
  for the L3 floor: (L3b) a country with no pad >= 2 anywhere holds NO sector (aifc.py: sector
  absent, not decorative), and (L3c) r67 `retire_n` does not climb post-floor (flap watch — the
  K=2 grace window is the ready lever if it does).
- **Campaign `1ac7e4ea` (first post-floor + post-gate, 2026-08-27): L2 PASS, L3d PASS; L1/L3/L3b
  FAIL; L3c FAIL localised. R1 weekly churn ABSENT from every live tag (age never pinned at 1;
  GER anchors held 2 quarters each).** MEASURED (aifc.py, 13 quarterly + 12 bimonthly saves):
  **L2 PASS** — USA sector 1944 Q3+Q4 (458 Tunisia / 18 Champagne) and 1945 Q3→1946 Q1; the
  quarterly grid ALIASES it (bimonthly sweep required; USA still sector-less 10/18 months incl.
  1945.1-1945.7). **L3d PASS** — USA 1944.7 corridor = 6 FRA/BEL-owned states while USA controls
  zero European states: only the §1b expeditionary walk can have produced it; junior partners
  carry the leader's corridor byte-for-byte (ROM/HUN≡GER, MAN≡JAP, AST/RAJ≡ENG). **L1 FAIL** —
  3 of 4 GER/SOV fresh selections put < 18 % of non-garrison divisions in+adjacent (generous
  name-adjacency); corridor province gain ≤ 0 in 4 of 5 six-month windows. **L3 FAIL** — ENG 32
  months byte-identical Western Desert corridor at 0/71 provinces held (the exact shape the
  floor shipped to kill; also GXC 42mo, MEN 42mo, JAP 30mo, ITA 30mo at 0 %). **L3b FAIL** —
  BUL 1945.7 holds ITA's 8-state Algerian corridor while its only NA foothold is Gabès at 4
  divisions (band 1): a live floor bypass to diagnose. **L3c FAIL (ENG/USA only)** — retire_n
  ENG 0→14, USA 5→14 monotone, type-83 ledger 10-13× distinct pairs (737/70, 799/61); GER/SOV/
  JAP/ITA flat — co-occurs with their sector on/off flicker; not weekly, but unbounded ledger
  bloat with no compaction. **Key negative on the new gate**: ENG 1944.7 native best pad = 2 =
  NOT > exp_gate_pad, so the ally walk RAN and the merged French/Algerian candidates LOST the
  score to the defender-side-weighted desert (+20 desert +40 thin +20 non-core vs pad ~5-10) —
  the residual L3 lever is the scorer's defender-side terms / an own-mass corridor term, not the
  gate. Dead-tag trap for the tooling: SHA shows age=1 in all 13 saves but is annihilated
  pre-1940 (frozen variables) — aifc.py needs a liveness annotation or its own footer misleads
  (shipped under `analysis-tooling` same day).
- **L3b diagnosis COMPLETE 2026-08-27 — NOT a bypass; the floor ran and PASSED on its
  calibration.** Six-boxed, all three hypotheses REFUTED with killing measurements: no
  copy path exists (`sector_states` written only inside `select_sector`, helpers:351/386;
  HUN anchored 224 while GER anchored 205 same save — same faction, different answers; BUL age
  2wk ≠ ITA 4wk), not stale (BUL held NO sector in the 5 surrounding monthly samples — the
  corridor lived ONE sample and the validity mirror killed it the month BUL left Gabès), pad
  counts ROOT divisions only (helpers:195/:252-260; the 2→4→0 Gabès natural experiment).
  MEASURED mechanism: Gabès (665, neighbour of 514) held 4 BUL divisions in the selection
  week = pad band 1, plus a second occupied state or a 5th division mid-ferry → band sum 2 >
  `min_pad = 1` — a ferry stop qualified as a launching pad. Byte-identical junior corridors
  are EXPECTED without copying: identical anchor ⇒ identical corridor (deterministic
  neighbour walk, helpers:370-402), and §1b derives a junior's whole candidate set from the
  leader's territory. WORK.md correction: the validity mirror is NOT only
  "enemy-held + adjacent" — core:200 carries `divisions_in_state > 2` on the expeditionary
  branch (weaker than selection: any-neighbour, not band sum — a pad-2 sector survives at
  pad 1; real asymmetry, not this cause). Candidate levers (owner decision, nothing shipped):
  (1) `min_pad` 1→2 (wide blast radius — decides whether small belligerents keep sectors),
  (2) merge admission bar helpers:195 `> 2` raised (narrower — stops transient ferries at the
  source; FIX-65 liberator reach is the trade-off), (3) re-band pads (widest, moves
  exp_gate_pad too), (4) mirror the floor into validity core:191-201 (independent, fixes the
  asymmetry), (5) K=2 retirement grace at helpers:728 for the L3c ledger growth (section 0
  :670-679 already computes the lapse state; K unsizeable from saves — needs the harness;
  no compaction is possible, entries retire only by exact negation, ENG's 737-entry ledger
  is arithmetically correct and inert, its LENGTH is the only cost). Recommended: measure
  lever 2's blast radius across the campaign's junior partners before choosing 1 vs 2.
- **Residual-L3 mechanism re-diagnosed 2026-08-27 (source read): the failure stage is the MAIN-ENEMY
  ELECTION, not the scorer.** The desert (vs ITA — MEASURED sector_enemy) and the real front
  (Tunisia/France vs GER — MEASURED fork) have different controllers, so the scorer NEVER compares
  them: election (`WA_AI_AIFC_helpers.txt:277-281`) takes the strict max pad, first-seen wins ties,
  and `_aifc_cand` enumerates native (§1) before merged (§1b) — a single token pad-2 elects the
  stale enemy against an army whose total mass faces the other one. WORK.md's earlier "lost the
  score" wording was imprecise. Remaining unknown (one): the merged candidates' exact pads in the
  1944.7 selection week (tie vs strictly lower) — `wa_aifc.1 ENG` on that save would settle it;
  both cases are covered by the proposed fix. **Options PROPOSED to owner (Option A ORDERED and
  shipped same day — see the head of this entry)** — full a-g analysis, flap table under the measured type-83 accumulation
  defect, and both ready levers (K=2 grace; two-state dead-band alternative) in the session
  scratchpad `aifc_scorer_fix_options.md`. Recommended: Option A — elect the main enemy by
  PER-ENEMY SUM of pad bands over floor-eligible candidates (pad > min_pad) only; section 2,
  §1b filters, validity mirror, ITA/ETH mission steering all untouched; no new constant.
  Design reviews run 2026-08-27: lessons CONCERNS (break var + entry-init, id-encoding header
  sentence, t0/t1/t2 flip table with accumulation — all integrated into the proposal) +
  architecture CONCERNS (helpers SELECTION-MODEL header sync, dual-behaviour election comment,
  head+tail temp clears, min_pad second-role sentence, subject → SHIPPED-UNTESTED on ship — all
  queued as ship-time items). No CONFLICT.
- Closed when: each leg carries a six-box diagnosis naming the script line or documented engine
  boundary, AND per leg either a fix ships under this slug and its verification line passes in a
  campaign, or the owner accepts a written no-fix ruling.

### levant-iraq-corridor — PARKED (2026-09-04)
- Parked 2026-09-04 by the agent, not by an owner decision, to admit the owner's two 2026-09-04
  orders (`usa-pacific-hoard`, `eng-reserve-partner`) under the WIP limit — move it back to OPEN
  in one line if that is the wrong pick. State at parking: SHIPPED-UNTESTED since 2026-09-02,
  owner console run owed; nothing else changes.

Owner order 2026-09-01: while the holder of Jordan (state 455) is at war with the Iraqi power, that
holder must use PRIORITY CONSTRUCTION to place a supply depot on province 4440 — the Jordanian
province bordering Iraq — and connect it to the rail the Levant already has; stop once the Iraqi
power capitulates.

- Origin (MEASURED, campaign `8c42d288`, 107 monthly saves 1936.2-1944.11): the owner asked whether
  this already happened for ENG once Iraq joined the Axis. It does not exist. **No WA system places
  a supply_node anywhere on a Palestine/Jordan → Iraq line**: the PC theatre-corridor family is the
  only depot builder (`corridor_hub_kind_ = 17`) and its single corridor was North Africa,
  Oran → Alexandria. The `supply_node` counts of all ten Levant/Iraq states are byte-identical at
  1936.2 and 1944.11. What DOES exist there is the separate `[rail-corridors]` free-rail cheat,
  whose corridor 6 laid level-5 track Palestine → Baghdad on **1939.10.1** — 18 months before IRQ
  joined the Axis (1941.4.24) and across neutral Saudi and Iraqi ground. That cheat's own defect is
  a different subject (see the end-of-session note in the session log, not admitted here).
- Shipped (this session, one commit): the PC theatre-corridor family generalised from ONE hard-wired
  corridor to N. `WA_AI_PC_railway_corridor_pass` is now the interval gate + civ floor + call list;
  the old body is `WA_AI_PC_railway_corridor_run_one`, called per corridor with `_corridor_id_` and
  `_corridor_type_id_`. New corridor 2 `levant_iraq` (7151 Ma'an → 4017 Amman → 4440 Ruwaished,
  depot on 4440 only, no port, no node inside Iraq). New gate
  `WA_AI_PC_corridor_theatre_live_levant_iraq` = the OWNER of state 291 is at war with ROOT and has
  not capitulated — tag-free, closes on capitulation / annexation / white peace. New band term
  `_corridor_war_band_` (NA declares 0 = unchanged; Levant declares 1, because its node list is
  entirely behind our own lines and the enemy-held-node rule would price a wartime measure as
  preparation). New `constant:wa_ai_pc.type_id.corridor_levant = 28` + registry group + `savegame.py`
  `_PC_TYPE_ID` row.
- **Why one type_id PER CORRIDOR, not one per family.** `run_one` ends with a stale-path validation
  that cancels every queued project carrying its `_strategy_id` whose target province is not on the
  routes it just pathfound. Two corridors under one tag would cancel each other's in-flight segments
  every pass — the regression the first draft of this change would have shipped. The per-tag
  `queue_max` follows, so the corridors do not compete for one budget either.
- Map facts the design rests on (MEASURED 2026-09-01, `map/railways.txt`, `map/supply_nodes.txt`,
  `map/definition.csv`, generated province graph): 4440 is land/arid, has no supply node and no rail,
  its only Jordanian neighbour is 1544, and its neighbours 13831/13832 are state 675 (Iraq). 7151 and
  4017 both carry a supply node and are railed to each other at L1 via 10089. **Every node and every
  intermediate province the pathfinder can pick is inside state 455**, so all segments are
  admission-scoped to one state and the pathfinder/admission mismatch that forced junction 13481 into
  the North African list cannot arise. The gap the corridor closes is the four edges
  4017-4591-4574-1544-4440, all at level 0.
- **Residual 1 — the corridor is chartered by a WAR and can be cut off mid-build.** t0 the Iraqi
  power capitulates or is annexed → the gate reads false. t1 at most `corridor.interval_weeks` = 4
  weeks later, on the next corridor pass, `corridor_ran_` is 0 and nothing new is queued. t2 in-flight
  type-28 projects are NOT cancelled by that pass — the validator lives inside `run_one`, which the
  closed gate skips — so they drain through the normal PC allocator or are swept by the 30-week stall
  sweep. Worst case: a half-paid depot finishes after the war it was for. ACCEPTED — a depot on the
  Iraqi border is not waste, and cancelling it would need the validator to run on a corridor the gate
  just switched off, which is the "an empty valid set cancels 100 % of the queue" hazard the pass is
  explicitly built to avoid.
- **Residual 2 — two war-band corridors on one builder. NOT bounded by the type_id split, and the
  word is not used.** Separate tags separate the ADMISSION budget, not the factories: both corridors
  emit at `prio.rail_war` (1000) into one priority-sorted queue, and `WA_AI_PC_assign_factories` sorts
  by priority alone, so at a tie insertion order decides. The case that exists is ENG holding Egypt
  and Jordan while at war with the Iraqi power. t0 the Iraq war opens → corridor 2 arms at band 1000
  with **zero** contested nodes (`_corridor_war_band_ = 1`), alongside corridor 1 already at 1000
  because North Africa has enemy-held nodes; ceiling in flight doubles from 8 rails + 8 depots + 8
  ports to 16 + 16 + 16. t1 +4 weeks (one corridor interval): corridor 2 offers at most 4 rail
  segments (4017-4591-4574-1544-4440) plus one 10 000-IC `supply_node` at 4440, against corridor 1's
  ~20-pair list — so the *added* head-of-queue load is small in count but the depot alone is 12.5× a
  rail segment (800). t2 +12 weeks: with ~1 project admitted per province per pass, the four rail
  links need ≥ 4 passes ≈ 16 weeks to all be queued, and the depot competes with them the whole time.
  Consequence, stated plainly rather than called bounded: **for the duration of the Iraq war the
  lower bands — theatre air 350, air front 300, strategic 250 — get less of that builder's civilian
  allocation than they did.** Owner-ordered. The campaign probe below reads it (leg (c)).
- **Two states this subject must never conflate:** *queued* ≠ *built* ≠ *connected*. A `supply_node`
  admitted at 4440 is not a hub delivering supply — a hub has no level and carries whatever the
  railway feeding it delivers (LOGISTICS_MODEL §3), and an unconnected forward depot was the visible
  symptom of Fix 120. The closing criterion therefore asks for the depot AND the four edges.
- Reviews 2026-09-01, both run on the full diff, both **CONCERNS**, all repairs applied:
  **lessons** — (1) the `_project_type_id > 0` fallback was written against 0 while an unset temp
  reads as a scope token; removed, and the tag is now derived ONCE at the entry of `run_one` by
  equality on `_corridor_id_`, so no site tests an unset temp; (2) `_corridor_id_` / `_corridor_type_id_`
  zeroing moved OUTSIDE the civ-floor branch; (3) the "bounded budget" claim replaced by Residual 2
  above; (4) stale cap headers refreshed. **architecture** — (5) all WA_TLM writes of the pass (r95
  and r103 counters included, not only the gauges) now sit behind `_corridor_id_ = north_africa`, and
  `r103_corridor_blocked_n` in `railway_helpers` with them, so no existing metric is retargeted;
  corridor 2 emits none by design, its outcome being directly save-readable. No `wa_tlm_version` bump
  — no name, unit or semantic changed. (6) `WA_TLM_TELEMETRY_SYSTEM.md` write-site names and scoping
  updated; (7) the corridor-id enum promoted to `constant:wa_ai_pc.corridor_id.north_africa/levant_iraq`
  (read in three files); (8) the allocation consequence written into the pass header.
- Harness: `WA_TEST_levant_corridor.txt` + `events/wa_test_levant_corridor.txt` (contract v1).
  `tag ENG` then `event wa_lcor.1` = passive report (gate terms, per-node ours/charge/enemy, depot
  presence with 7151/4017 as the known-true control, per-EDGE rail levels, type-28 queue rows);
  `wa_lcor.2` forces one corridor-2 pass; `wa_lcor.3` is the known-false control — the same forced
  pass with an unknown corridor id must queue nothing. **OWNER RUN OWED** — output pasted here moves
  this to TESTED.
- **WIP collision, owner arbitration owed**: this makes 5 non-parked subjects against the limit of 4.
- Closed when: (a) the console harness run shows LIVE=1 for the holder of Jordan while at war with
  the Iraqi power, type-28 queue rows at the war band, and `wa_lcor.3` queueing nothing; AND (b) a
  campaign in which the holder of Jordan fights the Iraqi power shows a `supply_node` at province
  4440 that was absent at 1936.2, with the four edges 4017→4440 rail-continuous
  (`control 455 --buildings` + `rail.py 4017 4440`); AND (c) the control: North Africa's corridor
  projects and its `wa_tlm_r107_sizing_*` gauges are unchanged in the same campaign.


## PARKED

### fin-mobilisation — PARKED (2026-12-19)
- Owner request. Match the Finnish player focus requirements in the AI economy law checks.
- Verification: In a fresh campaign, observe AI Finland before and after hiring Hackzell and
  after each focus. Compare the economy law and completed focuses in monthly saves.
- Closed when the AI law event cannot select Early before Increase the Military Budget or
  democratic Partial before Mobilize the Economy, and non-democratic Partial remains exempt.

### fin-infantry-20w — PARKED (2026-12-19)
- Owner request. Finland prefers 20-width line infantry through 1940. Awaiting console verification.
- Verification: Run `event wa_test_tmpl.1 FIN` as observer with infantry design open after monthly
  calculations before and after both snow companies unlock, then in December 1940 and January 1941.
- Closed when game.log shows Finland above five military factories with pre_assault_bombardment
  using 1008 through 1940 even with both companies unlocked. From 1941 expect 1107 with winter
  logistics and long-range patrols, otherwise 1003-1006 or 1103/1104. Without the doctrine expect
  1001/1002 through 1940 and standard 30-width choices thereafter. At five or fewer factories
  expect 1000. Norway keeps its existing 20-width preference.

### sov-preparation-1941 — PARKED (2026-12-17)
- Owner request, local work pending game checks. Use one CONFIG profile for the AI's research,
  army expansion, armour share, existing Soviet hub coverage and the Soviet construction exception.
  Keep the behaviour names generic and leave the other countries' baseline choices intact.
- **MEASURED** Owner's June 1941 division-production panel shows infantry current 183, wanted 183,
  building 0. Heavy/light/medium wanted 10/21/21. **DERIVED** Transferring all 52 to infantry at
  fixed role total would still leave 15 short. **ASSUMED** The size adjustment and the temporary
  armour share together can close the gap. Check the panel independently of the monthly role book.
- Verification after a cold start in observe mode, July and October 1940, January and June 1941
  and immediately before the attack. Compare `event wa_landprep.1 SOV`, `event wa_abg.1 SOV`,
  `imgui show ai-strategy` and `imgui show ai_division_production`. Record the nine completed
  technologies, active size strategy, light floor, infantry wanted/deployed/queued, equipment
  deficits and actual naval research. Repeat on GER and on a country with an adopted Soviet tree.
  At peace with an allied Germany and no other major land threat, check that the preparation
  decisions are off. The hub and construction conditions are independent.
- Closed when: all nine support technologies are held and infantry wanted reaches at least 250
  by June 1 and before Barbarossa in a historical run, the size adjustments do not stack, and
  controls show no research or army boost outside the profile. Record owner console output first.
- Campaign `44bfcf29` (`07621f079e`, 2026-12-17, Barbarossa `1941.6.22.14`): **PARTIAL**.
  - **Infantry & armor budget — CAMPAIGN-OK**: **MEASURED** armor budget cap=10 engaged `1940.10–1941.12` (`4/4/2/0`, `inf=10`), released `1942.1` (`0/17/8/0`, `inf=25`); GER control untouched (`15→20`). SOV deployed **308** divs at `1941.6` (+41 vs `e5274e03`'s 267): **228** line inf (`205 Inf H` + `23 NKVD`) + **37 `Inf H` in training = 265** (259 deployed / 299 total `foot`), 37 armor (-4 vs `e5274e03`). **DERIVED**: deployed line inf sat at 228 (not 250) due to equipment throughput in training (`support_equipment_1` 32.7%, heavy art 40.1%, AA 56.8%, light rifles 68.1%), not wanted target or manpower (1.95M free).
  - **1941 support research — 7/9 DONE by Barbarossa (2 short)**: **MEASURED** `6/9 DONE, 2/9 RES, 1/9 unstarted` at `1941.6.1`; `7/9 DONE` by `1941.6.22` (`tech_recon3` finished `6.19`), `tech_maintenance_company3` finished `1941.7.8` (+16d), `camo1` started only ~`1941.6.5` (still `RES` at `1941.9.1`). Controls `GER`/`ENG`: `0/9` early at `1940.10`/`1941.1` (`4/9` at `1941.6`, zero spill). No armor/fighter/industry line starved. **Cause of 2 misses**: `sov_battleship_2` (`39.1.8`) and `sov_battle_cruiser_1` (`40.1.25`) were already finished before the window, while 4 un-deferred naval-module/air techs (`improved_submarine_mine_laying`, `sov_cv_naval_bomber_ad_tech_2`, `damage_control_3`, `fire_control_methods_3`) took slots in `1940.10–1941.6` ahead of `camo1`.

### mountaineer-line-support — PARKED (2026-12-17)
- Owner request, local work pending game checks. All AI mountain targets should include pack
  artillery and anti-tank line battalions while retaining their regimental companies.
- Verification: run `event wa_test_tmpl.1 FIN` and `event wa_test_tmpl.1 SOV` from observe mode
  on countries using the role. Compare enabled targets with adopted divisions (`x/y` grid layouts
  for RS column convergence and any national-template decommission pass when `pre_assault_bombardment`
  unlocks) before and after the artillery width reduction. Check regimental columns, hospital and
  motorized variants, special forces classification, equipment and possible losses to infantry training.
- Closed when: both widths show both weapons in the field with their support companies intact
  outside and inside the Soviet profile, and a country without the role still has no demand for it.
- Campaign `44bfcf29` (`07621f079e`, 2026-12-17): **FAILED — RSUP COLUMN DEADLOCK outside SOV**.
  **MEASURED**: SOV hit the exact `10/3/2` + `3/3` RSUP target (`Mountaineers template F`, 29 divs) because it upgraded its 12-bn `Gornostrelkovaya Diviziya` (`c0..c2` MNT, `c3` ART, `c4` empty). **GER, ITA, FRA** cloned a 15-bn infantry template keeping a stray `c4:[INF_HV]`, filling all 5 columns and deadlocking/oscillating between `11 MNT/3 PACK_L/0 AT_L/1 INF_HV` (`RSUP 5`) and `8/3/3/1` (`RSUP 4`) (ITA burned 7 templates in 6 months). **FIN** (20w `2000`) cloned a 10-bn infantry template and deadlocked at `7 MNT/2 INF_HV/1 AT_L/0 PACK_L` (`RSUP 4`, zero line pack artillery despite holding the tech). All 7 sampled nations already held `pre_assault_bombardment` from `1936.2` (zero mid-campaign PAB flips); minor `BEL` hit the exact `_NOPAB` `11/2/1 + 3/3` target.
- Engine confirmation (`hoi4.exe 1.20.2.0`, `DIVISION_TEMPLATE_DIRECT_MATCH = false`): **MEASURED** in `FUN_141159530` (`141159530.c:80-81`) → `FUN_141156400` (`141156400.c:190-199,256-276,311`) → `FUN_141144f10` (`141144f10.c:72-121,163-176`). `FUN_141144f10` scores every single-slot edit by changing only ±1 flat battalion and keeping RSUP unchanged, never simulating that replacing `row == 0` across groups (`infantry` ↔ `combat_support`, allowed at `141156400.c:190`) converts the entire column and strips its RSUP, nor that removing a 3rd battalion strips its column's RSUP (`140bf90e0.c:97-101`). On GER/ITA/FRA, replacing `(c0, row=0) MNT -> AT_L` ties `(c4, row=0) INF_HV -> AT_L` at `+2` flat matches and strictly beats it on `AI_BATTALION_BUILD_ORDER` (`1` vs `13`, `99900` vs `98700`), causing the endless `11/3/0/1` ↔ `8/3/3/1` flip — **so reducing RSUP alone does NOT fix GER/ITA/FRA**. On FIN, `REMOVE (c2, row=2) INF_HV` (`200000 - lVar11 = 100900`) strictly beats `ADD (c3, row=1) PACK_L` (`98900`), repeatedly dropping `c2` from 3→2 and stripping RSUP.
- Follow-up fix — Piste A1 (2026-12-17, pending next **fresh** campaign — non-retroactive on already-deadlocked saves): added `special_forces` capability to `tools/techtree_registry.json` (`WA_AI_TECHTREE_has_special_forces` generated in `WA_AI_TECHTREE_gates.txt`), Layer-3/2 gates in `WA_AI_TEMPLATES_triggers.txt`, and one-shot AI-only `WA_AI_TEMPLATES_seed_mountaineer_template` in `WA_AI_TEMPLATES_effects.txt` (`"Mountaineer Cadre"`, 0 deployed divisions). Campaign `753b1a53` (`c91ee5290a`) confirmed 20w (`FIN` converged cleanly `6/0/0→7/2/1 + 4 RSUP`) and `SOV` (`36` divs clean on `10/3/2 + 6 RSUP`), while 30w `9 MNT + 6 RSUP` (`15` matches) lost to completed 9-support infantry (`17` matches) on `GER`/`ITA`/`FRA`/`ROM`. Adjusted 30w cadre to `10 MNT + 2 PACK + 1 AT + 6 RSUP` (`19 > 17` matches, 0 excess on both PAB and `_NOPAB`, equipment-gated).

### ita-aoi-front — PARKED (2026-12-13)
- Owner request, local implementation pending console and campaign verification. PARKED for
  capacity only. See `documentation/WA_AI_MILITARY_SYSTEM.md` §12.
- **MEASURED** BHU `6a16d58d`, 1940.6.1, Army 9 had 10 Italian divisions on area defence.
  **DERIVED** No local Italian front order on 1940.7.1 or 1940.11.1.
- **MEASURED** Before the change, `test_ita_eth` (1940.4.4) had 12 Italian divisions on
  area defence order 165 and no Italian front in the colony. ITS had two front orders.
- **MEASURED** Owner-confirmed `autosave.hoi4`, 6a16d58d session 2372, 1940.6.1.2 after
  pre-war defence opened. ITA had 9+2+9 front divisions and 9 in reserve, ITS had 10 of its own.
  **DERIVED** 29/68 Italian divisions in the five states, 12 above the owner's limit of 17.
- 2026-12-16 owner request. Calibrate fixed values together using owner-run tests and saves.
- **MEASURED** Trial 1, `autosave.hoi4` session 2275, 1940.6.1.2 (0.20 reserve shared with the
  fronts, region 17 at −35). ITA had 18 front divisions, 1 without order and no reserve in the
  five states, 1 more inbound. **DERIVED** 19/69 = 28%, limit 17. ITS kept 3 of its 10 divisions on its own
  engine-generated area defence. Scripts were hot-reloaded that session, confirm after a restart.
- **MEASURED** Trial 2, `test_ita_eth_2.hoi4` session 1762, 1940.6.8.11, started from `1940.2_Feb`, still
  at peace. No Italian reserve on ITS soil, `garrison` -5000 for ITS, region 17 at -35. ITS went from 5/10
  divisions on area defence to 0/10. ITA had 18 front divisions and no reserve in the five states, 1 without order,
  and 1 more with no state, assigned to the British Somaliland front. **DERIVED** 19/69 = 28%, 20 with that one, limit 17.
- **MEASURED** Trial 2 split of the Italian front divisions: 8 facing French Somaliland (268, FRP has no army),
  8 British Somaliland (3 enemy divisions), 3 Sudan and Kenya (3 enemy divisions). Process not restarted since 11:44.
- 2026-12-16 owner ruling: about 19 Italian divisions in total in the colony is right. It replaces the 25% cap (17 of 69).
- Trial 3 pending: extra `front_unit_request` `state = 268` value -65 for ITA while ITS holds the colony
  and 268 stays foreign with no massed army.
  If the total falls well below 19, raise the British fronts next.
  Compare the same start and June checkpoint. Record fronts, reserves, other orders,
  total present, deployed army and Libya separately. Change one value per subsequent trial.
- Verification: from another country with AI Italy run `event wa_ita_africa.1 ITA` during
  staging and again in a common war. Expect scope 1 1 1 1 0, ITS-subject-holds-colony=1,
  reserve-percent=0, defend-ITS=1 ignore-ITS=0 colony-trim=1 ITS-no-garrison=1 leave-268=1 in both. Check reserve-percent=0 if Italy enters first and
  reserve-percent=20 under eligible direct administration. Check non-overlords separately.
  Run `plans.py ITA,ITS <save> --where --limit 0`, `--oob` and `--fronts` separately just before
  entry, at entry and the next month. Watch for cross-Suez transfers and depletion of Libya.
- Closed when: no Italian or ITS area defence order holds divisions in ITS during preparation or war,
  and Italian divisions in 550/559/271/909/910 across all orders stay
  around 19 (owner ruling, for an army of 69), with occupied Italian fronts facing Sudan,
  Kenya and British Somaliland before war and at entry. Recheck at the first monthly save
  while contested. Exclude ITS divisions. Report inbound divisions at sea separately.

### ita-greece-africa — PARKED (2026-12-13)
- Owner request, local implementation pending console and campaign verification. PARKED for
  capacity only. See `documentation/WA_AI_MILITARY_SYSTEM.md` §11.
- **DERIVED** BHU `6a16d58d`, 4/33 Italian divisions in Libya/Egypt on 1940.10.1
  appeared on Greek orders in November through January. Three were observed in Albania.
- Verification: `event wa_ita_africa.1 ITA` from another country after the Greek focus.
  Expect scope 1 1 1 1 0, request-NA=1, execute-GRE=1, extra-GRE=0 on concurrent fronts.
  Expect extra-GRE=1 when request-NA ends and Greece still exists. Check the German exception.
  With `plans.py` match pre-war ITA division IDs in 448/449/450/451/452/663/960 against
  the union of Greek army and army-group front orders over the next three monthly saves.
- Closed when: a comparable campaign keeps both fronts manned and the share of the initial
  North African divisions assigned to Greek orders falls below 4/33. An absent Greek war
  or a lost Libyan foothold before the comparison ends is inconclusive.

### sov-hub-defense — SHIPPED-UNTESTED (2026-12-18)
- Owner request following tester reports. Extend Soviet coverage through the Urals and keep
  it after 1941 while on the defensive. Add separate French and Chinese home plans.
  Current specification and test settings in `documentation/WA_AI_MILITARY_SYSTEM.md` §29.
- **MEASURED** The weekly walk follows the posture publication. After 1941 Soviet contact
  requires a published hold against the bordering enemy, with overall posture for small
  unrated minors. Release the national suspension if no hubs are funded. Pre-1942 keeps
  the original national window. All three profiles exclude players and capitulated countries.
- **ASSUMED** SOV keeps 3% × 50, depth 2.
  FRA tuned 2026-12-19: 4.5% (`45/1000`) per hub, `budget_permille = 1500` (all 24 mainland
  states / 32 hubs eligible without budget cap; state 28 transit-only), `rear_depth = 1`,
  calibrated on May 1940 BHU saves (102–105 divs; June 98–101) so engine initial minimum
  `int(N * 0.045 * 0.5) >= 2` divs/hub down to N=89.
  CHI tuned 2026-12-19: 5.5% (`55/1000`) per hub, `budget_permille = 1500` (all 74 states /
  23 starting hubs without budget cap), `rear_depth = 2`, calibrated on BHU `753b1a53`
  (125–164 divs in 1937–1938; 73–79 divs in 1939–1944) so engine initial minimum
  `int(N * 0.055 * 0.5) >= 2` divs/hub down to N=73. While CHI hub defense is armed, all 7
  inland city reserves (`kunming`, `nanning`, `wuhan`, `changde_changsha`, `chonqing`,
  `chengdu`, `sichuan`) cancel; coastal `guard_ports` (3% on 596/613/595/593/592) stays on
  (trade-off: coastal hubs 596/613/592 stay yielded to `guard_ports`). Actual assigned
  placement and front drain remain **ASSUMED** until measured in `plans.py`.
- Owner follow-up 2026-12-18/19: FRA arms on OR of (1) own `surrender_progress > 0.02`,
  (2) `BEL` (`WA_AI_CONFIG_is_fra_hub_glacis`) fighting a common enemy with
  `surrender_progress > 0.20` (`bel_surrender`) and enemy-controlled Belgian core soil (live
  ground check, no `has_capitulated` latch), or (3) historical 1940
  (`WA_AI_CONFIG_is_fra_hub_historical_1940`: `is_historical_focus_on = yes`, year 1940).
  While FRA hub defense is armed, Maginot (`17`/`18`/`28`) and Picardy (`785`,
  `should_fra_pre_fall_rot_reserve`) buffers cancel, and
  `WA_AI_MILITARY_COUNTRY_FRA_FRONT_hub_defense_release_garrison` writes `garrison = -5000`
  (bare + `id = "FRA"`) to free metropolitan area-defence divisions. State `28`
  (Alsace-Lorraine / Maginot) is excluded unconditionally from hub funding in
  `WA_AI_MILITARY_should_keep_fra_reserve` (kept in `is_fra_hub_state` as a Ring-0 transit
  state into `17`/`18`), aborting order `10028` immediately on resumed saves while stale
  `WA_AI_fra_hub_count` clears on the next `on_weekly` (`event wa_sov_hubs.2 FRA`).
  Where the 6 freed buffer divisions reallocate remains **ASSUMED** until measured in a
  post-change save.
- Console verification on a fresh cold boot (required for the new/updated `fra_hubs` and
  `chi_hubs` script constants — never `reload`) from a non-observer country after a weekly
  tick. Run `event wa_sov_hubs.1 SOV`, `event wa_sov_hubs.1 FRA`, `event wa_sov_hubs.1 CHI`.
  Paste HOME HUBS logs here. Require scope 1 1 1 1 0, AI=1 and matching counts after a
  fresh pass. Repeat with .2 to rebuild from the last published posture if the front moved.
  Require no CHECK after .2. Verify requested_per_1000 = 30 / 45 / 55 times funded hubs
  respectively. Check the last funded ring when the ceiling binds. Check a multi-node state.
- At the first weekly tick of 1942 and later, test SOV hold → execute → hold, mixed fronts,
  a minor shrinking to four states, and a return from zero orders. Compare the enemy logs
  with the posture report. Require Ural states 398/653/572/876 eligible when in range,
  zero in Tyumen and the Far East. Verify Leningrad precedence and Stalingrad suspension.
  For FRA verify `hist_1940=1` (historical 1940) and `bel_glacis=1` arm the gate
  (`maginot_reserve=0`, `picardy_reserve=0`, `28` funded=0, no CHECK, `requested_per_1000 = 45 * funded_hubs`,
  metropolitan `areadef` drops and >= 2 divs/hub in `plans.py`), verify `surrender > 2%` in
  non-historical mode, and verify `bel_glacis=0` after Belgian liberation even if `BEL` keeps
  `has_capitulated=yes`. For CHI verify `city_reserves=0`, `ports_reserve=1`,
  `requested_per_1000 = 55 * funded_hubs`, no CHECK, inland traversal, >= 2 divs/hub in
  `plans.py`, no spending on warlord/allied states and no cross-country markers. Check strict
  >1% (SOV/CHI) / >2% (FRA), loss, recapture, switch off, peace, player takeover and
  capitulation. Compare front strength, ports and speed with a control two weekly ticks later.
  A switch must leave other profiles intact.
- Closed when owner confirms the above switches, coverage and cleanup, no duplicate
  orders and acceptable front strength and placement in campaign.
- Related tank breakthrough investigation in `documentation/WA_AI_FRONT_BREAKTHROUGHS.md`.
  No change to attack orders, global defines or the posture writer.
- Earlier evidence below applies to the Soviet-only builds. The 1942 cutoff is superseded.
- Owner follow-up 2026-12-17, pending game checks. Leningrad's city order 6 takes precedence
  at 5% (`subtract_fronts_from_need = no`) independently of the Soviet build. Check
  `event wa_sov_hubs.1 SOV` after a weekly tick
  and `imgui show ai-strategy` at takeover, loss and recapture. Require no simultaneous order
  10195, no spending on the city while reserved, continued traversal to rear states and a return
  to normal hub eligibility when the city order ends. Check units at 3151 separately from the order.
- Campaign `44bfcf29` (`07621f079e`, 2026-12-17): **CAMPAIGN-OK with one pre-hubs caveat**.
  **MEASURED**: Leningrad (`195`, prov `3151`) held 100% SOV (`7/7`) all campaign. State `195` was excluded from `wa_ai_sov_hub_states` / `wa_ai_sov_hub_count` in all saves including `1941.8` when BFS reached `195` at depth 2 (`146→1045→195`); other hubs funded normally (`22–26` states / `28–32` nodes, `161–211` buffer divs). Order 6 held `9–11` buffer divs (`Army 12` + `Army 29`, `ads=230`, 2 permanently on prov `3151`) continuously from `1941.8` through `1943.6`, surviving `sov_hubs` disarmament on `1942.1.1`. **Caveat**: in `1941.5–1941.7` (before `sov_hubs` disarmed the ~300% Stalin-Line buffer stack), no type-5 order targeted `195` (0–1 front div) despite all gate clauses being true; pass-through BFS beyond `195` was not exercised because `195` never sat at depth 0/1.
- Owner run 1 (1941.07.23, save loaded 07.21): scope 1 1 1 1 0, gate=1, surrender
  0.022, army 364. 10 hubs funded = 200/1000: eight depth-0 states, Vitebsk 1 of 2
  nodes (budget ran out), Zhytomyr (depth 1 now). Polesie marked but no longer held,
  so its order is off by the live gate (harness flagged it as CHECK; now logged as a
  stale marker). Not conclusive: no weekly tick is proven since the load, so the
  markers may come from an older build. Run 2 owed after 7+ days.
- Owner run 2 (1941.08.01): scope 1 1 1 1 0, gate=1, surrender 0.059, army 368.
  Markers changed since run 1, so the weekly refresh ran on this build. Funded:
  Nikolaev, Vinnytsia, Cherkasy 2/2, Bobruysk, Vitebsk 2/2, Latgale (all depth 0)
  plus Minsk and Riga, lost since the tick (stale, order off). 10 hubs = 200/1000,
  no CHECK, nothing past depth 0. Front holds 12 live nodes, so Vidzeme, Zhytomyr
  and Gomel stay unfunded (budget). Live orders cover 8 hubs = 16% until the next
  tick. Still owed: Far East, 1% boundary, war end / 1942 cleanup, placement.
- Owner ruling 2026-12-12 after run 2: every eligible hub must be garrisoned. Retuned
  to 1% per hub, front + 2 rear states, no binding cap, max 4 nodes counted per state
  (323 generated orders). Replay on the 1941.8.1 autosave: 32 hubs = 32% of the army.
  Excluding the Finnish front was measured and rejected (1 hub, Leningrad).
- Owner run 3 (cold boot, 1941.07.08, retuned build): scope 1 1 1 1 0, surrender
  0.00127 < 0.01, gate=0, 0 markers, 0 orders, 28 hub states walked to depth 2.
  Below-threshold side of the 1% boundary PASSES. The unfunded-hub CHECK sat inside
  the marker branch and could not fire; moved out and gated on gate=1.
- Owner run 4 (same boot, 1941.07.25): gate=1, surrender 0.032, army 372. 31 hubs
  funded = 310/1000, 26 live states + Odessa stale. CHECKs: Wolyn funded 1 / held 0,
  Viipuri 1/2, Crimea, Kharkov, Bryansk, South Donetsk unfunded at depth 2. All fit
  the front moving since the weekly tick (Odessa lost); not proven. Funded rear
  states Rzhev, Novgorod, Virumaa hold 0 divisions. New `event wa_sov_hubs.2 SOV`
  refreshes then reports, so a CHECK there is a real bug.
- Owner run 5 (same boot, 1941.07.25, `wa_sov_hubs.2`; the game auto-reloaded only the
  test event and test effect files, the AI files were loaded at boot): scope 1 1 1 1 0.
  After the forced refresh: 29 states, 36 hubs = 360/1000, funded = held everywhere,
  Wolyn (node lost) dropped, no CHECK, no stale marker. Run 4's CHECKs were tick lag.
  PASS: walk, depth 2, per-hub share, per-state count, cleanup. Still owed: Far East
  zero orders, war end / 1942 cleanup, placement (Crimea, Bryansk, Rzhev, Novgorod,
  Virumaa at 0 divisions on 07.25; recheck mid-August).
- Owner ruling 2026-12-12 after run 5: hub orders use `subtract_fronts_from_need = no`
  to request cover independently of front demand. 323 orders regenerated; the 4 Stalin-line
  remainders keep `yes`. Needs a cold boot before the next run.
- **MEASURED** `test_hub.hoi4` (1941.8.24 03h, campaign 6a16d58d, saved as SOV)
  has 377 divisions, 301 on fronts, 73 in buffers and 3 unassigned. Autosave
  1941.8.1 had 221 on fronts and 146 in buffers out of 371. The buffer orders in
  each snapshot share a creation date (7.31.10, then 8.20.5).
- **DERIVED** Joining army members to state markers and division locations corrects
  the earlier count of 46. The 24 marked states have 47 assigned, 44 inside their
  target state, 27 on its held hubs. The other 26 reserves belong to three armies
  targeting Stalingrad. SOV units of any kind occupy 21 of 31 held hubs. Only Kiev
  among the ten empty hubs has a recorded SOV route ending there. In seven states
  with two held hubs, assigned reserves occupy the higher-VP hub in seven cases
  and the other hub in one. This association does not establish a scoring rule.
- **ASSUMED** Front-first arbitration and proportional redistribution are unverified.
  At a fixed reserve total, even moving all 26 to the hubs gives 73/31 = 2.35
  assigned per hub. The save predates validation of the new subtraction setting.
- Owner ruling 2026-12-12: suspend only the legacy Stalingrad order (2, 14%) for the
  full national hub window, even outside the western rings. Keep hub 10217 eligible.
  Verify `city_gate=0` with `gate=1`, then check the original Leningrad and date
  requirements on exit. Compare occupied held provinces and front strength after
  two weekly ticks, including both hubs in Moscow and Kursk. No front weights changed.
- **MEASURED** Ghidra 1.20.2.0, see `wa-engine-decompile/references/known-entry-points.md`
  under "Area defence and hub placement" and "Buffer requests and distribution".
  In `test_hub` all 27 SOV area orders have settings 102. The other 64 countries
  with area orders account for 57 at 102 and 76 at 100. That build disabled railway defence
  in `05_defines.lua`. The hub and junction bonuses both require its flag (128).
- **DERIVED** Eight held inland hubs had no port or fort and at most one recorded
  VP. None hosted an assigned reserve. Six were empty (6724, 11489, 6373, 11330,
  9542, 11230) and two had front units only (434, 11234). The four other empty
  hubs (13243, 525, 11241, 11504) had a fort or more VP. Check actual deployment
  separately from initial demand. With a 377-unit base, 17 one-node orders and
  7 two-node orders request 38 minimum, 100 desired and 131 maximum in aggregate.
  Stalingrad's former 14% request adds 26, 52 and 63 respectively. These are
  integer requests, not guaranteed assignments. No generated hub order declares
  an AI area, so changing only the front subtraction flag skips the same loop.
- Owner ruling 2026-12-12. Enabled `AREA_DEFENSE_SETTING_RAILWAYS` globally
  with the original supply hub and junction weights. **DERIVED** With other
  flags unchanged, expect 102 to become 230 and 100 to become 228. Compare
  assigned reserves on the eight hubs, total SOV hub coverage and non-SOV
  port coverage with Stalingrad suspended in both builds.
- **MEASURED** Railway trial, autosave.hoi4 written 2026-12-12 05:45:08,
  1941.08.01 01h (campaign 6a16d58d, saved as SOV). `plans.py SOV` counts
  319 front, 58 area defence, 3 without orders. All 23 area orders were created
  15 hours earlier with settings 228 (railways on). No Stalingrad order.
- **DERIVED** Joining order states to markers, division locations and paths
  identifies all 58 as hub reserves despite the generic area label. Of 32 marked
  hubs, 28 remain held. Of the 58 divisions, 18 stand on 17 assigned hubs and
  15 head to 13 hubs, including the other 11. The remaining 25 stand or head
  elsewhere. At saved destinations, 23 hubs have one reserve and five have two.
  Actual occupation by any SOV division is 20/28. Routes can change.
- **DERIVED** Replaying the two rings with WA land connections and current
  controllers gives 31 eligible hubs. Dedicated reserves present or en route
  cover 9/9 on the front, 12/12 one state back and 7/10 two states back.
  Orel 9355 and Kursk 9542 are empty with no incoming SOV path. Kursk 3580
  has one division. **ASSUMED** Weekly refresh lag explains the missing orders.
  Verify with `event wa_sov_hubs.2 SOV` while the AI controls SOV.
- **DERIVED** On 22 matched held and marked hubs, test_hub vs this autosave
  gives 11 vs 14 with dedicated reserves present, 13 vs 22 counting routes,
  and 14 vs 14 with any SOV division present. On the six matched low-VP hubs,
  dedicated presence is 0 vs 5, with a route to Moscow 11330 in the new run.
  Different branches, dates and Stalingrad settings prevent a causal comparison.
- **DERIVED** Side effect of the global define, test_hub (8.24, off) vs autosave (8.1,
  on): on 324 ports held in both by 47 other countries, ports with an area-defence
  division present 166 -> 154 (lost 20, gained 8). GER 7 -> 6 (Brittany), ENG 17 -> 16
  (Wales, Kent lost, Suez gained), ITA 13 -> 13. Masks 102 -> 230 and 100 -> 228 on
  every country. Different dates, so not causal; a same-save control is owed.
- **MEASURED** Ghidra: the engine spreads an area order's divisions round-robin over every
  province of the state scoring > 0 (fewest-held first, score only breaks ties). Of the
  25 off-hub reserves above, 12 target forts, 2 VP-1 provinces and 11 none of VP/port/fort.
  Owner ruling 2026-12-12: `PLAN_AREA_DEFENSE_HAS_RAIL_IMPORTANCE = 0` (junctions out,
  hub score kept); forts stay on. Then `MIN_VP_NEEDED_FOR_DEFENSE_ORDER_ASSIGNMENTS = 500`
  (VP no longer makes a candidate; global, all 316 other buffer orders lose city targeting;
  capital bonus kept). Verify the next save has fewer off-hub targets.
- **MEASURED** autosave 2026-12-12 06:22, 1941.08.01 (rails 0 + VP off build, 25 hub orders
  at 230 created 7.30 13h): 378 div = 242 front, 80 other area orders (Moscow 25, Zaporozhe 19,
  Luga 18, Mozyr 10, Krasnodar 9), 54 hub reserves (14.3%; desired sum 106). Of the 54:
  34 on a hub, 4 en route, 16 elsewhere. Off-hub route ends (17, one leaves a hub): 13 forts,
  2 coast, 2 other state; 0 junction/none (was 11). Held hubs with no SOV division: 1/32 (was 8/28).
- Owner ruling 2026-12-12: suspend Moscow (17), Mozyr (20), Luga (36), Zaporozhe (41) and
  Krasnodar (43) while `WA_AI_MILITARY_should_defend_sov_hubs` holds (their gate triggers).
  Verify the next save: no area order on 219/208/200/234/194 outside a hub order; where the
  80 divisions go (front or hubs).
- **MEASURED** autosave 2026-12-12 06:35, 1941.08.01 (suspension build; 28 hub orders at 230,
  created 7.30 14h): 381 div = 292 front, 69 hub reserves (18.1%; desired sum 116), 20 without
  order (Armies 61 and 62, 9 each, scattered), 0 other area orders. Of the 69: 33 on a hub,
  17 en route, 19 elsewhere (off-hub ends: 14 forts, 4 coast, 4 other state, 1 coast+VP).
  9/36 held hubs have no SOV division, each with a reserve en route. Separate run from the
  06:22 save, so the 80 -> front/hub/no-order split (+50/+15/+18) is not causal.
- Owner ruling 2026-12-12: double the hub reserve, `per_hub_permille` 10 -> 20 (2% per hub,
  ceiling 50 hubs at budget 1000). Regenerated: ratios 0.02-0.08. Verify the next save has about
  twice the 69 hub reserves and what the front loses.
- **MEASURED** autosave 2026-12-12 06:41, 1941.08.01 (2% build, 27 hub orders created 7.30 14h,
  same start as the 06:35 run): 379 div = 238 front (was 292), 138 hub reserves (36.4%, was 69),
  3 without order (was 20). 73 on a hub (was 33), 31 en route, 34 elsewhere (forts 26, coast 6,
  other state 3, none 1). 4/34 held hubs empty, each with a reserve en route. Fortless one-hub
  states hold 4 divisions on the hub; Viipurin Karjala 0/7 and Leningrad 2/10 on hubs.
- Owner trial 2026-12-12: 3% per hub (`per_hub_permille` 30, `budget_permille` 1500 so 36 hubs stay
  funded; the generator now allows a budget above the army). Ratios 0.03-0.12.
- **MEASURED** autosave 2026-12-12 06:47, 1941.08.01 (3% build; hub orders created 7.25 6h, an
  earlier start than the 2% run): 371 div = 179 front, 177 hub reserves (47.7%), 12 on order 19
  (state 199), 3 without order. 87 on a hub, 25 en route, 65 elsewhere (forts 46, coast 18, none 2,
  other state 1). Per held hub: 2.6 on the node (2% run: 2.1), 3.3 counting routes (3.1).
  **DERIVED** +39 reserves bought +14 on hubs; the rest went to forts and coasts (round-robin).
  Stale orders: Wolyn funded with its hub lost (5 div elsewhere); Viipurin Karjala 0 assigned.
- Owner ruling 2026-12-12: keep 3%. Reviewer concerns carried (not blocking): measure other
  countries' buffer/area orders (GER, ENG, USA, RAJ, AST, CAN) against a pre-change save, the
  VP and junction defines are global; city-only states may have no candidate; Moscow and the
  five suspended orders have zero reserve outside the ring; the 1942.1.1 handover releases the
  hub reserve at once.

### anti-snaking-micro — PARKED (2026-12-19)
- Owner request following tester feedback on tank snaking (rushing objectives with open flanks
  while the AI fails to cut the corridor). Local define + strategy tuning pending campaign
  verification (no `WA_AI_*` scripted effects/triggers modified). Full 1.20.2.0 binary analysis
  and test protocol in `documentation/WA_AI_FRONT_BREAKTHROUGHS.md`.
- **MEASURED** (1.20.2.0 binary; **ASSUMED** identical on 1.20.2.1 hotfix):
  `HOURS_BETWEEN_ENCIRCLEMENT_DISCOVERY` (`1407da400.c:47` → `1415766f0.c:343-348`, sole reader)
  only weights front distribution (`× 2`) on encirclement shoulders (`141579c20.c:440-516`).
  Actual corridor cutoffs run in `CAIGeneral::HandleAIMicroAttacks` (`141115c90.c` →
  `141116370.c`, ~every 3 h via `14111c2e0.c:74-96`), gated on defensive fronts by
  `MIN_PLAN_VALUE_TO_MICRO_INACTIVE` (`1407f2100.c:46`, `141116370.c:244,874,887`,
  `141119700.c:147`), `PLAN_ATTACK_MIN_ORG_FACTOR_*` (`141116370.c:838-845`), `>= 2` source
  divs next to enemies (`141116370.c:890-893`), and `manual_attack = no` (`141113820.c:82-168`).
  Note: `141119700` (thin-front advance, `<= 0.5` div/prov) does not check `manual_attack = no`.
- Shipped A+B+C+D (`common/defines/05_defines.lua`, `common/ai_strategy/WA_AI_MILITARY_DEFAULT_FRONT_control.txt`):
  (A) `HOURS_BETWEEN_ENCIRCLEMENT_DISCOVERY = 24` (vanilla 72);
  (B) `WA_AI_MILITARY_EXEC_low_equipment_hold` keeps `execute_order = no` / `careful` with
  `manual_attack = yes` (full stop stays on `no_stockpiles_stop` at priority 10000 and fortress
  rails);
  (C) `MIN_PLAN_VALUE_TO_MICRO_INACTIVE = 0.0` (vanilla 0.25);
  (D) `PLAN_ATTACK_MIN_ORG_FACTOR_LOW = 0.75` (was 0.85; reconciled with `MED = 0.75` to preserve
  `LOW >= MED > HIGH`).
- Verification: run multi-date campaign comparisons (and player tank-snake tests on FRA 1940 /
  SOV 1941) against an unedited baseline build. Check: (1) corridor shoulder reinforcement and
  actual neck closures, (2) `[aifc-fortress-line]` (`WA_AI_MILITARY_FRA_no_saar_offensive` during
  1939 Sitzkrieg) and `no_stockpiles_stop` fronts for unintended `141119700` advances or river/fort
  abandonment, (3) `posture_careful` casualty/equipment attrition, and (4) day-tick CPU speed.
- Closed when: tester/campaign runs show improved corridor-cutoff response without Maginot/fort
  abandonment, `no_stockpiles_stop` leaks, excessive `careful` attrition, or noticeable CPU
  regression.

### jap-nsb-starting-army — PARKED (2026-12-10)
- Owner request. Japan's AI starts No Step Back with motorized recon in every template
  that used light-tank recon and without the Sensha mixed brigade or its two divisions.
- Verification: Inspect fresh AI and player Japan starts with No Step Back. Compare
  starting regiments, recon companies and deployed units against their respective OOBs.
- Closed when the AI starts with the modified army and a player starts with the original army.

### jap-infantry-at — PARKED (2026-12-10)
- Owner request. The config selects infantry target 1007 for Japan through 1939. At expiry,
  normal infantry selection resumes. Awaiting the owner-run console check.
- Verification: In observer mode run `event wa_test_tmpl.1 JAP` at startup, in December 1939
  and after the January 1940 calculation. Expect 1007 in both pre-1940 reports, then the
  ordinary infantry target for Japan's current conditions (zero if design is still closed).
- Closed when those selections are observed and the pre-1940 design has 11 heavy infantry,
  four artillery and no anti-tank.

### snlf-marines — PARKED (2026-12-09)
- Owner request. Give Japan the SNLF target whenever it qualifies for marine designs.
- Console: `event wa_test_tmpl.2 JAP` in observer mode. After recalculation, an admitted,
  marine-eligible Japan must log `eligible=1 target_set=1 snlf_selected=1`. An ineligible
  Japan must show three zeros. An eligible non-SNLF country must show `1 1 0`.
- Closed when the console and campaign checks below pass. Awaiting an owner-run game test.
- Verification: In a campaign, inspect Japan's completed marine design for 30 width with
  Pre-Assault Bombardment, the 9/3/2 line, three companies of each regimental type and
  one divisional SNLF battalion. Check all six regimental companies on an upgraded division.
### saar-offensive — PARKED (2026-12-10)
- Awaiting campaign verification. The French offensive checks for German divisions of any type in Saarland (800), Moselland (42) and Baden (801). A division in transit also counts.
- Verification / closed when: in a pre-1940 Franco-German war with the other prerequisites met, the French Saar offensive strategy is active with all three states empty and switches to its defensive counterpart when a German armoured division enters Saarland. A German division in Dobrogea alone must leave the offensive eligible.

### sov-finland-prewar-staging — PARKED (2026-12-11)
- Parked because `WORK.md` already exceeds its four-subject OPEN limit; code updated in working tree (no `WA_AI_*` scripted effects or `on_action` modified -> no console harness owed).
- Owner reports: 2026-09-25 (issue 18: SOV reaches Finnish border only after declaration) and 2026-12-11 ("soviet AI met des divisions contre la finlande trop tard, donc quand la guerre arrive, certaines portion du front sont vides", inspecting `42afa6db` `autosave.hoi4` at `1940.1.1.2`).
- Diagnosis, **MEASURED** on `42afa6db` (`1939.12_Dec.hoi4`, `1940.1_Jan.hoi4`, `plans.py`, `savegame.py`, `map/adjacencies.csv`):
  1. On `1939.12.1.2` (25d before war `1939.12.26.12`), SOV holds **0 divisions** in all 5 border states (`195` Leningrad, `216` Olonetsky, `215` Belomorsky, `1047` Monchegorsk, `213` Murmanskaya) and **0 fronts** on FIN; 171/186 divisions sit in 27 Stalin-Line / interior buffers (`WA_AI_MILITARY_is_sov_free_of_leningrad_commitment` stays true until `SOV_secure_leningrad` hits `progress > 0.1` on `1939.12.8` — only 18d before war, and would never release pre-war after `1940.1.1` due to `WA_AI_CONFIG_before_1940`).
  2. `WA_AI_MILITARY_should_sov_prepare_war_with_finland` waited for `has_completed_focus = SOV_claims_in_baltic` (`1939.12.6`, 20d before war), and `should_sov_stage_finland_border` (`9630`) aborted **6 days before war** on `1939.12.20.16` when `soviet.31` set `karjala_demand`, while omitting state `1047` (Monchegorsk).
  3. 33 impassable province borders + Lake Ladoga split the border into 5 disconnected fronts; SOV had no `prepare_for_war` on FIN, no pre-war `area_priority` on `finland`/`karelia`/`north_russia`, and extra `strategic_region = 326` (+200) only on the south. On `1939.12.8`, SOV created fronts only on Terijoki and Raja Karjala; Belomorsky, Monchegorsk, and Murmanskaya got **0 front orders** until `1939.12.26.23-27.4` (after war started). By `1940.1.1`, Monchegorsk and Murmanskaya had 1 SOV div each and FIN walked into Monchegorsk unopposed.
- Change (reviews 2026-12-11: architecture CONCERNS + lessons CONFLICT resolved — dead `SOV_winter_war_time_passed` removed, verified setters named, `@WA_AI_SOV_KARJALA_DEMAND_GRACE_DAYS = 30` file-scoped, `before_1941` exit added to focus lead-in, `9630` kept non-yielding with `# pool:` because `north_russia` includes Baltic region `37`, `prepare_for_war` registered under DIPLOMACY):
  - New Layer-2 `WA_AI_MILITARY_is_sov_preparing_finland_war` (`WA_AI_MILITARY_triggers.txt`): arms from `SOV_mol_rib_pact` (after POL falls, ~45-60d lead) or `SOV_claims_in_baltic`/`SOV_secure_leningrad`/`SOV_baltic_security` under `before_1941`, or any live FIN focus (`progress > 0`) / wargoal at any date; exits on war, `owns_state = 146`, `karjala_demand` >30d (`events/SovietUnion.txt:1309`), `SOV_winter_war_phyrric_victory` (`common/decisions/SOV.txt:95`), or German/major war/prep.
  - `WA_AI_MILITARY_is_sov_free_of_leningrad_commitment` (7 callers: Stalin Line + Smolensk/Rostov/Minsk/Kiev/Stalingrad/Sevastopol) now reads `NOT = { WA_AI_MILITARY_is_sov_preparing_finland_war = yes }` and standalone FIN war (removes `before_1940`).
  - `should_sov_prepare_war_with_finland` (removes `date < 1940.4.1`, `DATE-LEAK` -1), `should_sov_stage_finland_border`, and `should_sov_theatre_boost_finland` all unify on `is_sov_preparing_finland_war`.
  - New `WA_AI_MILITARY_COUNTRY_SOV_DIPLOMACY_prepare_war_with_finland` (`prepare_for_war id = "FIN" value = 200`); `_FRONT` adds SR `274`/`288` (`+200`); `_THEATRE` splits staging into south `9630` (`195/216`, `0.08`, non-yielding) + north `9631` (`215/1047/213`, `area = karelia`, `0.08`, yielding), adds pre-war `area_priority` (`finland +1000`, `karelia +1000`, `north_russia +200`), and adds `karelia +1000` to wartime `winter_war_THEATRE` / `winter_war_invasion_time_THEATRE`.
  - Pre-Barbarossa / Continuation War light northern screen (owner order 2026-12-11: "oui, rideau léger"; `42afa6db` MEASURED `1941.6_Jun.hoi4`: 0 SOV fronts/divs in `1047`/`213` until `1941.6.24`, reinforcements railing from Rzhev/Kalinin/Chernigov while FIN advances unopposed): new `WA_AI_MILITARY_is_sov_facing_hostile_finland_prewar` (`WA_AI_MILITARY_triggers.txt`, disjoint from Winter War prep; gates on alive non-allied GER + Axis FIN or `GER_prepare_barbarossa`, FIN wargoal/justification, or FIN faction/access with any SOV enemy; stands down on FIN war/NAP/alliance or JAP/CHI war) → `WA_AI_MILITARY_COUNTRY_SOV_THEATRE_screen_finland_north_pre_barbarossa` (`order_id = 9632`, `215/1047/213`, `area = karelia`, `ratio = 0.03`, yielding, + `area_priority karelia = 200`; no `prepare_for_war` so the German front keeps full priority).
- `karjala_demand` `days > 30` cadence table (all timings **MEASURED** in `events/SovietUnion.txt:472,1302`, `events/Finland.txt:9`, `common/decisions/SOV.txt:95`):
  - `t0`: `soviet.31` sets `karjala_demand` (`days = 0`) → `finland.1` in 16-24h → `soviet.12`/`soviet.13` in 5d (`t0 + 6d`). Prep stays ON across `t0..t0+6d`.
  - `t1 = t0 + 6d`: FIN yields (`owns_state = 146`) OR war starts (`has_war_with = FIN`) → `is_sov_preparing_finland_war` flips FALSE immediately.
  - `t2` (peace): SOV wins (`owns_state = 146` → FALSE forever) or pyrrhic peace (`SOV_winter_war_phyrric_victory` → FALSE forever). Only sub-30d edge case = human clicks `soviet.13.b` (`ai_chance = 0`) or external peace in <24d without 146/flag → prep stays on at most until `t0 + 31d`, then disarms permanently.
- Regression risk, **DERIVED** from the 7 callers of `is_sov_free_of_leningrad_commitment`: Stalin Line / interior buffers stay off ~45-60d before Winter War (while MR pact holds and GER is not preparing Barbarossa); if an ahistorical SOV takes `SOV_mol_rib_pact` (after POL falls) or `SOV_claims_in_baltic`/`SOV_baltic_security` and never attacks FIN (or `threat > 0.78` blocks `SOV_demand_karjala`), western buffers stay off until `1941.1.1` (`WA_AI_CONFIG_before_1941`) or earlier if GER prepares/justifies/declares war or any major war starts. `defense_of_sevastapol` already requires a human enemy so peacetime prep is a no-op there. **ASSUMED** (engine): `prepare_for_war id = "FIN" value = 200` makes the engine draw peacetime fronts across all 5 impassable-split border segments (and stops SOV air volunteers while active — moot post-SCW/vs-CHI); `9631` backs up the 3 northern states even if any segment stays unfronted.
- Verification (campaign): in a fresh campaign on this build, check `plans.py SOV <save> --where --fronts` at `1939.11` / `1939.12` (pre-war) and `1940.1` (war start): all 5 border states (`195/216/215/1047/213`) hold SOV divisions before war declaration, northern segments (`215/1047/213`) have pre-war fronts or `9631` staging before war, Finland does not walk unopposed into `1047`/`215`, and Stalin Line buffers re-arm cleanly after Winter War peace. Use `observe`, not `tag SOV`.
- Closed when: a fresh campaign shows pre-war SOV divisions across south (`195/216`) and north (`215/1047/213`) before Winter War declaration, no unopposed Finnish entry into `1047`/`215` at war start, and Stalin Line buffers restored post-peace.

### resource-grade-downshift — PARKED (2026-09-12)
- Parked heading only for the WIP limit (7 under OPEN for 4). **Owner boot 2026-09-12: OK, no
  parse error; COMMITTED + PUSHED on owner order ("boot ok, commit et push").** The console run
  below (DOWN / UP legs) is still OWED before this is anything but a hypothesis. Owner order 2026-09-12: "l'IA doit passer à weakened armor / réduire la
  qualité des munitions en fonction des déficits de ressources (et une mécanique anti-hystérésis)".
- Intended behaviour: an AI country whose net chromium (tungsten) balance sits at or below −10
  AND whose shortfall is at least 35 % of total demand (`resource_consumed@<r> - resource@<r>`)
  for three consecutive monthly pulses redesigns its tanks with `tank_weakened_armor` (the non-APCR shell:
  `_ap_he` / `_hefit`), the production lines follow, and it redesigns BACK once the economy has
  left deficit — without oscillating. Modules MEASURED (`01_generic_tank_modules.txt`):
  strong armour = chromium 1/unit, APCR = tungsten 1..5/unit; the weak grades cost no resource
  (weak armour: hardness −0.2, breakthrough −5 and ×−0.5, max_strength ×−0.8 — the −80 % is a
  modder value, flagged; non-APCR shell: breakthrough ×−0.4, hard_attack ×−0.5).
- Mechanism (the only one MEASURED to move a variant's modules, `sov-cutting-corners-module`):
  enable-EXCLUSIVE design twins + the `equipment_variant` XP lever. `tools/gen/gen_grade_pairs.py`
  writes, for each of the 541 base designs (39 `__cc` designs included), `NOT = { should_mount_* }`
  terms and the twins `__wa`, `__la` (370 APCR designs only), `__wa_la` — 1281 twins, partition
  asserted by the tool (exactly one enabled design per type per state), every twin's modules and
  polarity verified against its base (1281/1281). Twins are a COPY of the base and carry no
  `WA_EQUIPGEN` markers: regenerate after any evaluator apply (`--check` fails on drift).
  `tools/equipment_evaluator/parse_ai_equipment.py` skips the twins (they squared its transition
  table: 2924 twin rows in the first dry analysis); the tanks analysis runs clean (exit 0) after it.
- Latch (`WA_AI_EQUIPMENT_update_shortage_latch_<r>`, `WA_AI_EQUIPMENT_effects.txt`, monthly):
  ENTER = three consecutive pulses with `WA_AI_EQUIPMENT_has_<r>_deficit = yes` (two 45-day armed
  stages; owner call 2026-09-19, raised from two on both resources). Deficit gate (owner ruling
  2026-12-28, `constant:wa_ai_production.equipment_grade.*`): net balance `resource@<r> <= -10`
  (`shortage_min_balance = -10`) AND shortfall `>= 35 %` (`shortage_deficit_ratio = 0.35`) of
  total demand `resource_consumed@<r> - resource@<r>` (MEASURED `hoi4.exe` 1.20.2.1 `FUN_14159a8e0`
  + `FUN_140d11b40`: when `resource@<r> < 0`, `resource_consumed@<r>` returns available supply and
  `resource@<r>` returns the negative shortfall truncated to integer). Replaces Uncharted's flat
  `resource@<r> < -199` (`55edab05ff` / `b232745627`, "Increased resource shortage thresholds
  before low quality armor and shells are used"): mine covers that objection because the `-10`
  floor plus `35 %` relative bar ignores minor/nominal deficits while still triggering for
  medium/minor countries whose total demand is under 200 and preventing superpowers (> 600 demand)
  from tripping under 35 %. **SHIPPED-UNTESTED** for the 2026-12-28 gate update until owner runs
  `event wa_gdn.1` / `.2` / `.3` in console. EXIT = dwell elapsed AND two consecutive
  pulses with no deficit (45-day recover flag). Dwell = 6 months,
  doubled on every re-entry, capped at 24. Every transition opens a 120-day flag that arms
  `land_xp_spend_priority id = equipment_variant value = 500` (new tag-free block
  `WA_AI_PRODUCTION_DEFAULT_equipment_grade.txt`, which also absorbs SOV's cc lever — one writer
  of that type+id, ORed gates, no stacking question). Triggers: `WA_AI_EQUIPMENT_has_<r>_deficit`
  (Tier 1), `WA_AI_EQUIPMENT_should_mount_weak_armor` / `_low_ammo` / `_should_spend_xp_on_grade_redesign`
  (Tier 2). Fail-safe: no pulse (human) = no flag = strong grade.
- Reviews 2026-09-12: lessons CONFLICT → repaired: the first draft exited on
  `can_absorb_<r>_shock_large` (net > 15), unreachable for an importer because the trade AI buys
  to equilibrium and never past it (lessons-log "trade AI never builds a reserve"); exit is now
  equilibrium-based, and the reachability line is written in the effect header (the flip removes
  the draw, so both branches return to "no deficit"; a return the economy cannot carry re-trips
  after two months and doubles the dwell). Architecture CONCERNS → repaired: tool moved to
  `tools/gen/` with the ORDER rule in AGENTS.md, SOV lever folded, both file headers updated,
  compound qualifiers in the naming vocabulary, `gdn_flip_n` writers documented (drivers bypass
  it). Pre-existing on the clean tree, NOT this subject: `check_ai_layers` NAME-COLLISION
  `is_strategic_chromium_exporter` (CONFIG vs WA_AI_ twin) — owner to name or rename.
- Timeline at the real cadences (monthly pulse, weekly equipment pass, 120-day window), per
  resource, worst case = the country cannot carry the strong grade at all:

  - t=0 months: first deficit pulse, stage 1 armed 45 d.
  - t=1: second deficit pulse, stage 2 armed 45 d (stage 1 left to expire).
  - t=2: third deficit pulse, LATCHED, months = 0, dwell = 6, XP window 120 d; twins enabled,
    bases disabled.
  - t=2 → 6: the weekly equipment pass redesigns each chassis holding a variant, 5 XP each, once
    army XP ≥ 50 (cc: T-34 redesigned inside 2 months at natural XP — MEASURED; N chassis all
    finished inside the 120 d window — ASSUMED).
  - t=9: months = 7 > 6 and no deficit (the draw is gone): recover armed.
  - t=10: EXIT, strong designs back, window 120 d, redesigns UP.
  - t=13: if the strong grade re-opens the deficit, re-LATCH with dwell 12 (three pulses again).
  - t=27 → 30: exit, re-latch with dwell 24; later swings at t≈54, 82, 110.

  Worst case over a 10-year campaign: 5 entries + 4 exits per resource = 18 transitions for both,
  ≤ 5 XP × N live chassis each (N ≈ 10-30) → ≤ ~150 XP per transition, ≤ ~2700 XP over the
  campaign against a template desire of 100/day. A healthy economy makes 0 transitions.
- Objection kept on record (this file, `armor-grade-designs`, 2026-09-12 morning): "Measure it
  with a two-way console probe before building anything adaptive." Mine covers it because the
  harness `wa_gdn.2` / `wa_gdn.3` IS that probe, runnable on one country in one session before any
  campaign, and `gen_grade_pairs.py --remove` returns the tree to the pre-subject state in one
  command if the DOWN or UP leg fails — the 1281 twins cost nothing until a latch fires.
- Verification (owner console, `events/wa_test_grade_downshift.txt` recipe): (0) positive control
  — the fielded variant carries the strong modules (if not, the 27 modules no tech enables are the
  blocker, see `armor-grade-designs`); (1) `event wa_gdn.2 SOV`, 2-3 months, save: a NEW variant of
  a chassis in production with `tank_weakened_armor` + `_ap_he`, line pointing at it = DOWN PASS;
  (2) `event wa_gdn.3 SOV`, 2-3 months, save: variant back on strong + `_apcr`, line following =
  UP PASS. Paste the game.log "GRADE DOWNSHIFT" blocks here. Then a campaign: `tlm <TAG>` →
  `gdn_chr_n` / `gdn_tun_n` rise only after ≥ 3 deficit months in the resource series,
  `gdn_flip_n` ≤ 4 per resource.
- Closed when: DOWN and UP both PASS in the console run, and one campaign shows a latch that
  tripped on a real deficit with the redesigned variant in production and `gdn_flip_n ≤ 4`.

### axis-minor-home-buffer — PARKED (2026-09-10)
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build through `cddb2f605d`, normal = historical difficulty DERIVED): partly MET: home-guard orders live for HUN/ROM/BUL/SLO all war, HUN 14-21 % of its army at home; CRO never gets one while Axis at war 1941-44 (ASSUMED: Dalmatian transfers). GER/ITA-unchanged and non-Axis legs not save-readable. Boot leg DERIVED by this campaign.
- Parked because the four OPEN slots are occupied. The implementation is committed as
  `SHIPPED-UNTESTED`; keep it parked until a slot frees up for the owner console run.
- Owner request: non-major Axis faction members keep 25% of their army at home while at war.
- Implementation: shared dynamic gate `WA_AI_MILITARY_should_axis_minor_keep_home_buffer_theatre`;
  Country THEATRE writers for FIN, HUN, ROM, BUL, SLO and CRO target their own home states
  with `put_unit_buffers`, order 9620, ratio 0.25, and both `subtract_*_from_need = no`.
- Amendment 2026-09-11 (owner): the writers listed only the capital state, which parked the whole
  reserve in one interior province. Each country now carries TWO blocks - a frontier tier (order
  9620, ratio 0.15, `subtract_fronts_from_need = no`) over its border states and an interior tier
  (order 9621, ratio 0.10, yielding) around the capital. They sum to the owner's 0.25. The split by
  order id rather than one longer list follows Fix 110: MEASURED on campaign `07270b64`, a flat
  nine-state Italian buffer put six divisions inland and none on the invasion shore.
- Amendment residuals, all ASSUMED: that an unfriendly listed state is dropped while the rest of
  the list arms (the engine documents only "if no state is friendly, strat is invalid"); that
  "friendly" excludes an ally-held state (it probably does not - CRO 887/103 and ROM 76 may be
  ally-held); how N listed states split into engine order instances, hence what `ratio` means per
  state. FIN drops 146/972 from both tiers because its winter-war orders 2/3 already hold them; its
  non-yielding sum is still 0.90 against the 0.75 E4c budget - pre-existing debt, reduced from 1.00
  by this split, closable only by retuning the winter-war blocks (different subject).
- Impact: this deliberately coexists with `WA_AI_MILITARY_total_commitment_active`; the existing
  generic `garrison = -5000` release remains, while the explicit buffer preserves the requested
  home reserve. The lessons review required explicit subtract flags and rejected a shared Faction
  state list; the architecture review required Country-tier writers.
- Verification: boot with no strategy parse errors; then campaign-check FIN/HUN/ROM/BUL/SLO/CRO in
  a German-faction war, including a safe-war `total_commitment_active` window, for armed 9620 and
  9621 buffers and approximately 25% of fielded divisions across the home states. The reading is
  divisions PER LISTED STATE, not a total: at least one FRONTIER state garrisoned in every country
  is the owner's actual request, and a flat total hides the Fix 110 failure. Also read the buffer
  order states before and after the Second Vienna Award and the Dalmatian transfers (the
  partial-ownership and friendly-versus-owned test), and FIN's total areadef share - at or above
  70% is the `minors_home_first` failure signature. Confirm GER/ITA are
  unchanged and a non-Axis minor has no 9620 entry.
- Closed when: the boot check and the campaign checks pass without a regression in the existing
  total-commitment release behavior.

### war-start-suppression-template — PARKED (2026-09-10)
- Parked at creation because the four OPEN slots are occupied. The implementation is applied in
  the working tree and remains uncommitted; move it to SHIPPED-UNTESTED when a slot frees up.
- Owner order 2026-09-10: on war start, give each AI a named `Suppression template` using a
  50-width cavalry design with military police when `tech_military_police` is researched, and a
  5-width fallback otherwise; do nothing when the named template already exists.
- Change: `WA_AI_TEMPLATES_create_war_suppression_template` is called by the existing engine
  `on_war` hook and guards both branches with `is_ai` plus `NOT has_template`.
- Change addendum: before creation, the effect deletes every `Light Cavalry template A` through `Z`
  with `disband = yes`, including when `Suppression template` already exists.
- Harness: `event wa_test_tmpl.3 <AI_TAG>` logs the AI/MP/existing state and the A/Z purge boundaries
  before and after two direct calls; the resulting regiment/support composition still requires the
  owner’s manual template check.
- Regression risk, DERIVED: only AI countries entering a war are affected; existing named templates
  and the separate WA suppression `ai_template` role are untouched. The purge intentionally removes
  any divisions using those lettered templates because it uses `disband = yes`. The fallback uses one
  2-width cavalry battalion plus one 3-width artillery battalion because the active suppression units
  in `common/units/land_cavalry.txt` and `common/units/land_artillery.txt` have those widths.
- Verification (owner game): start a war with an AI that has and one that lacks `tech_military_police`;
  inspect both countries' `Suppression template` designs, then fire another war entry after the
  template exists and confirm it is not duplicated or replaced.
- Closed when: the owner console confirms the 50-width + horse-MP branch, the exact 5-width fallback,
  and the idempotent existing-template branch in-game.
- **Addendum [war-cavalry-disband] (owner order 2026-09-17)**: on the same `on_war` hook, before the
  suppression creator, an AI with >= 100k army manpower disbands (`delete_units`, `disband = yes`)
  its fielded cavalry, templates kept, once per campaign (flag `WA_AI_TEMPLATES_war_cavalry_disbanded`).
  By NAME (owner choice over a unit-type loop): 59 starting OOB templates whose regiments are mostly
  cavalry/camelry (`history/units`, extracted 2026-09-17; police and garrison names included, owner 2026-09-17:
  units go, templates stay) + `Light Cavalry` / `Cavalry` / `Light Camelry` / `Camelry` `template A..Z`.
  Threshold = file-scoped `@WA_CAVALRY_DISBAND_MIN_ARMY_MANPOWER` (`WA_AI_TEMPLATES_triggers.txt`).
  - ASSUMED: the three lettered prefixes other than `Light Cavalry` follow the
    unit localisation (`afo_unit_l_english.yml`); on_war ROOT is the country entering the war.
  - Harness: `event wa_test_tmpl.4 <AI_TAG>` - gate inputs, cavalry division count (by unit type,
    independent of the name list) before / after / re-run, one OOB template kept.
  - Verification (owner console): on an AI major at peace with cavalry, `event wa_test_tmpl.4 TAG`
    reads gate=1, cavalry lower after, oob_cav_template unchanged,
    re-run equal to post; on a minor under 100k, gate=0 and cavalry unchanged.
- **Addendum [suppression-template-alignment] (owner order 2026-11-20)**: playthrough report (screenshot,
  GER garrison = "Light Cavalry template A", 25 cavalry, no MP). Under 300 army XP the calculator aimed
  at 14000 (4 cavalry, no support), so the designer reworked the war-start 25-cav + MP template toward
  it, MP first (ASSUMED engine behaviour, owner reading). Owner rule: a country holding the 25-cavalry
  template aims at 14001 whatever its XP. Change: `WA_AI_TEMPLATES_has_full_suppression_template`
  (`has_template = "Suppression template"`) OR'd into the 14001 branch, 14001 made a one-way latch
  (also stops the pre-existing XP > 300 flicker), and the war-start creator re-runs the calculator
  when the country already has a target. Reviewers: architecture OK; lessons CONCERNS answered by
  the latch. Open ASSUMED gap: a no-MP-tech holder (locked, no support) is aimed at a target with MP.
  - Verification (owner console, cold boot): `event wa_test_tmpl.3 <AI_TAG>` on an AI under 300 army
    XP with a target flag, then `WA_SUPPRESSION_TEMPLATE` reads 14001; in game, its
    `Suppression template` keeps the MP company and no 20+-cavalry lettered copy without MP appears.
  - Committed 2026-11-20 on `ai-rework` (`10a98f62b6`) while the subject stays PARKED (WIP limit
    already exceeded). Owner reported "fix testé" 2026-11-20 after a cold restart; no console
    output pasted.

### campaign-html-report — PARKED (2026-09-07)
- Owner request: an English graphical campaign overview, seven majors and time filters,
  deterministic extraction, maintainable generator in the repository, ignored cache.
- Delivered: `tools/campaign_report/`, six-tab HTML, JSON/CSV export code, content-addressed
  cache, branch checks, English measurement contracts. No gameplay changes in this subject.
- MEASURED (`tools/campaign_report/output/campaign.json`): 132 observations of `a100b67c`,
  1936.2–1947.1. HTML 8.35 MB; cached selection/extraction 21.79 s (before final writing).
- Validation: 17 standard tests pass, one optional parity test skipped in the standard run;
  three-date real-save parity passed separately. Six tabs and shared filters checked in-browser.
- State 2026-09-07 (parked; the digest ask below was done in the same session without an OPEN slot, WIP limit reached): generator delivered; semantic validation of daily armor output, net
  shortage and training/variant needs remains open. These values are null, not guessed.
  Direct file opening was blocked by browser policy; CSV download confirmation, JSON
  download and mobile layout still need browser validation. No OPEN slot consumed.
- Closed when: remaining metric contracts are verified or their explicit limits accepted,
  and direct offline opening plus CSV/JSON downloads are verified in a desktop browser.
- MEASURED 2026-09-07 rerun (owner ask: does it work on the cache): cold build 431.66 s,
  cache 0/132 because the dependency digest covers `common/units` and 15 tank-gun commits
  landed after the first cache (by design); warm rebuild 6.57 s, cache 132/132, HTML 8.4 MB.
  31 unit tests pass (1 optional skipped). Six tabs, quick ranges and end-date filter checked
  over `http://localhost` (`.claude/launch.json` `campaign-report`, `python -m http.server`);
  `file://` still blocked in the in-app browser, CSV/JSON clicks raise no error but the
  sandbox shows no download - desktop-browser check still owed.
- 2026-09-07 owner ask: an `only` button on every row of the country filter (hover-revealed,
  keeps the panel open, selects that single tag). `web/app.js` `renderCountries` +
  `web/style.css` `.only-tag`; HTML re-rendered from the cached JSON via `render`.
- Verification: commands, evidence and limitations in
  `documentation/CAMPAIGN_HTML_REPORT_PROPOSAL.md` and `tools/campaign_report/README.md`.
- Owner ask 2026-09-07: make the report consultable by the savegame-analysis skill so an agent
  gets the high-level view cheaply. Delivered as `tools/campaign_report/digest.py` — `build` now
  also writes `campaign_digest.md` (MEASURED 428 lines / 30 KB for 132 saves x 7 majors; cache
  still 132/132 after the change, `digest.py` excluded from the key) and a `digest` subcommand
  re-cuts it from the JSON (`--tags`, `--every`). `wa-savegame-analysis` gained a "Start from the
  campaign digest" section, `wa-campaign-checklist` step 1 points to it. The HTML stays the
  human view (served via `.claude/launch.json` `campaign-report`).
- Owner report 2026-09-07 (screenshot): the Resource dropdown listed non-resources (delivered,
  destination, efficiency, fuel_*, lended_cic, origin, request, required_cic). MEASURED cause
  `extract.py`: the ledger keys were the union of EVERY depth-1 block of the save's `resources`
  section, while `savegame.py` reads only the five ledger blocks. Fixed to the ledger blocks +
  `to_use`; regression test `test_resource_rows_come_only_from_ledger_blocks`; extractor change =
  cache key change, full re-extraction: MEASURED 146.53 s with `--workers 4` (vs 431.66 s on the
  default 2), dropdown then lists exactly the nine `common/resources` entries, HTML 7.8 MB.
- Owner report 2026-09-07: changing the Resource select at the bottom of Industry reset the view
  to the top. Cause `web/app.js` `render()` empties and rebuilds the whole tab, so the browser
  clamps the scroll. Fix: `render()` restores `scrollY` when the tab is unchanged (covers scope,
  armor filter and heatmap cells too) and scrolls to top on a tab change; MEASURED in-browser
  2290 -> 2290 on select, -> 0 on tab switch.
- Owner report 2026-09-07 (USA 1942.9, no positive resource): the Resources heatmap showed the
  `to_use[2]` unmet-demand column, <= 0 by construction. Data MEASURED correct (`savegame.py
  resources USA 1942.9_Sep.hoi4` = JSON: aluminium net 684 / deficit -680 / effective +4, coal
  effective +5700). Fix `web/app.js`: heatmap and Overview pressure table now show the EFFECTIVE
  balance (net + deficit, what `resource@X` reads), signed, negative = shortage; headings say so.
- Owner report 2026-09-07 (Armor tab, empty charts): `Training requirement` and `Daily production`
  were always empty because `training_need` / `production_per_day` are null for every family
  (`extract.py:338-360`); `armor_production.py` and `armor_training.py` exist with tests but are
  NOT imported by the extractor. Removed the two charts and the always-empty `Units/day` column
  from `web/app.js`; the armor notice now names the three uncomputed metrics. Wiring the two
  modules in is criterion (c) - an owner decision, not done here.
- Owner report 2026-09-07 (SOV medium tank destroyers: 360 in stock, 0 factories, deployed
  spiking 2/0/1/2/0): data MEASURED correct - `stock.py SOV 1945.12_Dec.hoi4 --foreign` holds
  238 `tank_ger_medium_chassis_td_3_3` built by GER (Germany collapsed 1945.11; stock jumps 5 ->
  312 that month), the family is 100 % captured/received and the deployed spikes are 1-2
  vehicles in one division. Presentation fix in `web/app.js`: a notice names the foreign-built
  share of the selected family when it is >= 50 %, and small integer counts get integer
  gridlines (the 2.2 tick read as fake data).
- Owner question 2026-09-07 (variant names vs raw keys): MEASURED in `1947.1_Jan.hoi4` the
  equipment registry names only DESIGNED variants (`name="M36 Jackson"`, `version=1`,
  `parent_id`); the base chassis entry of the same key has no `name` (`obsolete=yes`) and the
  game shows its localised key. `extract.py:419` fell back to the key. Fix in `render.py`:
  `equipment_names()` reads `localisation/replace/*_l_english.yml` for the definitions present
  (presentation metadata in `english_report`, no cache impact); `web/app.js` `variantName()`
  uses it, raw key kept beneath. Test `test_equipment_names_resolve_bare_registry_keys`.
- Owner ask 2026-09-07: sortable columns on every data table. `web/app.js` `makeSortable(table)`
  wired into `tablePanel` (page panels), `showTable` (chart Data dialog) and the sources table:
  click = ascending, again = descending, third = original order; numeric when the primary cell
  text parses (thousands separators, signs), alphabetical otherwise, missing values last; the
  key is the cell's first non-`<small>` child so a snapshot delta or a raw variant key does not
  pollute it; rows are moved not rebuilt (heatmap cell handlers survive). MEASURED in-browser on
  Overview snapshot, Armor variants, Wars table and a Data dialog.
- Owner ask 2026-09-07, three features. (1) Convoy war: MEASURED in `1942.9_Sep.hoi4` USA the
  country `convoys={equipment=...}` pool (2209), telemetry `wa_tlm_nav_convoys` (1841),
  `convoys_destroyed` (9) and the top-level `sunk_convoys_history` ledger (301 records, 24-month
  window, per month/killer/owner); `country_reports/equipment_production` REJECTED as a
  production counter (armor frozen at 73 over four saves while USA built tanks). Shipped: metrics
  convoys_pool/free/in_use/convoy_kills, snapshot `convoy_losses` + `convoy_window`, Wars tab
  section (lost-last-month chart, kills, pool, losses-by-attacker and kills-by-victim share
  tables over the selected period, latest covering save wins per month), digest section.
  (2) Economy fatigue: MEASURED `variables/economic_fatigue` (USA 14 at 1942.9); metric +
  Country status chart + digest column. (3) Factory/dockyard output, consumer goods, efficiency
  growth/cap: NOT in the save - only the WA dynamic-modifier inputs are serialised
  (`dynamic_modifier` list, `usa_kaiser_dockyard_output=0.25`...), the engine total is not;
  needs a WA_TLM probe writing `modifier:<name>` monthly (owner decision, separate subject).
  Extractor change = full re-extraction (MEASURED 137.8 s, 4 workers). Two follow-ups in the same
  session: `convoys_in_use` is unknown when the telemetry exceeds the pool (GER 1947: pool 0,
  frozen telemetry 2582 read as -2582), and `web/app.js` builds its catalog from the UNION of its
  hard-coded keys and the JSON catalog (new metrics rendered as raw ids before).
- Owner batch 2026-09-07 (seven items): legend clicks toggle series (hidden set keyed by chart
  title + series, the axis rescales on the visible lines, last line cannot be hidden); text
  columns of the convoy share tables left-aligned (`tablePanel` `left` option); `convoys_free`
  unknown when above the pool (GER 1945.12+: pool 0, telemetry frozen 2582 - no negative
  convoys nor negative use); everything English at the source (METRICS, warnings, CLI, errors)
  and the render-time translation layer deleted (`presentation()` replaces `english_report`);
  `Negative stock balances` chart replaced by per-country `Stock versus recorded demand`
  panels with shortfall = max(0, requests - stock) DERIVED (digest armor lines say the same);
  helpers `section()` / `countryPanels()` / `armorMeta()` dedupe the tab code. No LLM anywhere:
  stdlib Python + static HTML/JS, no network import (grep). Catalog change = re-extraction.
- Owner question 2026-09-07 (gaps in `Factories assigned to armor`): MEASURED `1943.10_Oct.hoi4`
  USA, 2 of 36 `military_lines` carry no `active_factories=` (queued lines: `queued_factories=26
  requested_factories=26`, engine omits the field at default 0); the extractor read them as
  unknown, which nulled the family sum and cut the curve. Fixed to 0 in the aggregate (raw line
  kept as recorded); regression test added; re-extraction.
- Owner batch 2026-09-07 (four items): cumulative convoy losses derived at build time in
  `convoys.py` (stitched ledger, unknown past the first uncovered month; excluded from the
  cache key, MEASURED cache 132/132) with a last-month/cumulative toggle in the Wars tab;
  remaining factory-chart gaps NOT reproducible - MEASURED 0 null family counts for the 7
  majors and 1 SVG segment per curve in-browser, the screenshot was the stale cached page;
  `Factories requested versus assigned` per-country panel (MEASURED `requested_factories` vs
  `active_factories`, 1308 of 4056 lines differ) - bombing/sabotage attribution impossible,
  the save carries no per-building damage (scan of `states` in 1944.7: only named flags);
  `Import JSON data` button: `boot(text)` is re-entrant, the file replaces the embedded data
  for the session, schema/snapshots/campaign id validated, nothing uploaded.
- Owner batch 2026-09-07 (three items). Theme: `theme_assets.py` turns
  `gfx/loadingscreens/mainmenu_bg.dds` (1960x1440 DXT, MEASURED) into `web/theme_bg.jpg` (136 kB)
  embedded behind the sidebar; aged-paper page, brass accents, serif headings; tokens keep their
  names so no rule changed. Factories: MEASURED `military_lines` carries `damaged_factories`
  (GER 1944.7: 3 of 32 lines) - third curve added, extractor reads queued + damaged fields
  (re-extraction). Dedupe assessment: `extract.py` (534 lines) already imports 11 readers from
  the skill scripts and re-implements a block lexer, the equipment registry (also in `stock.py`),
  the convoy ledger (also `convoywar.py`) and the division/units walk (also `savegame.py army`);
  the skill scripts (6.1k lines, 12 files) each carry their own streaming parser. A shared
  `hoi4save` library is the right target but is a cross-cutting refactor of calibrated analysis
  tools = owner decision, not done here (see the session summary for the phased plan).
- Owner report 2026-09-07 (manpower never falls): MEASURED `manpower.ratio` is the only shallow
  manpower scalar (losses.py ASSUMED free pool) and it DOES fall, rarely - GER 2 decreases /
  132 saves (1937.2-3), ENG 2 (1940.5-6, 400000 -> 350000), FRA 5 (1940.8-10), SOV 23, JAP/ITA
  0 - consistent with the AI raising the law before the pool empties. Shipped: conscription law
  per save (`politics/ideas` x `mobilization_laws` ladder from `common/ideas`, now in the cache
  key), `conscription_rank` metric, Country status panel + law-change table, digest `law`
  column, honest manpower note. In-game comparison of `ratio` still owed (owner). Theme
  (owner dislike, colours distorted): fully reverted, `theme_assets.py` and the JPEG deleted.
- Owner correction 2026-09-07: my 'pool that rarely dips' reading was WRONG (GER flat/rising
  1943-45 under the top law while casualties 3.2M -> 9.5M). Owner: `manpower.ratio` = mobilised
  share of the population. MEASURED confirmation: state `manpower_pool={available locked total}`,
  Ruhr 1943.6 (total-locked)/total = 14.8 % = GER ratio 1481500/1e7. Shipped: `mobilised_share`
  (%), `population`, `manpower_recruitable`, `manpower_free` summed over controlled states'
  pools (the free pool the first question was about), law-rank chart removed (ids, not
  numbers), law kept as a change table + digest line. Re-extraction.
- Owner 2026-09-07: direct double-click opening of `campaign.html` CONFIRMED in a desktop
  browser (criterion (b) half done; CSV/JSON downloads still unconfirmed). Layout: one
  `Mobilisation` section with the mobilised share and the available pool side by side, population
  chart and per-country recruitable panels removed, `manpower_recruitable` metric deleted.
- Closed when: (a) an analysis session uses the digest first and records in WORK.md that it
  chose the right saves/countries from it; (b) CSV/JSON downloads confirmed in a desktop
  browser; (c) the null armor metrics are either verified or their limits accepted.
- Verification: `python -m unittest tools.campaign_report.test_digest`; `python -m
  tools.campaign_report build --campaign a100b67c` prints `cache : 132/132` and a `DIGEST :`
  line; the digest's trend table for GER shows `—` divisions from 1946.01 with the
  "No deployed-division record" line, never a 0.

A real MEASURED symptom, no owner and no fix in flight. One line each; reopen by moving to
OPEN with a session of its own.

### rail-sizing-demand — PARKED (2026-09-04)
- Parked heading only for the WIP limit (4 OPEN). Real state: **TESTED 2026-09-04** — console
  harness run by the owner (below) PASSED; campaign probe (2) still owed.
- Console harness, owner run 2026-09-04 (`barb_supply test.hoi4` resumed, GER, pass of
  1943.5.10, build `526acd975`): `RAILWAY SIZE:` on all 9 accepted hubs — Pskov `states=4
  presence=51 demand=63.75 target=5`, Nevel 5/54/67.5/5, Rostov 5/35/43.75/5, Kursk
  7/92/115/5, Kharkov 4/48/60/5, Orel 6/115/143.75/5, Bryansk 6/110/137.5/5, N. Donetsk
  6/64/80/5, Smolensk 6/57/71.25/5 — **PASS** (Smolensk/Bryansk/Nevel were `target=2` on the
  1943.7.19 pass). Every route reads the cap 5: the known-false control (`states` ≥ 2 with
  `target=2`) did not occur on this front — no thin sector exists here; it stays owed on a
  campaign save with a quiet front. Cost: 10 routes sized, no visible pulse stall.
- Intended behaviour: a land-war railway route is sized for the divisions its frontline hub
  actually feeds, so a hub carrying 35-66 supply of demand is not fed by a level-2 chain.
- Symptom, MEASURED (owner screenshot, supply map 1943.10.13, same GER campaign as
  `barb_supply test.hoi4`): centre-front hubs at 20/28 of capacity (rail level 2/3) against
  29-66 of demand — 29/28 Smolensk, 35/20, 59/28, 66/20, 56/28, 34/28, 21/20. MEASURED (owner
  console log, pass 1943.7.19): those hubs' routes sized at `target=2` (Smolensk, Bryansk, Nevel,
  Pskov, N. Donetsk), Kursk 3, Kharkov/Rostov 4, Orel 5.
- Cause, MEASURED (`WA_AI_PC_railway_land_size_this_route`, `railway_strategies.txt`): the
  demand count `_rsize_prov_` held ONE province — the hub's — so `WA_AI_PC_rail_size_route`
  counted divisions in the hub's state only; the presence ladder (≤ 10 div → 2, 16-20 → 3,
  21-30 → 4, > 30 → 5 after × 2.5 × ratio) then read "≤ 10 divisions" for a hub whose area held
  ~26. Second term, MEASURED: `corridor.target_ratio = 0.4` sizes every route to the
  no-attrition floor by design (LOGISTICS_MODEL §11.4), i.e. 40 % of the estimated need — a
  correctly counted 26-division hub still came out at level 3 (28) against 65 of need.
  ASSUMED (engine): a supply hub feeds an area spanning several states; it is the only reading
  that puts 66 of demand on a hub whose own state holds ≤ 10 divisions.
- Owner rulings 2026-09-04: (1) "oui, il faut compter les états voisins"; (2) "passe le ratio à
  0.5. on augmentera si les changements du 1) n'augmentent pas assez la demande".
- Change (one commit, `# [rail-sizing-demand]`): `WA_AI_PC_railway_land_size_this_route` adds,
  to the hub province, one province of every NEIGHBOURING state that borders the enemy being
  processed (`every_neighbor_state` + the candidate trigger's own enemy test on
  `_current_enemy_tag`); `_rsize_ours_` padded with 0 so the arrays stay aligned (the SUM
  injection mode is not used by this family). New log `RAILWAY SIZE: hub P states=N
  presence=X demand=D target=T`. `constant:wa_ai_railway.corridor.target_ratio` 0.4 → 0.5.
- Impact analysis. Callers of the binding: the three sites inside
  `WA_AI_PC_railway_land_consider_frontline` (land-war family only, all inside the per-enemy
  loop, so `_current_enemy_tag` is always set). The ratio is SHARED with the corridor family
  (`WA_AI_PC_rail_size_route` reads it for both): North Africa corridor targets rise by the same
  25 % under its own floor 2 / cap 4 — accepted, one demand model. Reach: every AI belligerent
  with a land front, historical and ahistorical (no tag, no date). Cost: `every_country` ×
  (1 + neighbours ≈ 3-6) `divisions_in_state` tests per route, ≤ 16 routes per 8-week pass.
  Regression risk, STATED: (i) routes to a hub whose neighbours hold a large parked reserve
  (not at the front) now size higher — bounded by the cap 5 only (the "borders the enemy"
  filter passes every enemy-controlled neighbour too, by design: spearhead divisions inside a
  partly occupied enemy state draw on this hub); (ii) rails never downgrade, so a front that
  later empties keeps its level — accepted by the cap ruling; (iii) two adjacent hubs count
  each other's neighbour states, so a dense front sizes both routes at the same (higher)
  target — intended: the trunk is shared; (iv) a neighbour across a strait touching the same
  enemy adds one state's presence to a route that does not feed it — upward, one state, accepted
  (lessons review). The presence index over-reads a dispersed army (sizer header, LOGISTICS_MODEL
  §11.11) and the widening multiplies the bucket floors paid at the same moment the ratio rises:
  MEASURE the over-reach tell-tale below before the 0.7 / 1.0 ratio step. Not done (optional,
  editing rule 3): extracting the enemy-adjacency test shared by the candidate trigger and the
  sizer into one scripted trigger. DERIVED on the 1943.10 map: Smolensk/Bryansk/Nevel routes go from 2 to
  4-5, and the July pass's 12 slots (now weakest-link first, `rail-admission-churn`) fill
  with their level-2/3 hops.
- Verification, owed to the owner: (1) console — resume `barb_supply test.hoi4` (or the
  1943.10 save) with `WA_AI_construction_logging` on GER, advance to the pass; expect
  `RAILWAY SIZE:` lines with `states=` ≥ 2 for every hub that has a neighbour on the front,
  and `target=` ≥ 3 for Smolensk/Bryansk/Nevel (were 2); known-false control: a hub with
  `states=` ≥ 2 whose neighbours hold few divisions keeps `target=2` (the widening must not
  inflate a thin front) — a frontline with a single enemy neighbour is the only `states=1` case
  and is not the control. (2) campaign
  probe (save-visible, no new TLM): `rail.py 6521 <hub>` on consecutive saves — the narrowest
  link of the Smolensk/Bryansk routes rises above 2 within two passes of the front settling;
  `control owner:SOV --buildings` GER rail_way total rising faster than before this commit.
  Tell-tale of over-reach: level-5 edges appearing on routes whose hub state and neighbours
  hold < 20 divisions in `plans.py --where`.
- Campaign `916b90f6` (same run as above; build ASSUMED to carry this commit). Probe (2)
  **FAIL on the front reading**, MEASURED (`rail.py 6521 <hub>` on 1941.12 / 1942.6 / 1942.12 /
  1943.6 / 1943.12 / 1944.6, 10 hubs): the narrowest link of EVERY Berlin→hub route is **3 on all
  60 cells** — never rose in 30 months. Where the rail went (MEASURED `--path`): the shared trunk
  west of the 1939 border — Ostmark/Poznan `444-3532-6558` 3 → 4, E. Mazowieckie → Lublin 3 → 5;
  east of Wilno (`3320 = 3 = 6340`) and Polesie (`560 = 3 = 6579`) every hop is 3 in 1941.12 and
  still 3 in 1944.6. Volume was not the issue: `pc_built_by_type^13` +303 over the war, rail
  share of PC completions 60 % → 78 %; 1943.6 queue = 12 `rail` projects (Kharkov, Vitebsk ×3,
  Nevel ×2 + 6 partial-path routes at band 700 toward Katowice/Těšínsko/Slovakia, 4 of them
  never funded). Front context (MEASURED `control owner:SOV`): Axis high-water 1942.12 at 16 %
  of Soviet provinces, Moscow never taken, occupation handed to RUK/RBL by 1943.6 (GER rail on
  Soviet soil 464 → 211 is the hand-over, Axis total 669 → 672), Pskov/Nevel/Kharkov hubs lost
  by 1944.6, Soviet reconquest complete 1945.6, SOV inside Germany 1945.12. DERIVED cause: the
  route min is 3 over ~40 hops per route; each pass admits 12 and the fill funds 4-8, so raising a
  route's min by one level needs every level-3 hop of it (~4 passes admitted, ~a year funded)
  before any hub reads 36 — and the level-3 sweep offers same-level hops capital-first, so the
  shared trunk absorbed the budget while the front hubs changed hands. Half the 1943.6 admission
  went to dead-end (partial-path) routes. The sizing fix made the target right; it cannot make
  the rail arrive. Levers for the owner (none taken): funding share for rail (`alloc.fraction` /
  override life), `max_civs_per_project` 20, partial-path routes barred from admission while a
  full route's hops are refused, front-first order within a level (the reverse of what
  irreversibility argues — a rear hop survives a retreat, a front hop is lost with the ground).
- Closed when: (1) pasted here and passing, then (2) on one campaign; ratio step to 0.7/1.0 is a
  separate owner decision recorded here when taken.

### rail-spine-tree — PARKED (2026-09-05)
- **Build spec: `documentation/WA_AI_RAILWAY_SPINE_SPEC.md`** (final, owner-ordered
  2026-09-05 "écris la spec finale"; this entry keeps the state and the evidence).
- Parked heading only for the WIP limit (4 OPEN). Real state: **SHIPPED-UNTESTED 2026-09-05** —
  design agreed with the owner 2026-09-05, code committed the same day, console harness
  (Verification (1) below) NOT yet run by the owner. Owner-admitted; supersedes the trunk/branch reading of
  `rail-sizing-demand` and `rail-admission-churn` (both stay as shipped: sizing and
  weakest-link admission are reused unchanged for the branches).
- Intended behaviour: a land power at war with an enemy worth it builds ONE railway trunk from
  its capital to a railhead placed at the centre of that front, then short branches from the
  trunk to every frontline hub; the trunk is unique (no parallel north/south spines), it is
  started before the war when the target is known, it outranks the theatre corridors, and the
  hop raised next is always the one that unblocks the most hubs.
- Symptom, MEASURED (campaign `916b90f6`, `rail.py` on 6 saves 1941.12-1944.6, 10 hubs): the
  narrowest link of every Berlin→hub route is 3 on 60/60 cells; the German rail went to the
  shared trunk west of the 1939 border (Ostmark/Poznan 3→4, Mazowieckie→Lublin 3→5), nothing
  east of Wilno/Polesie. MEASURED (owner console logs 1943.5 / 1943.6 / 1943.7): the trunk
  flips between two lines depending on which route is pathfound first in the pass — north
  Poznan→Warsaw→Białystok→Grodno→Vilnius (May, June) vs south Ostmark→Lublin→Lwów→Polesie
  (July, with Pskov detoured through Minsk→Vitebsk) — because the pathfinder's ×0.5 for
  "designated network" provinces is a temp of the current pass only
  (`WA_AI_pathfinding_effects.txt:726,769`; cost per hop = 1/(level+1)). MEASURED (`pc GER
  1943.6`): 6 of 12 admitted rail projects were a dead-end stub Katowice→Southern Slovakia at
  band 700 (partial-path factor), 4 never funded — the fallback of a search toward a far
  south-eastern hub (Crimea/Odessa, RUK/ROM-held) that exhausted `_pf_max_its = 100`; the
  partial-path fallback picks the closed node with the HIGHEST cumulative cost
  (`pathfinding_effects.txt:543-552`, comment says "most progress" and is wrong), not the one
  nearest the target. MEASURED (`barb_supply test.hoi4` 1943.5): 80 of 80 rail civs on the
  North Africa corridor while the east had 0 `rail` projects — corridor and land-war share
  band 1000.
- Engine reading, owner ruling 2026-09-05: a hub's supply = the MINIMUM level along its rail
  path (case 1). A single level-5 trunk plus branches suffices. ASSUMED (engine): shared
  capacity on a trunk segment is NOT the binding model; if a trunk tooltip ever reads
  used = capacity, add a second parallel trunk (the R2 rule below already allows it).
- Owner rulings 2026-09-05: (a) railhead = centre of the front by summed distance, 20 %
  hysteresis; (b) trunk only against an enemy worth it: ≥ 4 frontline hubs AND
  (`is_major` or ≥ 40 divisions) — Denmark gets no trunk (owner 2026-09-05: "monte la porte à
  4 hubs de front"; counted on the frontline CANDIDATES that pass the limit check, before the
  `routes.max_per_enemy = 4` route cap — counted after it, "≥ 4" would only ever mean "cap
  reached"); (c) one railhead by default, a second
  only when connecting the far hubs to a new railhead costs less than connecting them to the
  existing spine; routes are computed from the FRONT toward the nearest element of the trunk,
  the trunk being the level-5 network connected to the capital (Paris–Berlin–Minsk at 5 is one
  trunk for GER); trunk hops are raised by the number of hubs they unblock, not level by level
  ("hub served" criterion, 2026-09-05).
- Algorithm, per enemy, per land-war pass (8 weeks at war; also in PEACE toward the
  CONFIG-declared target, e.g. `WA_AI_CONFIG_RAILWAY_GER_to_SOV_window`, so the trunk exists
  on day 1 — lever 1, the only one that adds time instead of factories):
  0. Gate: enemy passes (b); else the current per-route behaviour (routes from the capital,
     floor target) — minors keep today's code path.
  1. Trunk set T = provinces reachable from the capital over rail edges of level ≥
     `spine.trunk_level` (5), walked on the WA cache `WA_AI_PC_railway_connection_level_*`
     with the generated adjacency, bounded (`spine.max_walk` provinces). T empty → {capital}.
  2. Railhead R1: candidates = states with a supply hub held by ROOT / subject / dependent ally,
     NOT frontline; score = Σ over this enemy's accepted hubs of dist(hub, R) +
     `spine.capital_weight` × dist(capital, R) − bonus if R ∈ T; keep the previous R1 (per-enemy
     country variable) unless a candidate beats it by `spine.hysteresis` (0.2). In peace the hub
     set = the border states of the CONFIG target.
  3. Trunk route: R1 → nearest element of T (straight-line pick, then A*); target
     `land_war.rail_level_cap_overland` (5); band `prio.rail_connect` (1100) — lever 2, the
     trunk outranks the corridors at 1000. R1 ∈ T → no trunk route. S = T ∪ trunk route.
  4. Second railhead (ruling c): group B = hubs closer to an alternative centre than to R1;
     R2 = centre of B; kept iff dist(R2, S) + Σ_B dist(h, R2) < Σ_B dist(h, S); at most
     `spine.max_second_railheads` (1). Its trunk route R2 → nearest element of S, same band.
  5. Branches: every accepted hub → nearest element of S (∪ R2 route): straight-line pick,
     then A* — 10-20 hops instead of 50-65, so `_pf_max_its = 100` no longer bites; target =
     the hub's demand (`rail-sizing-demand`, unchanged).
  6. Admission, one budget (`routes.queue_full`): (i) trunk hops by VALUE = number of
     branches attached downstream of the hop whose effective minimum
     min(trunk prefix min, branch min) equals this hop's level — i.e. the hop is what caps
     them — descending, ties by level ascending then capital-first; (ii) then branch hops by
     the existing level sweep (weakest links first); (iii) partial paths are NOT admitted for
     the land family (lever 3; the fallback keeps its coastal-beachhead use, with its
     frontier fixed to the closed node of LOWEST heuristic, nearest the target). Phase A
     (below the floor) stays first for both families.
  Worked example the criterion must reproduce (design wording; the SHIPPED rule adds "and the
  branch's own minimum lies strictly above the hop" — see the "Value rule, DEVIATION" bullet below
  for why the plain count does not reproduce it): trunk Berlin→Minsk 30 hops at 3, branch
  Warsaw→Pskov already at 5 attached at hop 10: value of hops 1-10 = every branch (all
  prefixes share them) and Pskov's min is capped by them → raised to 5 before any hop 11-30
  goes 3→4; Pskov reads 44 after 20 hops of work, not after 60.
- Constants (new group `wa_ai_railway.spine`, all read in one file each): `trunk_level = 5`,
  `hysteresis = 0.2`, `capital_weight = 0.25`, `min_hubs = 4`, `min_enemy_divisions = 40`,
  `max_second_railheads = 1`, `max_walk = 400`. The divisions gate is the one number without
  a measurement behind it — tune after the first campaign.
- Files: `railway_strategies.txt` (route_start per hub = nearest S element; trunk route;
  railhead selection effect `WA_AI_PC_railway_spine_select`, per-enemy railhead memory
  `WA_AI_PC_spine_railhead@<enemy>`); `railway_core.txt` (phase 0 tags `_lseg_trunk_`, the
  value computation and the trunk-first admission; partial routes skipped for the land
  family); a bounded trunk-walk helper in `railway_helpers.txt`; pathfinder fallback frontier
  fix in `WA_AI_pathfinding_effects.txt` (shared with the corridor's coastal use — impact
  analysis owed there); constants file. Log lines: `RAILWAY SPINE: enemy=T T=n R1=p R2=p
  trunk_hops=k`, `RAILWAY TRUNK: hop a->b level=L value=v`.
- Explicitly NOT in scope, owner-excluded: rail cost, civs per project, PC fraction. The
  trunk does not build faster than 79 civs × 5 IC/week allow (≈ 0.5 segment-level/week,
  DERIVED from `PC_ASSIGN` 1943.5); splitting the trunk into sections changes only the
  order, not the duration — hops are already one project each, and the shared prefix first is
  what serves the most hubs soonest. The one legitimate accelerator is the ledger's own speed
  error — see `pc-build-speed` (companion subject, owner-admitted 2026-09-05): the engine
  builds the same 20-civ project 2.6× faster than the ledger charges it.
- Change (shipped 2026-09-05, one commit, `# [rail-spine-tree]` at every site; system doc
  `WA_AI_RAILWAY_SYSTEM.md` "Railway spine" section):
  - `common/script_constants/wa_ai_railway.txt` group `spine` exactly as spec §9 (`trunk_level` 5,
    `max_walk` 400, `hysteresis` 0.2, `capital_weight` 0.25, `in_trunk_bonus` 1.0 = one MEAN
    hub-distance unit, relative, `min_hubs` 4, `min_enemy_divisions` 40, `max_second_railheads` 1),
    each key read in one file.
  - `WA_AI_CONSTRUCTION_triggers.txt`: `WA_AI_PC_railway_land_frontline_candidate` = the route
    budget term + new `WA_AI_PC_railway_state_is_frontline_hub` (the count the gate uses, BEFORE the
    budget); new `WA_AI_PC_railway_state_is_railhead_candidate` (hub state not bordering the enemy);
    new `WA_AI_PC_railway_state_is_served_frontline_hub` (a frontline hub state already at the done
    level: no route, but counted in the trunk values — review repair).
  - `railway_helpers.txt`: `WA_AI_PC_railway_spine_walk` (bounded BFS from the capital over
    `global.WA_AI_PC_railway_connection_level_a^b` ≥ trunk_level → `spine_T_`, once per pass),
    `WA_AI_PC_railway_spine_nearest`; the enemy-threat sort and `WA_AI_PC_clear_project_inputs`
    carry the new parallel route array `railway_route_kind_` (0 land plain route, 1 trunk, 2
    overseas beachhead, 3 land branch started on the spine); the sort's ×1.1 top-threat boost skips a
    trunk first route (it would go above the legacy clamp — review repair).
  - `railway_strategies.txt`: the per-enemy gate in `STRATEGY_land_war` (THIS = enemy: hubs ≥
    min_hubs AND `is_major` or `num_divisions` ≥ min_enemy_divisions); `WA_AI_PC_railway_spine_select`
    (ROOT scope: railhead candidates on the capital's landmass over the three populations, score =
    Σ hub dist + capital_weight × capital dist − in_trunk_bonus × mean hub dist if in T, hysteresis
    against `WA_AI_PC_spine_railhead@var:_current_enemy_tag`, trunk route pathfound at strategy time
    with NO partial and appended FIRST for its enemy at target `rail_level_cap_overland` and band
    `_spine_band_` (1100 at war / 500 in peace), its provinces marked as designated network and added
    to `spine_S_`; optional R2 by the two-centre split (seed = hub farthest from R1, one centroid
    iteration) and the keep test dist(R2,S) + Σ_B dist(h,R2) < Σ_B dist(h,S)); branches:
    `WA_AI_PC_railway_land_consider_frontline` and the two prewar same-landmass sites start at the
    nearest element of S when `spine_active_`; peace mode for the CONFIG-declared targets
    (`_spine_peace_targets_`, filled beside `_scripted_override_targets_`) at band `rail_prewar`,
    gate = the window; every route add site pushes its kind; the six land-family validation
    pathfinds run with `_pathfind_prov_allow_partial = 0`. Logs `RAILWAY SPINE: enemy=E cand=N T=n
    R1=p R2=p|0 trunk_hops=k` and `… BELOW GATE - direct routes`.
  - `railway_core.txt`: phase 0 collects `_lseg_kind_ / _route_ / _hop_` and allows partial paths
    for kind 2 only; a value block (`WA_AI_PC_railway_spine_attach` = the trunk segment whose far
    end is the branch's start; `WA_AI_PC_railway_spine_value_add` = the prefix walk of depth ≤ 2 for
    R2 on R1 and the vote, called for every branch drawn this pass with its own minimum AND for every
    SERVED hub — `spine_done_attach_`, attached at the spine element nearest it — with minimum = the
    level they read done at, `spine_done_min_`); admission = phase A (a trunk head hop never above `rail_connect`) →
    phase T (trunk hops by value desc, level asc, capital-first, priority clamped at `rail_connect`;
    log `RAILWAY TRUNK: hop a->b level=L value=v`) → phase B (branch hops by the existing level sweep);
    `RAILWAY ADMISSION: segments=N head=A trunk=T rest=B attach_miss=M` (M = spine branches, route
    kind 3, whose start is on no trunk segment collected this pass and not in T — phase 0 re-pathfound
    the trunk on another line; "value 0 by design" and "the trunk moved" are then distinguishable).
  - `WA_AI_pathfinding_effects.txt`: the partial-path frontier = the closed province with the LOWEST
    raw heuristic (nearest the target) instead of the highest cumulative cost; a DEEP iteration budget
    (`@WA_AI_PATHFIND_PROV_DEEP_ITS = 300`, file-scoped, single reader) switched on by equality on
    `_pathfind_prov_deep_ = 1` — never `> 0`, an unset temp reads as a scope token — for the trunk
    route's search only (the trunk effect sets it to 1 before and 0 after its call).
  - `tools/constants_registry.json`: group `engine_rail_max_level` ties `spine.trunk_level` to
    `land_war.rail_level_cap_overland` (both 5 = the engine maximum; apart, a finished trunk would
    never join T).
  - `WA_AI_misc_on_actions.txt` `on_peace`: `WA_AI_PC_spine_railhead@<country>` cleared for every
    country ROOT is no longer at war with EXCEPT the CONFIG-declared peace-mode targets
    (`WA_AI_PC_railway_get_scripted_override_targets`) — a peace with anyone else must not wipe the
    peace trunk's hysteresis (own effect block, not gated on the queue; `on_peace` documents no
    partner scope, MEASURED in the install's on_actions files, so the partner cannot be keyed on).
- Served hubs (review repair): a frontline hub state already at the done level fails the candidate
  test (`has_railway_level` at `_check_railway_level`, state-wide) and draws no branch — so the spec's
  "branch Warsaw→Pskov already at 5" is not a route. The trunk under it still caps it, so such hubs
  are collected per enemy (`WA_AI_PC_railway_state_is_served_frontline_hub`), attached at the spine
  element nearest them (DERIVED proxy for their real prefix; straight line, like the branches) and
  counted in the trunk values with the level they read done at as minimum. The worked example is reachable
  through this path: Pskov served at 5, attached at hop 10, gives hops 1-10 value 1 until they read 5.
- Value rule, DEVIATION from spec §5.6 (2) stated: the literal "branches whose effective minimum
  equals level(h)" flips the worked example at the second pass — with hops 1-10 at 4 and ≥ 2 far
  branches at 3 attached at hop 30, hops 11-30 (level 3 = the far branches' effective minimum) would
  outrank hops 1-10 (level 4, Pskov alone), and Pskov would read 44 after 40 hop-levels, not 20.
  Shipped: a branch counts for a hop only if the hop is its effective minimum AND the branch's own
  minimum is strictly above it — a branch whose own hops sit at the trunk's level is held back by
  itself and counts for nothing until phase B moves its hops. This reproduces the example's ordering
  exactly (pass 1 and 2: hops 1-10, value 1 = Pskov; pass 3: all values 0 → level ascending,
  capital-first → hops 11-30). "Mine covers it because": the owner's stated outcome is the example's
  ordering ("hops 1-10 raised 3→4→5 first"), and no static per-hop count reproduces both the example's
  pass-1 numbers ("value = all branches") and its pass-2 ordering; the ordering is the observable.
  Written next to the value computation as ordered.
- Impact analysis (AGENTS.md principle 3). Callers / readers, MEASURED by grep: the land-war gate
  runs for every relevant enemy ROOT directly borders (majors, > 50 factories, direct border); the
  peace mode only for `_scripted_override_targets_` (today `WA_AI_RAILWAY_should_override_GER_to_SOV`);
  `WA_AI_PC_railway_land_frontline_candidate` keeps its three readers (the three population loops)
  and its terms (budget + the new hub trigger = the old body); `railway_route_kind_` is pushed at all
  nine route add sites (consider_frontline 1, overseas A 2, overseas B 1 (kind 2), prewar 4, trunk 1)
  and carried by the sort; the partial-path fallback's remaining callers are phase 0 for kind-2 routes
  and the debug mirrors in `zz_debug_effects.txt` (a partial there now ends nearer the target — debug
  only); the corridor family (`WA_AI_PC_railway_corridor_run_one`) is untouched and already ran without
  partial. Reach: every AI belligerent with a land front, historical and ahistorical alike (no tag,
  no date; the gate is hub count + major/divisions; the peace mode keys on the CONFIG window that
  already existed). Below the gate (Denmark, Luxembourg, an occupied Yugoslavia) nothing changes but
  the loss of partial routes. Regression risk, STATED: (i) phase T admits every trunk hop below its
  target BEFORE any branch hop at or above the floor, so while a 30-hop trunk is being raised the
  branches get only the slots the trunk leaves — the owner's ordering (spec §5.6), stated here as
  the t-table below; phase A (level-0/1 hops anywhere) still goes first; (ii) the trunk pathfind
  runs under the deep budget (300 iterations; the measured 50-65-hop searches exhausted the default
  100; a 30-hop trunk under 300 is ASSUMED to fit — MEASURED only when the harness prints a
  `RAILWAY SPINE … trunk_hops=k` with k > 0). Walk of the failure case, GER→SOV 1941.7: t0 T = {Berlin}
  (ASSUMED no level-5 edge at the capital), trunk search Berlin→railhead fails → `trunk pathfind
  FAILED`, S = T = {Berlin}, the branches start at Berlin as before but WITHOUT partial paths: hubs
  reachable within the default 100 iterations get full routes, the far ones get nothing (they got a
  70 %-band stub before, which connected nothing); t1 (+8 w) the same, since nothing moved — the
  tell-tale is `trunk pathfind FAILED` on every pass with `cand ≥ 4`, and the lever is
  `@WA_AI_PATHFIND_PROV_DEEP_ITS`; (iii) phase 0 re-pathfinds the trunk route like every route; its
  strategy-time path is marked as designated network so the re-pathfind sees the same costs, but a
  route of ANOTHER enemy pathfound earlier in phase 0 can shift it — a branch whose start is then
  off the trunk path attaches nowhere and is admitted as a plain branch for that pass (self-healing
  next pass: same inputs, same marks); (iv) the land family no longer draws partial routes, so a hub
  unreachable through friendly ground gets NO route instead of a stub — intended (the stub connected
  nothing) — and the same-landmass overseas fallback still fires on a direct FAIL (it tested
  `NOT = { _direct_success = 1 }`, unchanged); (v) the railhead scoring costs (candidates ×
  hubs) script sqrt distances per gated enemy per pass, the walk one meta_effect per rail edge over
  ≤ 400 provinces once per pass — about one extra A* per enemy, at the 8-week cadence; (vi)
  `_current_enemy_tag` is overwritten in peace mode for the CONFIG target — nothing in the prewar
  strategy read it before; (vii) the parallel-array contract: a route add without a kind push
  misaligns every later route's kind — the nine sites are listed above, the sort copies the kind.
- Bounded, t-table at the real cadence (8-week pass, `routes.queue_full` 12, `pc-build-speed` ledger:
  a 20-civ segment on German ground ≈ 1 week, on Soviet ground at infrastructure 2 ≈ 1.3 weeks, GER
  79 civs = 4 slots), a 1941-42 GER save with a 30-hop Berlin→railhead trunk at 3 and 9 branches at
  2-3: t0 (pass 1) phase A takes the level-0/1 hops first (none on this trunk), phase T admits 12
  trunk hops 3→4 in value order (the prefix shared by every branch first), phase B gets 0 slots;
  t0+3w all 12 done, the queue idles until t1; t1 (+8w) 12 more trunk hops 3→4; t2 (+16w) the last
  6 to 4, then 6 branch hops at 2 by the sweep; t3-t5 (+24..40w) the trunk 4→5 (30 hop-levels), the
  branches interleave only through phase A / the slots the trunk leaves; ≈ t5 the railhead reads 44
  and every branch is a 5-15-hop job at its own demand target. The binding constraint is the
  ADMISSION cadence (12 hop-levels per 8-week pass), not funding (12 × 800 IC at 4 × 130/day ≈ 3
  weeks) — an observation on `interval.war_weeks` / `routes.queue_full`, both owner-tunable and
  both out of this subject's scope (spec §9 "unchanged"). In peace (§6, GER 1938-41) the same 60
  hop-levels take 5 passes at the 12-week cadence ≈ 60 weeks — fits between 1938.6 and 1941.6 only
  if the CONFIG window opens by early 1940; today `WA_AI_CONFIG_RAILWAY_GER_to_SOV_window` opens
  1941.1.1 (MEASURED, `WA_AI_CONFIG.txt`), i.e. ≈ 2 peace passes ≈ 24 trunk hop-levels before
  Barbarossa — the window is the lever, an owner decision, not taken here.
- Review repairs (lessons reviewer CONCERNS, architecture reviewer CONFLICT then re-reviewed, same
  session): the on_peace purge excludes the CONFIG-declared peace targets (every peace GER signs
  before Barbarossa would otherwise wipe the SOV memory); spec §5.6 (2) and its worked example, and
  this entry's algorithm bullet, carry the shipped "own minimum strictly above" clause; the
  `attach_miss` counter (route kind 3 = spine branch) in `RAILWAY ADMISSION`; the trunk / corridor
  CONNECT / phase-A tie at 1100 stated in the core comment and the system doc (insertion decides,
  no new band); the ×1.1 top-threat boost of the sort no longer applies to a trunk first route and
  phase T clamps at `rail_connect` (1210 would have hit the legacy clamp and dropped to 1000 a week
  later); `spine.trunk_level` registered against `land_war.rail_level_cap_overland`; served hubs
  counted in the trunk values (the example's level-5 branch is not a route); the trunk pathfind's
  deep budget and the failure walk in (ii). Noted, not changed: the peace-mode trunk pushes an
  enemy tag while the four prewar direct-route sites do not (`railway_enemy_tags_` is read only by
  the land-war sort — dormant misalignment, pre-existing shape); phase T keeps offering hops after
  the budget is full, like phase B.
- Owner tuning, 2026-09-05, after the first harness pulse (1941.9.29) and the 1941.12.20 save reading
  (12 hops built per 8-week pass, rail queue idle 5 weeks in 8, 9.5 weeks of war before the first
  pass): (a) the rail override flag timer 30 → **21 days** (`railway_core`; the ENG air-hosting
  writer keeps 30, the shared contract is the VALUE 0.6); (b) `interval.war_weeks` 8 → **6**;
  (c) new `on_declare_war` block in `WA_AI_misc_on_actions.txt`: the railway interval counter of the
  declaring country and of its target is set to 0 when they are AI. DERIVED at 6 weeks: trunk
  Berlin→Nowogródek ≈ 30 weeks instead of 40, rail monopolises the PC pool ≈ 3 weeks in 6,
  override armed ≈ 21 days in 42. Tell-tale to watch on the next campaign:
  `wa_tlm_pc_avail_share_pct` well above 60 % = the override bites too much.
- Owner tuning (2), 2026-09-05, after the logged pass of 1943.4.12 (campaign 1941.10-1943.4, GER vs SOV;
  owner: "implémente L1, L2, L3"). MEASURED on that pass: `RAILWAY ADMISSION: segments=70 head=7 trunk=1
  rest=0`; 8 = `queue_full` 12 − 4 live trunk hops of the previous pass (`queued=1` + `SKIP DUPLICATE`);
  every later `PC START_PROJECT ENTRY` without `PC QUEUED` = the cap. `PC_ASSIGN after_alloc_fraction=73`
  and `PC SPEED speed=4.745` per civ-day: one 20-civ slot finishes an 800-cost segment in ~1.2 weeks,
  DERIVED ≈ 18 segments fundable per 6-week interval against 8 admitted — the cap bound, not the pool.
  `RAILWAY SPINE: cand=6 served=0 T=55 R1=6373 R2=525 trunk_hops=19`: trunk 572 Wołyń → Polesie → Mozyr
  → Bobruysk (12 hops at 2-4) + Mozyr → Kiev (7); DERIVED from the 1943.4.1 save + province coordinates:
  Wołyń was the T element nearest Bobruysk at 83 map units against Grodno 92 (Grodno in T at 5), so the
  trunk ran through the Pripyat marshes and the Minsk / Latgale branches hung off Polesie — the owner's
  "axe secondaire parallèle Kraków–Minsk". `value=0` on every trunk hop (branches at level 1 cap
  themselves — by design).
  - L1 `railway_core` / `railway_helpers` / `PRIORITY_core`: the family cap = max(`routes.queue_full`,
    `WA_AI_PC_alloc_pool` / `alloc.max_civs_per_project` × new `routes.rails_per_slot` 4), the pool
    published by `WA_AI_PC_assign_factories` on the same pulse (assign → progress → railway); a trunk
    reserve of `spine.trunk_share` 0.34 × free admissions (≤ trunk hops phase T can raise) held back from
    the branch heads, which return in a phase A' after phase T. Log adds `cap= free= reserve=`.
  - L2 `railway_strategies` `WA_AI_PC_railway_spine_trunk_route`: `spine.trunk_starts` 3 candidate starts
    (nearest S elements, `_spn_excl_` on `WA_AI_PC_railway_spine_nearest`), each deep-pathfound, kept =
    fewest levels to raise (Σ cap_overland − level on the ledger). Logs `trunk start k a -> R hops= raise=`
    and `… KEPT`.
  - L3 `spine.in_trunk_bonus` 1.0 → 0.25.
  DERIVED at the new numbers, GER 1943.4: cap 14.7 → free ≈ 10-11, reserve 3-4 trunk hops per pass
  instead of 1; a 12-hop trunk from 3 to 5 (24 hop-levels) ≈ 6-8 passes (36-48 weeks) instead of 24
  passes. Owner question answered the same day: `routes.max_per_enemy` 4 → 8 changes nothing for ROOT's
  own hubs — MEASURED 6 `ACCEPTED` under a cap of 4, because `every_controlled_state`'s limit is evaluated
  before the body increments `_routes_for_this_enemy` (ASSUMED engine list-then-execute); it only widens
  the subject / ally populations that run after. Not changed.
  Review repairs (architecture reviewer, CONCERNS): (i) regression risk stated — a cap above 12 keeps
  1000/1100-band rails at the queue head for weeks the pool used to fall through to the 250/100 bands
  (winner-takes-most); the tail is carried by the `[pc-queue]` aging lane, and the tell-tale is the one
  tuning (1) already names, `wa_tlm_pc_avail_share_pct` well above 60 %. t-table at the new cap, GER
  1943.4 (73-civ pool, 3-4 funded rails, ~1.2 weeks each): t0 pass admits ~11 (cap 14.7 − 4 live),
  t0+3 weeks ≈ 9-10 of them built and the pool falls through, t0+6 weeks next pass — rail holds the pool
  ≈ 3-4 weeks in 6 instead of ≈ 2. (ii) the reading rule "every `PC START_PROJECT ENTRY` without `PC
  QUEUED` = the cap" holds for phase A / T / B only: phase A' re-offers the heads phase A admitted, which
  log `ENTRY` + `SKIP DUPLICATE`. (iii) `_rail_queue_cap_` is read with `>` in `railway_helpers`; an
  unset temp would pass — every rail-family caller runs inside `WA_AI_PC_railway` after it is set, and
  the HAZARD sentence at the read site binds any future caller.
  Review repairs (lessons reviewer, CONCERNS — one CONFLICT with the "create the thing outranks improve
  the thing" band lesson): the reserve as first written let phase T fill the queue while below-floor
  branch heads waited, so a hub with NO supply could lose a whole interval to trunk level-raises. Shipped
  shape: phase T is an effect (`WA_AI_PC_railway_spine_phase_T`, `_pt_limit_`) called twice — T takes at
  most the reserve while heads are pending, A' admits the waiting heads, T' takes the rest — so a head
  loses at most the reserve to the trunk in one pass, never the pass. t-table (6-week pass, ~1.2 weeks per
  20-civ segment, admissions counted as `queued_amount_ < cap` = up to the next integer):
  | case | cap | live | free | reserve | heads offered | A | T | A' | T' |
  | GER 1943.4, 73-civ pool | 14.7 | 4 | 10.7 | 3.6 | 7 | 7 | 4 | 0 | 0 (cap) |
  | same, 12 heads pending | 14.7 | 4 | 10.7 | 3.6 | 12 | 8 | 3 | 0 (cap) | 0 |
  | pool < 60 civs (cap = 12) | 12 | 4 | 8 | 2.7 | 8 | 6 | 2 | 0 (cap) | 0 |
  DERIVED: a minor at the floor cap loses 2 heads per pass to the trunk (they return next pass, the
  trunk hops built meanwhile are what those heads will draw supply through). ASSUMED acceptable —
  owner's call; revert = `spine.trunk_share = 0`, which restores today's order exactly. Two-states note:
  `free` is computed on the controller-filtered live count while the cap counts every queued type-13
  (dead included) — after a mass flip free overstates the room and the reserve can eat the real room
  for one pass; the validation sweep clears the dead ones on the same pass, so bounded to that pass.
  L3 release reachability, DERIVED on the 1943.4.1 save (177 hub candidates, the 6 hubs of the pass,
  straight-line scores): with Wołyń as incumbent the best candidate (Bobruysk) scored 0.802 × Wołyń's at
  bonus 1.0 — 0.2 % short of the 20 % release bar, the freeze — and 0.704 × at bonus 0.25: released.
  With Bobruysk as incumbent it stays best under both (ratio 1.0), so the trunk keeps its railhead.
- Owner tuning (3), 2026-09-05, after campaign run 2 (`5432bfeb`, 8 saves 1941.10.7 → 1943.6.28, all on
  the L1-L3 build — `wa_ai_pc_alloc_pool` present in every save; GER–SOV war since 1941.6.22). Owner:
  "c'est mieux sur la logique, le problème principal reste que c'est trop lent … en un an, pas deux";
  "je suis ouvert à un build du tronc de berlin vers la frontière SOV avant barbarossa".
  MEASURED (`pc`, `var`, `tlm`): pool 70-132 civs, fully assigned every save; rails all-or-nothing —
  4 saves fund only rails, 4 saves fund no rail, of which 1941.12 and 1943.1 hold ONE rail with the
  counter at 2 / 0 weeks (the lane ran dry) and 1942.9.13 / 1943.6 hold a fresh lot of 17 / 11 not yet
  assigned; `built[13]` 102 → 330 = 228 rails in 20 months. DERIVED: pool ≈ 5 slots × 3.6 rails/month
  = 18/month capacity → ~60 % used; GER-held east level-steps (rail.py) 163 in 21 months, 2-13 per
  month, worst 1941.12→1942.3. MEASURED shape: level 5 reached Grodno / Polesie / Zhytomyr between
  1942.4 and 1942.9, Kiev 1942.9, Daugavpils 1943.6; T = 107 provinces at 1943.6 (run 1: 80 at 1943.4);
  railhead Wilno → Bobruysk at 1943.1 (L3 released it); one trunk, no parallel axis. Prewar: at 1941.10
  nothing east of Berlin at 5 (T5 = 33). Cause MEASURED in code by the lessons review, not the cadence I
  first blamed: `WA_AI_PC_railway_STRATEGY_prewar_preparation` was dispatched under `has_war = no` only
  (`railway_core` STRATEGY 3), and on the historical path GER is at war with ENG for the whole window —
  the peace mode never ran for GER (ASSUMED for run 2: no save before 1941.10). Target "1943.6 network in one year" = 19 rails/month = 100 % of the
  pool: momentum + a prewar head start, without touching the PC fraction (owner-excluded above).
  M1 vs M2 (owner asked, chose M1 + rails_per_slot 5): M2 alone (`rails_per_slot` 6) fills one interval
  with a lot planned on day-1 geometry and idles again whenever the pool grows; M1 re-plans and
  self-paces to the pool. Shipped:
  - M1 `railway_core` head of `WA_AI_PC_railway`: when the counter is running, `WA_AI_PC_railway_refill_on`
    = 1 (set at the pass tail when the pass ADMITTED segments, head+trunk+rest of the admission; a pass
    that admits nothing switches it off — review repair, the first draft tested `has_war`) and live rails (`WA_AI_PC_railway_count_live_rail`, the skip gate's count extracted
    to `railway_helpers`) < new `routes.refill_slots` (1) × `WA_AI_PC_alloc_pool` / 20 → counter = 0, pass
    now with the countdown PRESERVED (`_rail_refill_saved_`, restored minus this week's tick at the tail —
    review repair: the first draft re-based the counter, so recurring refills would have pushed the
    scheduled pass out and the override to 0 days in 42); `_rail_refill_pass_` = 1 blocks the ×0.6
    override re-arm, so the ratio stays 21 days in 42.
    Log `RAILWAY REFILL: live= slots=`. `routes.rails_per_slot` 4 → 5.
  - P1 `railway_core` STRATEGY 3: the prewar strategy is dispatched at war too when
    `WA_AI_CONFIG_RAILWAY_has_scripted_override` holds (at war it reads the CONFIG targets alone — the
    wargoal / justification population is gated `has_war = no` in `railway_strategies`); band 500 sits
    below the overseas-war routes (1000) and above every non-rail band. `WA_AI_CONFIG.txt`
    `WA_AI_CONFIG_RAILWAY_GER_to_SOV_window`: `date > 1940.7.1` (was 1941.1.1). Pass tail: a country with
    `_rail_peace_work_` = 1 and no war resets the counter to `interval.war_weeks`.
  t-table at GER run-2 numbers (pool 100 = 5 slots, 1.2 weeks per segment, capacity 25 per 6 weeks):
  | step | today | M1 + slot 5 | note |
  | --- | --- | --- | --- |
  | t0 pass admits | 16 (cap 20 − 4 live) | 21 (cap 25 − 4) | cap = pool/20 × rails_per_slot |
  | t0 + 3 weeks | ~13 built, 3-7 live | ~13 built, 8 live | 5 slots × 1.2 weeks |
  | t0 + 4 weeks | lot done, lane empty | live < 5 → REFILL pass, +~20 admitted | assign funds them the next pulse |
  | t0 + 6 weeks | scheduled pass | scheduled pass (override re-armed here only) | 21 days in 42 unchanged |
  | built per 6 weeks | 16 (64 %) | ~23-24 (~95 %) | capacity 25 |
  | no-work case (network at target, every pathfind failed, cap full) | scheduled pass every 6 weeks | the pass admits 0 → `refill_on` = 0 → no refill until the scheduled pass | worst case one pass per weekly pulse never persists |
  Bounded: at most one pass per weekly pulse per country, and only while the previous pass admitted
  something; refill needs pool > 0 and a prior pass on this build. ASSUMED: the cost of ~2 passes per
  6 weeks (up to 3 deep pathfinds per railhead plus the branches) is negligible — not measured. Lower
  bands while rails hold the head continuously (air 350/300, strategic 250, default 100): carried by the
  `[pc-queue]` aging lane (`alloc.aging_lane_weeks` 12, up to 3 candidates per pass) and the `[uk-air-basing]`
  air lane; the tell-tale stays `wa_tlm_pc_avail_share_pct` well above 60 %. Prewar override share:
  the scheduled prewar pass at war cadence arms the ×0.6 flag 21 days in 42 of 1940.7-1941.6 (was never,
  since the strategy never ran) — accepted, it is the head start the owner asked for. Prewar DERIVED:
  Berlin→Grodno/Brest ≈ 50-60 level-steps ≈ 3-4 months at the war rate, 11 months available from 1940.7.
- Verification (3), owed: next run — a 1941.5 save: T reaches Grodno / Brest at 5 (`rail.py` widest
  from 6521), `WA_AI_PC_railway_INTERVAL_counter` ≤ 6 in peace, `RAILWAY REFILL` lines in a logged
  wartime month, `built[13]` ≥ 19/month on the war saves, no save with one rail left and the counter
  running; known-false control: a country at peace with no CONFIG target keeps the 12-week counter.
- Verification (3) RESULTS, campaign `8bf94908` (BHU observer, monthly saves 1936.2-1945.8, all on
  the M1/P1 build — `wa_ai_pc_railway_refill_on` present from 1940.6; Barbarossa 1941.6.22). Scripts
  `run3_rail.py` / `run3_rate2.py` / `run3_front_hubs.py`, extractions `run3_pc.md` / `run3_front.md`
  (session scratchpad). PASSED on the two owner criteria, one open question:
  - P1 PASSED, MEASURED (rail.py): the level-5 component from Berlin = 26 provinces at 1940.6, 35 at
    1940.9, 69 at 1940.12 with its eastern end at Grodno, 72 at 1941.3-6; `rail-prewar` (500) rails in
    the PC queue at 1940.9 (Poznań, Kraków, Ostmark, Brandenburg) and 1940.12 (Łódź, Kraków, Katowice,
    Kielce, Poznań); 1941.3 and 1941.6 hold NO rail with `refill_on` 0 = the border network was done
    (Grodno / Białystok read 5 at 1941.6). Railhead memory SOV = 6464 in peace, Wilno at 1941.9,
    Bobruysk from 1941.12.
  - One-year target PASSED, DERIVED: T5 = 89 (1941.12), 105 (1942.3), 120 (1942.6, one year in) against
    run 2's 107 after two years; GER+subject east level-steps 10-15 per month 1941.7-1942.6 (run 2: 8);
    `built[13]` +17 to +24 per month over the same window (run 2: 11). Hubs at 5 from Berlin: Minsk,
    Bobruysk, Gomel at 1942.3, Daugavpils 1942.6, Kiev and Dnipropetrovsk 1942.9. Trunk shape: Königsberg
    - Kaunas - Wilno - Minsk (no marshes) then Bobruysk, a Kiev line and a southern Lwów - Vinnytsia -
    Cherkasy - Dnipropetrovsk line at 1000.
  - M1 PASSED, MEASURED: no war snapshot with one rail left and the counter running; 1941.9 shows a fresh
    lot of 20 trunk hops (1100) appended; `refill_on` = 1 on every snapshot 1941.7-1942.6.
  - OPEN, MEASURED: from 1942.9 GER's queue holds no eastern rail in any snapshot (`refill_on` 0), while
    frontline hubs facing SOV read Kharkov 4, Chernigov 3, one Gomel hub 2 until they are lost
    (1943.6-1944.6); `built[13]` still +111 in 1942.12-1943.6 but in the Baltic, Kuwait and Tripoli. The
    railhead stayed Bobruysk 1941.12-1944.6 while the front stood 200 km east. Cause not readable from
    saves — harness: load `1942.10_Oct.hoi4`, `tag GER`, `effect d_WA_spine_pass`, tag back, next Monday;
    read `RAILWAY SPINE cand=`, the `PATHFIND … FAIL` lines and `RAILWAY ADMISSION`.
  - Noted, one line: spines also armed for ENG (railhead British Somaliland), FRA (Rhineland) and POL
    (Vienna); 1940.9 funded 60 civs of East-Africa rails at 1000 while the prewar trunk at 500 got 20.
  - Front, MEASURED (`control`, `army`): Axis peak 37 SOV states at 1942.9-12 (Kharkov, Crimea);
    Leningrad, Moscow, Rostov, Stalingrad never fall; SOV retakes Kharkov by 1943.12, Dnipropetrovsk,
    Riga, Minsk by 1945.1; 1945.8 war still open, GER 335 divisions vs SOV 434, Kiev and Crimea still
    Axis-held. Rail is not the reader's explanation for the stall: the 1942.9 front hubs read 4-5
    except Chernigov 3 and one Gomel hub 2.
- Verification, owed: (1) console — a 1941-42 GER save with logging: one `RAILWAY SPINE`
  line per enemy passing the gate (with `served=N` and `trunk_hops=k > 0`), R1 in the centre of the front (Minsk/Gomel area for a
  Pskov–Rostov front, never Riga or Kiev), every branch pathfound from an S element with ≤ 20
  hops, the first `PC QUEUED` of the pass on trunk hops in value order, no band-700 stub; a
  1938 GER save: trunk toward the CONFIG target queued in peace; known-false control: Denmark
  (or any enemy failing the gate) logs no SPINE line and keeps direct routes. (2) campaign —
  `rail.py 6521 <hub>` narrowest link rises above 3 on at least one route within 3 passes of
  the front settling, and the two-spine signature (rail raised on both the Warsaw and the
  Lublin lines in the same year) is absent; `pc GER --match rail-prewar` shows no 700-band
  stubs; corridor projects no longer hold 100 % of rail civs while a land front is open.
- Closed when: (1) pasted here and passing, then (2) on one campaign.

### pc-build-speed — PARKED (2026-09-05)
- **Build spec: `documentation/WA_AI_RAILWAY_SPINE_SPEC.md` §8.**
- Parked heading only for the WIP limit (4 OPEN). Real state: **SHIPPED-UNTESTED 2026-09-05** —
  owner-admitted 2026-09-05 ("ajoute la correction des défauts du modèle à la spec"), code committed
  the same day, console harness (Verification (1) below) NOT yet run by the owner. Companion
  of `rail-spine-tree`: it is the only lever that shortens the trunk without touching rail cost,
  civs per project or the PC fraction (all three owner-excluded), and it is a model error, not
  a knob.
- Intended behaviour: the priority-construction ledger charges a project at the same speed
  the engine would build it — factory output × the builder's country construction modifiers ×
  the state's infrastructure multiplier, per building type — so PC neither under- nor
  over-paces the AI relative to what the player sees in the construction tooltip.
- Symptom, MEASURED (owner screenshot, GER construction tooltip June 1943, a 3-province
  railway project): cost 2 400 = 3 × 800; factory output 2.50; "Output from 20 factories:
  50.00"; modifiers +5 +5 +5 +20 +10 −25 + 5×5 = **+45 %**; "State infrastructure: ×1.80";
  construction speed **130.50/day** (= 50 × 1.45 × 1.80). MEASURED (`barb_supply test.hoi4`
  vs `autosave.hoi4`, one weekly pulse apart, project 11 at 20 civs): remaining 495 → 145 =
  350 per pulse = 7 × **50/day** — the ledger runs at 2.5 × 1.0 × 1.0. Ratio engine/ledger
  **2.6** in Germany; DERIVED 1.7-1.9 on Soviet ground (infrastructure 2-3).
- Cause, MEASURED (`WA_AI_CONSTRUCTION_PRIORITY_core.txt` `WA_AI_PC_get_build_speed`, THIS =
  state, called as `var:WA_AI_PC_target_state^_project_id = { … }` from
  `WA_AI_PC_update_project_progress`): (1) `modifier@production_speed_buildings_factor` and the
  per-type `modifier@production_speed_<type>_factor` are read in STATE scope; the modifiers are
  of category **country** (install `modifiers_documentation.md`, "Categories: country,
  war_production"), so the read returns the state's value = 0 for every building type — the
  +45 % (and the −25 % fatigue) never reach the ledger; (2) the infrastructure multiplier
  `1 + 0.1 × infrastructure_level` is applied only to types 5-12 and 15-16 (factories,
  refineries); the engine applies it to the railway too (tooltip ×1.80 at infrastructure 8),
  and ASSUMED to every province/state building (to verify per type against the tooltip
  before widening beyond rail: air bases, radars, naval bases, supply hubs).
- Change (shipped 2026-09-05, one commit, `# [pc-build-speed]` at every site):
  `WA_AI_PC_get_build_speed` (`WA_AI_CONSTRUCTION_PRIORITY_core.txt`, THIS = state, ROOT =
  builder) reads the country-category `production_speed_*` modifiers inside `ROOT = { }` (the
  block form rather than the spec's `ROOT.modifier@…` prefix — same fact, temps are
  chain-global), adds the one STATE-category member `state_production_speed_buildings_factor`
  read on the state, and applies the infrastructure multiplier (1 + `infra_per_level` × level) to
  EVERY PC type except infrastructure (type 1) — MEASURED: the mod's `00_buildings.txt` flags
  every other PC building `infrastructure_construction_effect = yes`; MEASURED on the rail
  tooltip for one flagged type; ASSUMED that the flag is the engine's switch for the others
  (the harness's known-false control on a non-rail type tests it). Publishes `pc_speed_mods_`
  / `pc_speed_infra_`. Constants: `wa_ai_pc.speed.factory_output = 2.5` registered against
  `NDefines.NProduction.POWERED_FACTORY_SPEED` (05_defines.lua; BASE is 0.0 in this mod —
  MEASURED), `wa_ai_pc.speed.infra_per_level = 0.1` (DERIVED: vanilla
  `INFRA_MAX_CONSTRUCTION_COST_EFFECT` = 1.0 spread over 10 levels; a ratio, not registrable).
  `WA_AI_PC_assign_factories` logs `PC SPEED: type=T state=S mods=M infra=I speed=X` for the
  first funded project of each call (under `WA_AI_construction_logging`; the mid-week
  completion recursion re-enters the allocator, so up to ~10 lines a week, log-only).
- Impact analysis (AGENTS.md principle 3). Callers of `WA_AI_PC_get_build_speed`, MEASURED by
  grep: the two sites in `WA_AI_PC_update_project_progress` (ETA pick and progress apply) and
  the new log site — all reached from the per-country weekly block
  (`WA_AI_misc_on_actions.txt`) and its own recursion, so ROOT = builder everywhere; no event
  or WA_TEST caller. Shared by EVERY PC type (air bases, radars, refineries, ports, hubs,
  rails, corridors, conversions). Every PC project on every AI country gets ×(1 + country +
  state mods) × (1 + 0.1 × infrastructure) — faster in a healthy economy, SLOWER under an
  economy-fatigue penalty (MEASURED `00_static_modifiers.txt`: `economy_fatigue_bad_modifier`
  carries `production_speed_buildings_factor = -0.5`, so the slow side reaches −50 %, not only
  the −25 % of the June 1943 tooltip). `savegame.py pc` `eta_d` reads the stored
  `wa_ai_pc_build_time`, which the progress site now writes at the corrected speed — no
  arithmetic mirror to change (MEASURED, the command has no speed literal). Temp hygiene: the
  log site overwrites `_project_building_type` / `construction_speed_`; MEASURED no reader
  follows in the fill, and both recursion callers re-set them before reading. Reach: historical
  and ahistorical alike (no tag, no date). Regression risk, STATED: PC allocation
  (`alloc.fraction` 0.40) was calibrated with the slow ledger; the same civ share now buys
  1.5-2.6× more buildings (DERIVED from the tooltip ratio; up to ×2 more on high-infrastructure
  German ground for the non-rail types now under the multiplier) — the corridor, air-base and
  refinery families all accelerate, which may reopen the "over-building" readings the caps were
  set against (LOGISTICS_MODEL rule 3). The owner's ruling is explicit: speed honesty is
  wanted; retune caps on measurement, not pre-emptively.
- Review repairs (lessons + architecture reviewers, same session, both CONCERNS, no CONFLICT):
  the state-category modifier added (was ignored); the infrastructure type set keyed on the
  building file's flag instead of a per-type tooltip deferral (the flag is the mod's own
  statement, the deferral premise was false); 0.1 declared as a constant with its derivation;
  the spec's `ROOT.modifier@…` wording aligned to the shipped block form; the fatigue figure
  corrected to the static modifier's −0.5.
- DERIVED effect on `rail-spine-tree`: trunk Berlin→Minsk 3→5 at 79 civs from ≈ 122 weeks to
  ≈ 50-70 weeks (Reich hops ×2.6, Soviet hops ×1.7-1.9); the prewar trunk fits comfortably
  between 1938 and 1941.6.
- Verification: (1) console — resume `barb_supply test.hoi4` with logging, one pulse: a
  20-civ rail project in a German state loses ≈ 913/pulse (7 × 130.5) instead of 350 and the
  `PC SPEED` line shows mods=0.45 infra=1.8; known-false control: the same project on a
  Soviet-owned state with infrastructure 2 shows infra=1.2, and a country with no
  construction modifiers logs mods=0 and 350/pulse unchanged. (2) campaign — GER
  `wa_tlm_pc_built_n` per year ≥ 1.5× the `916b90f6` figure (503 over the war) at the same
  `avail_share_pct`; tell-tale of over-reach: air-base/refinery caps hit earlier than before
  (`pc_built_by_type` 2/16 rising faster) — then retune those caps, not the speed.
- Closed when: (1) pasted here and passing, then (2) on one campaign.

### dmz-build-loss — PARKED (2026-08-30)
- Parked at creation: WIP limit (4 OPEN slots held by the armour subjects). **Fix is APPLIED in
  the working tree, uncommitted** — move to SHIPPED-UNTESTED when a slot frees or at commit.
- Scope: owner report 2026-08-30 (Discord, joueur 156) + owner order "applique le fix". Intended
  behaviour: the shared-slot construction walk never targets a state where the building cannot
  legally land.
- Symptom, MEASURED (player report): GER's WA_AI_C.0 bootstrap fires `WA_AI_queue_MIC` 100×,
  only ~58 mils appear; CIC/REF/SILO after it land fine.
- Cause: `arms_factory` (and dockyard, air_base, anti_air_building) is `disabled_in_dmz = yes`
  (`common/buildings/00_buildings.txt:134`), GER starts with 5 demilitarized Rhineland states
  (42/51/799/800/801, cleared by the remilitarization focus `germany.txt:7680`), two of them
  infra-10 at the top of `WA_AI_shared_slot_scores`, and no WA_AI construction trigger checked
  `is_demilitarized_zone`. ASSUMED (engine): `add_building_construction` of a disabled_in_dmz
  building into a DMZ state is a silent no-op — corroborated by the MIC-only fingerprint and by
  a tier-machine simulation reproducing 53/100 landed.
- Fix applied 2026-08-30: `is_demilitarized_zone = no` added to `WA_AI_available_MIC/NIC/AIR/
  AIR_allied/AA` (`common/scripted_triggers/WA_AI_CONSTRUCTION_triggers.txt`, `# [dmz-build-loss]`
  comments; the MIC anchor names the 00_buildings.txt dependency and radar/CIC/REF/SILO as
  deliberate exclusions) AND to the four `WA_AI_queue_FORT_CITIES/FORT_BORDER/CFORT_BASES/
  CFORT_COAST` limits (`WA_AI_CONSTRUCTION_queue_functions.txt` — bunker/coastal_bunker are
  disabled_in_dmz and the `WA_AI_forts_constructed_*` counters would inflate on dropped adds,
  same idiom). `check_ai_layers.py` 0 ERROR; `check_constants.py` errors are pre-existing
  `@advisor_*` debt in `common/characters/{ENG,GER}.txt`, untouched here (recorded, needs its
  own owner-requested subject to fix or waive).
- Reviews 2026-08-30: architecture CONCERNS (its two in-tree items were a stale read mid-edit —
  all five terms + the anchor were already landed; the @advisor exit-0 point recorded above),
  lessons CONFLICT resolved as follows: idiom copies FORT/CFORT fixed in the same change (this
  entry); the PC copy is an explicit closing criterion below (its correct form is per-type — a
  blanket DMZ term in `WA_AI_PC_can_build_project` would also block CIC/REF/infra projects that
  ARE legal in a DMZ, so it needs the type→building map, not this change's one-liner); the
  phantom-committed residual gets its t0/t1/t2 table below instead of the bare word "persists".
- Phantom-committed walk (residual on saves that ran the PRE-fix build; a fresh game on this
  build writes no phantom at all). Cadences: monthly C.10 pulses, TTL 1000 days, completion
  moves a level queued→built. Reference state: GER 51, built ~3, phantom committed ~13:
  - t0 (pre-fix burst): committed = built+10, TTL flag live; engine dropped the adds (DMZ);
    loading the fix mid-save makes the DMZ term skip the state entirely from the next pulse.
  - t1 (remilitarization, ~1936.3 historical, possibly never ahistorical): DMZ term passes;
    committed still +10 but < 45 → the state is AVAILABLE, not blocked. Only `depth_ok` reads
    10 ≥ 3 → tier C/D (a preference), so the state is deprioritized yet still placeable in
    big bursts.
  - t1→t2: each completed level raises built, shrinking the gap by 1; any 1000-day add-free
    window lapses the TTL and the next add rebases committed = built. Depth preference recovers
    gradually; at no point is any state hard-blocked.
  - t2 (TTL lapse or gap absorbed): committed honest again (`WA_TLM_sq_rebase_down_n` counts
    the lapse path); behaviour normal.
- Closed when: (1) an observer game on this build shows GER's day-1 construction queue holding
  ~100 queued mils (owner count, or `WA_TLM_sq_adds_by_type^1` ≈ 100 with the in-game queue
  matching), with zero of them in states 42/51/799/800/801 before remilitarization; AND (2) the
  PC copy of the idiom is closed: `WA_AI_PC_can_build_project` (or
  `WA_AI_PC_building_slot_available_for_type`) refuses a DMZ state for the PC types whose
  building is disabled_in_dmz (rocket_site, rail_way/supply via the railway queue), verified by
  grep + one console read.

### eng-minelaying — PARKED (2026-08-30)
- Parked at creation: WIP limit (4 OPEN slots held by the armour subjects). **Fix is APPLIED in
  the working tree, uncommitted** — move to SHIPPED-UNTESTED when a slot frees or at commit.
- Scope: owner request 2026-08-30 (Discord, joueur 156): the UK must minelay around the home
  island; he added the "Black Swan Mine Layer" on_research variant (`5e179dfb6`) and asked for an
  ENG goal file under `ai_navy/goals`. Intended behaviour: the ENG AI lays mines in home waters.
- Symptom, MEASURED (script, both trees read): the chain was broken in four independent places —
  1. NO `role_ratio naval_mine_layer` anywhere in WA `common/ai_strategy`: vanilla gives it to
     every major (install `default.txt:280`, `ENG.txt:1041`) and the replace_path dropped them
     all, so the minelayer role had zero production share and the AI never built the designs
     `ai_equipment/ENG_naval.txt:3874` declares;
  2. the fleet template referenced `Minelaying_1` while the task force is `MineLaying_1`
     (WA-introduced case mismatch; vanilla is consistent both sides);
  3. `MineLaying_1` accepts only `destroyer role = 4` while ENG's minelayer designs sit on
     frigate hulls (unit type `frigate`, `ship_frigate.txt:8`) and a submarine — no match;
  4. goal `generic_mine_laying` at priority 1–8 against WA's convoy protection 15–30 /
     invasion defense 15–25 / dominance 10–20 — mining scores last, fleets never reach it.
- Fix applied 2026-08-30 (5 changes + 1 induced, `# [eng-minelaying]` comments):
  `WA_DEFAULT_production_navy_main_focus_on_minelayers` (`role_ratio naval_mine_layer 5`, gate
  `WA_AI_PRODUCTION_should_build_minelayers` — renamed from the unconsumed
  `_main_focus_on_minelayers` for the layer checker; ENG-only via
  `WA_AI_CONFIG_focus_on_minelayers`); new `goals_ENG.txt` (mines_planting 10–18) paired with
  `blocked_for = { ENG }` on the generic goal (vanilla pattern); new `MineLayingFrigate_1` task
  force + fleet template; case typo fixed; `role_icon_index = 4` on the on_research variant
  (`naval_eng.txt`, engine default is 'auto'). Both design paths carry role 4 — ai_equipment
  `mine_layer_light` already had it (`ENG_naval.txt:3909`).
- Displacement, DERIVED (lessons-reviewer requirement): ENG role_ratio sum 157 → 162, so
  minelayers take ~3% of dockyards (~3 of ~100), proportionally from every role; convoy floors
  (`equipment_production_min_factories`) are forced lines, unaffected.
- Deliberate scope cut, recorded: vanilla gave the ratio to ALL majors; here ENG only, per the
  owner ("Not every country needs to prioritize it"). Every other navy stays at 0 minelayer
  share by design, not by gap.
- Reviews 2026-08-30: architecture CONCERNS (its blocking point, +1 LAYER4-NON-DECISION, closed
  by the gate rename — `check_ai_layers` 0 ERROR, DATE-LEAK baseline tightened 130→120 for the
  drop inherited from `5e179dfb6`); lessons CONCERNS (all three required lines are the three
  bullets above). `check_constants` errors are pre-existing `@advisor_*` debt in
  `common/characters/`, untouched here.
- ASSUMED until live: the task force `role = 4` filter matches the design's `role_icon_index`
  (systematic vanilla correlation, no in-game measurement yet).
- Closed when: owner live check (`tag ENG` + `imgui show ai_navy`) shows a `mines_planting`
  objective armed in home waters with `MineLayingFrigate_1` filled, and a campaign save shows an
  ENG minelayer production line plus mines actually present in North Sea / Channel regions.

### division-target-scaling — PARKED (2026-08-28)
- Parked 2026-08-28 (WIP limit, `armor-role-budget` enters - its Change 2 moved there
  wholesale). State at parking: Change 1 shipped, unverified.
- **Change 3 shipped 2026-08-28 WHILE PARKED, and the subject stayed parked only because the OPEN
  section is at the WIP limit.** It is a tester report against Change 1, so it belongs here rather
  than in a new subject. Move this back to SHIPPED-UNTESTED when a slot frees up; until then the
  three-day `UNTESTED-STALE` pressure is NOT on it, which is the one thing parking costs here.
- Scope: owner request 2026-08-28 — reduce every AI country's theoretical division target by
  75% because WA's factory counts and combat-area geometry make vanilla's target unattainable.
- Symptom, MEASURED (owner `imgui show ai_division_production`, GER): 149 active divisions,
  target 521; breakdown fronts 274 x 0.35, factories 528 x 0.45, manpower 311 x 0.30,
  threat 1.06, war factor 1.15.
- Change 1: `05_defines.lua` overrides all three `WANTED_UNITS_WEIGHT_*` inputs: fronts 0.08,
  factories 0.09, manpower 0.07. Every downstream threat/war multiplier stays unchanged.
- COUNTER-EXAMPLE against Change 1, MEASURED 2026-08-28 (owner `imgui show
  ai_division_production`, SWI): **21 active divisions, 4 wanted.** Breakdown fronts 25 x 0.08 =
  2.00, factories 40 x 0.09 = 3.60, manpower 65 x 0.07 = 4.55, threat 0.72. Per-role: militias
  current 3 / wanted 0, infantry current 13 / wanted 4, mountaineers current 5 / wanted 0.
  At vanilla's weights the same country reads fronts 8.75, factories 18.0, manpower 19.5.
  DERIVED: the 75% cut was sized on GERMANY, where active (149) sat far BELOW target (521) — a
  country building toward its ceiling. It inverts for a country whose STARTING OOB already
  exceeds the scaled target: wanted < active means the AI builds nothing at all, ever, until
  combat losses drag it under 4. Switzerland starts with 13 OOB divisions and gains 8 more from
  its own focuses (5 Sharpshooters + 3 Militia Anti-Tank) = 21, on 40 factories. This is the
  mechanism behind the owner's 2026-08-28 report that Switzerland 'can't create or recruit any
  division' (subject `swi-militia`) — the two militia bugs fixed there are real but downstream:
  with a wanted budget of 4 fully consumed by infantry, the militias role gets 0 whatever its
  template says.
  NOT ACTED ON: the three weights are the owner's explicit 75% cut, so the lever choice is his.
  Open question - a global floor (wanted never below active), a per-country
  `ai_desired_divisions_factor`, or a re-tune of the weights.

- Symptom 2, MEASURED (owner `imgui show ai_division_production`, ENG): wanted medium armor 189,
  infantry 47 and mechanized 95; the live ratio is approximately 40:10:20.
- Change 2 (owner order 2026-08-28): halve every armor `role_ratio` transfer from -20/+20 to
  -10/+10. The dependent USA-only `infantry_floor +15` block and trigger were removed with it.
  **SUPERSEDED 2026-08-28 by `armor-role-budget`**: halving kept the armour share proportional to
  the NUMBER of open tank roles, which is the bug the owner named the same day. The five per-role
  blocks no longer exist, so the armour lines below (armor impact, reachable-stack audit, and the
  ENG / USA-infantry verification rows) describe a shape that is gone - read `armor-role-budget`
  for the live armour behaviour. Everything in this subject about the three
  `WANTED_UNITS_WEIGHT_*` defines is unaffected.
- Impact: global and setup-agnostic. USA/CAN are owner-confirmed capacity-bound at their current
  full build rate; whether their lowered theoretical targets remain non-binding is ASSUMED until
  the live window is checked. Existing training-queue cancellation/decommission behaviour is an
  engine boundary and is not claimed.
- Armor impact, MEASURED (composition + template triggers): every country reaching an armor role
  keeps that role at a positive weight of 10 per active block in historical and ahistorical games.
  Regression risk, ASSUMED: GER/SOV/ENG/USA may field too few armored formations for spearheads;
  compare their wanted and current armor counts in the next campaign.
- Reachable-stack audit, DERIVED from the composition and template gates: light and transition are
  mutually exclusive; motorized is a fallback when armor/mechanized are absent; exactly one of
  marines/mountaineers costs 10. The deepest non-USA stack is `100 -40 armor -20 mechanized -10
  special = 30`; USA is `100 -30 armor -30 expeditionary mechanized -10 special = 30`.
- Historical constraint from commit `3da0be383`: "GER/SOV composition was healthy and is
  deliberately left byte-identical." `mine covers it because` the new owner order deliberately
  retunes every armor role after a live disproportionate wanted value; both countries retain each
  armed armor role at 10 and are explicit regression controls below.
- Owner objection: "USA et CAN construisent déjà à pleine capacité, et la cap souhaitée est
  irréalisable avec l'équilibrage du mod". `mine covers it because` the change lowers theoretical
  demand without lowering build throughput; the USA/CAN controls explicitly fail the change if
  the quartered target becomes their binding constraint.
- Verification: after a full restart, the same GER save shows the lower `Nr Wanted Divisions`;
  USA and CAN show `Current + Total Being Built` below `Nr Wanted Divisions` while continuing to
  build at their pre-change full rate; the same ENG state shows wanted medium armor near 95 while
  wanted mechanized stays near 95; USA infantry stays positive near 30% on its deepest stack; GER
  and SOV retain non-zero wanted armor.
- Symptom 3, MEASURED (tester report 2026-08-28, playthrough): in the early game up to mid-1940,
  GER and ITA need about 30% more divisions than the quartered target gives them (owner corrected
  the figure from 50% to 30% the same day, before any of it was tested). This is the first
  feedback on Change 1 and it does not contradict it - the GER reading that motivated the quartering
  was 1943-shaped (149 active against a target of 521), and the same weights leave the two countries
  that must be ARMED BEFORE the war they start too small in 1936-40.
- Change 3 (owner order 2026-08-28, from the tester report): +30% theoretical division target for
  the two European Axis majors until 1940.7.1.
  - New archetype `WA_AI_CONFIG_MILITARY_is_axis_european_major` (GER, ITA) in `WA_AI_CONFIG.txt` -
    the tags live there and nowhere else. Deliberately NOT `WA_AI_MILITARY_is_axis_member` +
    `is_major`: Italy is not an Axis faction member for most of this window, so a faction-derived
    gate would silently miss half the request. Kept separate from
    `WA_AI_CONFIG_MILITARY_is_axis_continental_core`, which also carries ROM/HUN/SLO - minors that
    must not receive a major's army target.
  - Gate `WA_AI_PRODUCTION_early_war_army_target_boost` (archetype + `date < 1940.7.1`) in
    `common/scripted_triggers/WA_AI_PRODUCTION_army_composition.txt`; payload
    `WA_AI_PRODUCTION_DEFAULT_early_war_army_target_boost`,
    `ai_strategy = { type = ai_wanted_divisions_factor value = 30 }`.
  - The window closes at mid-1940 because after the fall of France the war itself drives the target
    (the threat and war factors multiply it) and a flat boost would compound with them.
  - Stacks with `WA_AI_PRODUCTION_DEFAULT_army_expansion_override` for GER before 1938 - different
    strategy types, intended: that block forces BUILDING, this one raises what the AI thinks it needs.
  - **ASSUMED, and this is the weak point of the change**: `ai_wanted_divisions_factor` is base
    100 + value like every other `*_factor` strategy, so 30 reads as x1.3. DERIVED from vanilla
    `USA_90_division_gamble` (-30 for a deliberately small army) and
    `CHI_stop_disbanding_your_army_during_war` (1000). The install documents this type by NAME only
    (`common/ai_strategy/documentation.info`, strategy list); vanilla `SOV_cant_stop_wont_stop` uses
    `0.15` with a "FEED THE MEATGRINDER" comment, which under this reading does nothing and is most
    likely a vanilla authoring slip. The DIRECTION is safe, the MAGNITUDE is not.
  - REVERTED by the owner 2026-08-29 (`b6271ad9d`), RE-APPLIED 2026-08-29 by owner order, byte-for-byte.
    It now stacks on a higher global base than it was sized against: `WANTED_UNITS_WEIGHT_FRONTS_WANT`
    went 0.08 -> 0.09 -> 0.10 and `_FACTORIES` 0.09 -> 0.11 after the revert (`2cbc706f9` and the
    commit before it), so GER's pre-war target moves from the 84 the owner measured to about 109.
    DERIVED against the measured WA division size (18 520 men, weighted): 84 divisions = 1.56M men,
    109 = 2.02M, against 103 divisions / 1.91M for the historical September 1939 army. The x1.3
    magnitude is still ASSUMED and still the thing the console must confirm.
- Verification of Change 3 (owner console; no harness - 15 lines, no scripted effect touched): on a
  1938-39 save, `imgui show ai_division_production` on GER and on ITA shows `Nr Wanted Divisions`
  about 1.3x what the testers reported, with the same `breakdown [nr wanted]` inputs; a 1941 save
  shows the boost gone; a control major outside the archetype (SOV or ENG) is unchanged on both
  dates. If GER moves by something other than ~50%, the ASSUMED magnitude is what is wrong - retune
  the one literal, do not add a second lever. `GER moves by ~30%` is the pass condition.
- Closed when: the GER target, ENG armor ratio, USA infantry residual, GER/SOV armor controls and
  both USA/CAN non-binding controls pass once in the live window, and the Change 3 verification
  passes on GER, ITA and one control.


### theorist-hiring — PARKED (2026-08-28)
- **Campaign `73c03fd3` scored 2026-09-23** (cloud, build through `cddb2f605d`, normal = historical difficulty DERIVED): (i) MET GER/ENG/SOV hold an army theorist; (ii) MET 7 besides ARG by 1940.1; (iii) NOT MET: army XP never above 50 through 1941.1 in 60 saves (ARG max 37.1, MEX 42.6; MEX no theorist until 1942.1) (MEASURED).
- Parked 2026-08-28 (net removed on owner ruling, nothing actionable until the next scored
  campaign; same waiting-state logic as templates-admission). Reopen when it lands.
- Scope: owner order 2026-08-27/28, REDUCED 2026-08-28: the scripted safety net (force-hire an
  army theorist for the engine's non-hirer class) was shipped `a5ade407a` then REMOVED the same
  day on owner ruling — the `recruit-loop` fix unlocked ARG's advisor hiring, so the advisor-less
  class was downstream of the CP/orphan loop, not an engine-desire mystery (the earlier
  decorrelation held only on 0767987f's pre-fix saves). What remains under this slug is the slot
  revival, commit `6ee54b596`: 257 dead `slot = theorist` advisors converted to
  army/navy/air_theorist (majors included: GER 2, ENG 3, JAP 3, SOV 2, USA 2 — why GER/ENG/SOV
  had no army theorist), role-strip helpers extended, AUS theorist-cost variable wired, 16
  commented ex-scientist blocks deleted.
- Verification (campaign probes only — characters-file change, no WA_AI harness system): next
  scored run, (i) GER/ENG/SOV have an army_theorist hired (appointed_advisors scan,
  wa-savegame-analysis session 2026-08-28); (ii) ARG and >= 5 more of the former non-hirer class
  (VEN, COL, ECU, PAR, CUB, PAN, NIC, IRE...) hire an army_theorist by 1940.1 — this doubles as
  the confirmation probe for the recruit-loop unlock; (iii) MEX/ARG army XP > 50 by 1941
  (theorist trickle feeding template upgrades).
- Closed when: probes (i)-(iii) pass on one scored campaign.

## CLOSED (last 10, then pruned — git is the archive)

| Date | Subject | Note |
| --- | --- | --- |
| 2026-12-11 | `ai-airbase-double` | REMOVED on owner order 2026-12-11: Paradox fixed the foreign-airbase double-counting bug in HOI4 `1.20.2.0` (MEASURED in `hoi4.exe` `FUN_141362b40`: adds own stationed and incoming wings back to foreign-base free room). Deleted all 10 `WA_AI_AIRBASE_*` / `WA_TEST_airbase_double` / doc files, reverted `00_buildings.txt` `air_base` `state_max` 40 -> 20, removed `WA_AI_CONFIG_AIRBASE_is_doubling_country`, restored direct `building_level@air_base` reads across PC/scoring (keeping `cost_air_base_per_level`), removed `airbase_state_max` from registry. Fresh saves only (pre-removal saves carrying shadow levels/techs not migrated unless stripped beforehand with `wa_test_airbase_double.9`). |
| 2026-09-23 | `ai-equipment-naming` | ai_equipment keys follow `<OWNER>_<role_slug>` / exact `target_variant.type`; the AI still designs and fields its tanks. Criterion MET on campaign `73c03fd3`: GER Panzer IV C (42 fielded 1940.6) and Panzer III H (217) match their designs module for module, 9 more III/IV variants incl. `__wa` twins. Closed on owner order 2026-09-23. |
| 2026-09-23 | `armor-grade-designs` | AI tank designs carry the steel grade and the armour plate. Criterion MET on campaign `73c03fd3`: grade + plate on design-matching variants of 10 of 11 trees (GER 82, POL 21, ITA 20 ...). Open residue: SOV "SU 122" (id 6188) lacks its designed plate. Closed on owner order 2026-09-23. |
| 2026-09-23 | `ammo-slot-designs` | AI tank designs write the ammunition module. Criterion MET on campaign `73c03fd3`: StuG III A, SU 76 `__cc`, 40TP, Chi-He, Cruiser Mk II carry their written module; 0 of 1 041 variants lack ammo. Boot DERIVED from the 2026-09-12 owner boot + 111 saves. New defect, unowned: the GER Bison design writes a medium-artillery ammo on a large-artillery slot, all 16 Bison variants run off-design. Closed on owner order 2026-09-23. |
| 2026-09-23 | `mot-field-hospital` | GER infantry and mountaineers take the motorised field hospital past 300 MIL. Criterion MET on campaign `73c03fd3`: flag 1939.12.1 at 327 MIL, 1104/2102 from 1940.2, 129 vs 35 motorised/horse hospitals at 1943.1, ITA/JAP control unchanged. Closed on owner order 2026-09-23. |
| 2026-09-23 | `techtree-capability` | Tech-tree ownership reads the folder `available` (tag OR tree flag), never a tag list. Leg (b) MET on campaign `73c03fd3`: BUL adopts the German tree 1941.1.13 and researches 5 German-tree techs at 1943.1; leg (a) on the 2026-09-09 owner boot + intact templates in the first save. Closed on owner order 2026-09-23. |
| 2026-09-23 | `mech-window` | SUPERSEDED by owner commit `4c4d63ae25` (2026-09-18: GER window `date > 1938.1.1`, manpower term commented out). The new rule works on campaign `73c03fd3`: `mechanization_earned` 1938.2.1, 5100 -> 5123 by 1938.6, mechanized line 8 factories from 1938.4. Residue: the comment at `WA_AI_CONFIG.txt:518-527` still describes the old 1.6 M / 1940.1 rule. Closed as superseded on owner order 2026-09-23. |
| 2026-09-23 | `modern-chassis-tier` | SUPERSEDED: `320c697a19` deleted the +500 twin, the mirror generator and the tier offset; the generated modern family and the tier ladder (`cddb2f605d`) replace them. The surviving pieces (latch `modern_chassis_earned`, research gate, component seed) now belong to `modern-switch-amorce`. campaign `73c03fd3`: GER medium divisions on `modern_armor` from 1943.7. Retired into `modern-switch-amorce` on owner order 2026-09-23. |
| 2026-09-23 | `templates-admission` | Every country with >= 10 divisions is admitted to a WA infantry template without losing divisions. campaign `73c03fd3`: (i) 27/27 at 1942.1, (ii) RAJ 49/55 on template E, (iii) division counts flat across admissions; the TUR/SWE template churn within 3 months ruled harmless by the owner 2026-09-23. Closed. |
| 2026-09-23 | `eng-reserve-partner` | ENG's reserve bank drains into the field and the army grows. campaign `73c03fd3`: (i) bank 30 -> 0 at 1941.1-2, 29 -> 59 divisions; (iii) 64 divisions at 1942.6 vs 51; (ii) fill 0.887 -> 0.554 then 0.94 by 1941.12 - owner no-fix ruling 2026-09-23 (the 0.85 bar predates reserve divisions spawning at 0.1 equipment). Closed. |
| 2026-09-23 | `heavy-in-support` | GER mounts heavy tanks as a divisional company in its medium divisions instead of fielding heavy divisions. Campaign `73c03fd3`: Tiger chassis 1942.2.28, 0 templates with `heavy_armor_battalion_line` at 1943.1/1943.9/1944.6, 32 deployed medium divisions with `heavy_armor_battalion_divisional` at 1944.6, `wa_ai_armor_budget_heavy` = 0 every save. Harness waived by owner 2026-09-23 (the campaign measured the behaviour the harness guards). Closed on owner order 2026-09-23. |
