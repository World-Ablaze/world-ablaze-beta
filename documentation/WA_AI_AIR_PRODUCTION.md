# WA_AI air production — lines, budget, tech registry

Owning subject: `WORK.md` `[air-budget]`. Console harness: `event wa_airb.4 <TAG>`
(`common/scripted_effects/WA_TEST_air_budget.txt`, recipe in `events/wa_test_air_budget.txt`).

## 1. The model in one paragraph

The engine gives a land air TYPE the share `unit_ratio(type) / Σ unit_ratio(land types)` of the
planes it wants (`common/ai_strategy/documentation.info`, UNIT RATIOS / AIR — pure weights, no
base 100; carrier planes are a separate pool). WA therefore emits one integer WEIGHT per type
while the type has an open production LINE and retires it when it has none; the engine
normalises over the open set, so "fighter + cas = 60/40" and "fighter + cas + strategic =
43/29/29" are the same table with one more type open. A FIGHTER FLOOR raises the fighter weight
when the table alone would put fighters under 40 % of the pool.

## 2. Vocabulary

| Term | Meaning | Where |
| --- | --- | --- |
| **Type** | The engine role that receives a `unit_ratio`: `fighter`, `cas`, `tactical_bomber`, `strategic_bomber`, `naval_bomber`, `heavy_fighter`; carrier pool `cv_fighter`, `cv_cas`, `cv_naval_bomber`; support `scout_plane`, `air_transport` (min-factory lines, no weight). | DECLARATION |
| **Archetype** | An airframe inside a type. fighter = {small_fighter, small_fighter_multirole, small_fighter_interceptor}; tactical = {fast_bomber, medium_bomber (strike), medium_heavy_bomber (tactical)}; heavy_fighter = {medium_fighter, medium_fighter_multirole (attacker)}; strategic = {large, large_heavy}. | `common/units/equipment/plane_airframes.txt` (`allowed_types`) |
| **Line** | One `ai_strategy` block per archetype-and-mode, enabled by `WA_AI_PRODUCTION_should_keep_<line>_line` = that line is open OR maintained. | `common/ai_strategy/WA_AI_PRODUCTION_DEFAULT_air.txt` |
| **Line state** | OPEN (want holds, park below cap) / MAINTAINED (want holds, park at cap) / CLOSED (want false). `should_open_*` is the first, `should_maintain_*` the second, `should_keep_*` their union. | `common/scripted_triggers/WA_AI_PRODUCTION_air.txt` section MAINTENANCE |
| **Maintenance floor** | The `equipment_production_min_factories` a role keeps while its park sits at its cap: 2 factories, 5 above the large industry band. It is what still modernises a saturated park - at zero factories nothing ever replaces the airframes it has. | `WA_AI_PRODUCTION_DEFAULT_air.txt`, maintenance-floor blocks |
| **Weight** | `constant:wa_ai_production.air_budget.weight_<type>`; share = weight / Σ open weights. | `common/script_constants/wa_ai_production.txt` |
| **Book** | `WA_AI_AIR_BUDGET_<type>`, the value currently applied to the role id (country variable, save-visible). | `common/scripted_effects/WA_AI_PRODUCTION_air_budget.txt` |
| **Purge book** | `WA_AI_PRODUCTION_AIR_open_<archetype>` country flag: the line funded this archetype at the last pulse. Its open→closed edge fires the archetype's `AI_purge_*` flag (1 day), which `can_be_produced` reads. That edge fires ONCE and is **not on its own sufficient to cancel a running line**: MEASURED on campaign `2ee8a4ba`, SOV's five `small_naval_bomber_airframe` lines survived the edge and kept 287 → 3 factories over five months, their efficiency climbing monotonically 17 % → 110 % (never cancelled and re-added), while the archetypes that also carry a `_CANCEL` block were deleted from the save within one month of the same edge (USA fighters 1943.12→1944.1, ENG fighters 1944.5→1944.6, reopening at efficiency 9.00 = engine base). Treat the purge as the *ban on a new line* and the `_CANCEL` block as the *continuous denial*; an archetype with only the first keeps building. | `common/scripted_effects/WA_production_strategy_effects.txt` (`WA_aircraft_production_strategies`) |

## 3. Layers

| Layer | File | Content |
| --- | --- | --- |
| DECLARATION | `common/scripted_triggers/WA_AI_CONFIG.txt` § AIRFORCE | who uses which archetype / cap ladder (tags live here only) |
| DECLARATION | `common/script_constants/wa_ai_production.txt` `air` + `air_budget` | park caps, their `_reopen` bars (90 %), the weights, the fighter floor |
| DECLARATION | `tools/air_tech_registry.json` | per line, per tech tree, the rung the AI will fund (base / ad_tech); `exclude.airframes` = models the evaluator must never adopt |
| OBSERVATION | `common/scripted_triggers/WA_AI_PRODUCTION_air_tech.txt` (**GENERATED** by `tools/gen/gen_air_tech_gates.py`) | `WA_AI_PRODUCTION_has_worthwhile_<line>`, jet vetoes |
| OBSERVATION | `common/scripted_triggers/WA_AI_PRODUCTION_air.txt` (top) | park-below-cap pairs, bomber bases lost, own air arm |
| DECISION | `common/scripted_triggers/WA_AI_PRODUCTION_air.txt` | `wants_<x>` (want without the cap), `should_build_<x>` (= wants + cap), `should_open_<line>_line` (want + industry band + exclusions), `should_maintain_<line>_line` (want + band, cap closed, no line of the role open), `should_keep_<line>_line` (their union) |
| CONSUMPTION | `common/ai_strategy/WA_AI_PRODUCTION_DEFAULT_air.txt` | one block per line: archetype factor at parity (100), category factor at parity (100), `min_factories 1`; CANCEL blocks as complements (−100 for the eight airframes changed by `competitive-ai-setup`, −1000 for earlier cancellations); the maintenance floors, one pair per role. **No land `unit_ratio` here.** |
| CONSUMPTION | `common/scripted_effects/WA_AI_PRODUCTION_air_budget.txt` | `WA_AI_AIR_BUDGET_reconcile`: open types → weights → diff vs books → `add_ai_strategy unit_ratio ±delta` (meta_effect). Monthly + on_startup. |
| CONSUMPTION | `common/scripted_effects/WA_production_strategy_effects.txt` | the ~2-day pulse: land fighter park variable, purge books |
| CONSUMPTION | `common/scripted_effects/WA_production_strategy_effects.txt` `WA_AI_PRODUCTION_update_bob_programme` | the Battle of Britain latch (`WA_bob_production_flag`), weekly - monthly under `WA_AI_performance_mode`; the programme's line closures read the flag, not the live want |
| Legacy | `common/ai_strategy/World_Ablaze_production_air_strategies.txt` | `air_factory_balance` per tag + date — the AIR SHARE of the industry, subject `air-share-windows`, out of this model |

## 4. Weights (owner ruling 2026-09-09; updated 2026-12-20)

| Type | Weight | Alone with fighter |
| --- | --- | --- |
| fighter | 60 | — |
| cas | 20 | 75 / 25 |
| tactical_bomber | 20 | 75 / 25 |
| strategic_bomber | 40 | 60 / 40 |
| naval_bomber | 10 | 86 / 14 |
| heavy_fighter | 10 | 86 / 14 |

Fighter floor 40 %: `w_fighter = max(60, others × 40 / 60)`. All six open: others 100 → fighter 67 →
40 %.

Land naval bombers (`WA_AI_PRODUCTION_wants_naval_bombers`) additionally require
`WA_AI_NAVY_is_surface_navy = yes` (`WA_AI_NAVY_triggers.txt`, owner ruling 2026-12-20): only
surface-fleet oriented navies (battleship/carrier doctrine, or non-submarine/non-no-navy with
`num_of_naval_factories > constant:wa_ai_naval.surface.min_dockyards`) open or maintain land naval
bombers. Carrier naval bombers remain governed solely by holding a carrier deck (`needs_cv_planes`).

Carrier pool (separate engine pool, sized from deck capacity, no floor): `cv_fighter` 50,
`cv_cas` 0, `cv_naval_bomber` 50 — fighters and naval bombers at parity because the cv ratio also
sets the AI's deck composition (owner ruling 2026-09-09) — each funded while the country holds a deck AND its line is open
(`WA_AI_PRODUCTION_should_fund_cv_<type>_type`). Carrier naval bombers have their own line
(`should_open_cv_naval_bomber_line`: deck, naval rung, the `naval_cap_carrier` pair) and their own purge key — the land naval line's archetype and
oceanic-enemy terms are about land-based maritime air and do not govern a deck.
A deck holder below its carrier-fighter rung therefore weighs cv_naval_bomber only (ENG before its
1937 rung); from the rung on it splits 50 / 50. The min-factory floors of `WA_AI_PRODUCTION_DEFAULT_cv_plane.txt`
(1 base per role, +2 for a fleet of ten decks and more) are gated on the same funded-type decision,
so floor, weight, CANCEL and purge share one decision. MEASURED (owner screenshot, ENG 1936): a
floor REQUESTS factories through the -1000 variant CANCEL, which is why a floor on a closed line
was a defect. A deck holder below its carrier-fighter rung builds no carrier fighters until the
rung (the `[rung-1940]` ruling: a pre-1940 model is not worth a factory) — a 1-factory deck-only
fallback was considered and not taken. **Exception, owner ruling 2026-12-21**: the British tree
opens at its 1937 rung (Sea Gladiator, `eng_cv_fighter_2` / `eng_cv_fighter_ad_tech_2`).
**The Battle of Britain programme does not close the carrier lines** (same ruling): MEASURED on
campaign `d16c65ef`, ENG carrier naval bombers (deck + land) fell from 381 (1940.6) to 295 (1941.6)
with no carrier line in any monthly save from 1940.8 to 1941.6.
Owner ruling Q8 (2026-09-09): carrier FIGHTERS follow the
deck — `should_build_cv_fighters` reads `needs_cv_planes` (holds a carrier), not the
`is_carrier_navy` archetype — so every deck holder with a worthwhile rung opens the line, gets the
weight and keeps the floors; the CANCEL and the purge follow the same decision. Carrier CAS stays
archetype-gated, and the archetype `WA_AI_CONFIG_AIRFORCE_is_carrier_strike_power` is EMPTY by
owner ruling Q9 (2026-09-09): no AI builds carrier CAS unless a nation is named there.
Pool separation (land vs carrier) is doc-sourced, ASSUMED until an `imgui` read shows the land
fighter share unmoved by the cv rows. Attacker belongs to heavy_fighter, not cas: MEASURED over every `ai_equipment` plane design,
air_attack per IC 1.91 (attacker) vs 1.90 (heavy fighter) vs 1.14 (CAS).

### 4.1 A weight is per TYPE, the engine's need is per ARCHETYPE (`[strategic-archetype-split]`, `[tactical-archetype-split]`)

`unit_ratio` sets `build_airplane` per type. The engine then gives **every** archetype of that type
the type's whole `build_airplane` as its "Need Equipment". It does not split the value between
archetypes. MEASURED: decompiled `hoi4.exe` 1.20.1.0, `FUN_141c2bd60`, listed in
`.claude/skills/wa-engine-decompile/references/known-entry-points.md`. Owner screenshot, ENG
1943.2: `large_bomber_airframe` and `large_heavy_bomber_airframe` each asked 3292, and received 97
and 78 factories. The type's `build_airplane` was 3323. The 3292 was computed one update earlier,
at 107 wanted divisions (DERIVED: 107 × 100 × 0.5 × 40/65 = 3292.3).

The budget therefore cannot share a type between multiple open archetypes. The last step of the
engine's need is `need × (100 + equipment_variant_production_factor) / 100`, and that step can.

- **Strategic bombers (`[strategic-archetype-split]`)**: `WA_AI_PRODUCTION_air_line_strategic_bomber_SPLIT`
  puts −50 on both strategic airframes while `WA_AI_PRODUCTION_should_split_strategic_bomber_need`
  holds (type funded AND each airframe has an enabling tech:
  `WA_AI_PRODUCTION_has_large_bomber_airframe_tech` / `_large_heavy_bomber_airframe_tech`,
  generated from `tools/air_tech_registry.json`). The two values sum to −100 to keep one type's worth.
- **Tactical bombers (`[tactical-archetype-split]`)**: `fast_bomber_airframe`,
  `medium_bomber_airframe` and `medium_heavy_bomber_airframe` all share `type = tactical_bomber`
  and open non-exclusively (GER/JAP open all three, SOV/ENG/USA/ITA/FRA open two — MEASURED on
  campaign `0e9c8dc7`: GER 1939–1940.8 put 56–85 MILs = 60 % of Air into the 3 tactical lines vs
  17–30 fighter MILs, repeating at 104 vs 39 MILs in 1944.9). Mirroring `[strategic-archetype-split]`,
  three generated enabling-tech gates (`WA_AI_PRODUCTION_has_{fast,medium,medium_heavy}_bomber_airframe_tech`,
  from `tools/air_tech_registry.json`) guard `wants_{fast,strike,tactical}_bombers` so an adopted
  tree missing one airframe never opens or splits it, and the two shared veto gates
  (`WA_AI_PRODUCTION_should_hold_prewar_heavy_bombers` for `ENG_bomber_harris_on_vacation`, and
  `WA_AI_PRODUCTION_should_veto_allied_air` for `ENG_allies_we_dont_want_your_planes`) exclude
  vetoed lines from opening, maintenance and splitting alike. Two mutually-exclusive blocks —
  `WA_AI_PRODUCTION_air_line_tactical_bomber_SPLIT_2` (−50 on all three) and `_SPLIT_3` (−67 on all
  three) — enabled by `WA_AI_PRODUCTION_should_split_tactical_bomber_need_2` / `_3` (exact count of
  open tactical lines = 2 or 3) bring 2 or 3 open lines back to one role's worth (100 % / 99 %).
  Closed or vetoed siblings already carry −1000 from their `_CANCEL` blocks. Romania's
  `rom_tactical_bomber_1` (non-BBA, unlocks `rom_strike_bomber_equipment_1` = `medium_bomber_airframe`)
  and `rom_strike_bomber_ad_tech_1` (BBA) both live under `has_worthwhile_strike_bomber` so its
  research branch and per-archetype floor target the real airframe.

A veto must name every archetype of the type. `ENG_allies_we_dont_want_your_planes`
(`World_Ablaze_production_air_strategies.txt`) now names both strategic airframes and all three
tactical airframes (`medium_heavy_bomber_airframe`, `medium_bomber_airframe`,
`fast_bomber_airframe`). With a split stacked on top, each stands at ≤ −150 (negative need), so
none is produced.

The remaining multi-archetype roles (`fighter` when `small_fighter` + `small_fighter_multirole`
open together, and `heavy_fighter` whose two lines are mutually exclusive) are intentionally
deferred and carry no split.

## 5. Closing a line

Two closures. **Hard** (archetype not allowed, tech not worthwhile, Battle of Britain programme -
every non-fighter LAND line the defender can reach, attacker and strike bomber included -
bomber bases lost, own-air-arm test): the purge book bans a new line, and the archetype's `_CANCEL`
block is what actually ends the running one (see the Purge book row in §2 for the measurement). **Cap** (park at its
cap): the line is not closed at all, it is MAINTAINED. It loses its `unit_ratio` weight and its
category factor, keeps its archetype factor and takes a floor of 2 factories (5 above the large
industry band), and fires NO purge. The park therefore keeps modernising instead of flying to the
end of the campaign the airframe it had when it hit the bar, and the engine's production line
survives, so the ramp after a reopening starts from the efficiency it had rather than from the
engine base (MEASURED 9.00 on the USA 1943.12 and ENG 1944.5 reopenings). The `_reopen` bar (90 %)
still governs when the WEIGHT comes back, read through the purge book - a Schmitt pair, so a mature
park at its cap does not flip the weight on every pulse. No book yet (fresh 1936, a save from a
build before this system, a human-to-AI switch): the trigger reads the reopen bar, so a park already
in [90 %, cap) is maintained until attrition takes it under 90 %; the pair reaches its fixed point
on the first pulse. This answers the phase-0b question the earlier text left open (should a cap
closure skip the purge): it does, and it keeps a floor as well.

The three states are kept disjoint inside one engine role by two rules, both in the MAINTENANCE
section of `WA_AI_PRODUCTION_air.txt`: a line is maintained only while `should_fund_<type>_type` is
false (no line of its role is open), and inside the maintained set the open set's exclusion order is
repeated on `should_maintain_*`. Consequence: a type at its cap while a sibling of its role is open is
neither open nor maintained, so its `_CANCEL` is armed (`small_fighter`, `multirole`, `interceptor`
alike); it reopens under 90 % of the cap. Industry bar (owner ruling 2026-12-22): CAS, heavy fighter,
transport (> 49 MIL) and interceptor (> 20 MIL) are not cancelled when the country wants the type and
only the bar shuts the line (`should_cancel_<line>_line`); no factory is reserved either. Section G of the console harness measures both
(`maintenance-disjoint` in the verdict line). Three deliberate deviations from the 2 / 5 pair:
- **tactical_bomber (`[tactical-archetype-split]`)**: uses per-archetype floors
  (`equipment_production_min_factories_archetype`: 1 on each kept line + 1 on each maintained line
  = **2 per maintained airframe**, so 2 / 4 / 6 total across 1 / 2 / 3 lines). The old category
  floor (`id = tactical_bomber`) summed across all three lines and applied 7 to each airframe
  (MEASURED on `0e9c8dc7`: 7+7+7 = 21 MILs on GER for 42 months, 6+6 = 12 on SOV, plus 2 MILs
  leaking through −1000 CANCEL onto closed `medium_bomber_airframe` in 1938.6). Remaining
  multi-archetype category floors (`strategic_bomber`, `fighter`, `cas`, `heavy_fighter`) are
  explicitly deferred.
- **interceptor-only fighters**: the interceptor block has never carried a `min_factories` of its
  own, so that country floors at 1 / 4 instead of 2 / 5.
- **scout_plane**: floors at **1 / 3** instead of 2 / 5 (owner ruling 2026-12-21): no base
  maintenance block (`WA_AI_PRODUCTION_air_line_scout_plane` supplies 1 MIL; `WA_TEST_air_budget`
  `scout=1` still reflects `should_maintain_scout_type = yes`), and `_scout_large` adds +2 above
  `tier_large_mils` for 3 total. Twin support role `air_transport` was checked and intentionally
  left at 2 / 5.

The carrier roles have no maintenance floor of their own: their volume lever is the deck-derived
ladder of `WA_AI_PRODUCTION_DEFAULT_cv_plane.txt` behind the saturation brake, and a second
cap-driven floor on top of it is the very thing that brake exists to remove. What changed for them
is that the ladder now survives a cap closure (`should_keep_cv_*_type`).

## 6. Cadence and bounds

| t | Event | Line block | Purge book | Budget book |
| --- | --- | --- | --- | --- |
| t0 | decision flips (tech, cap, war) | same day (engine cadence, ASSUMED daily) | — | — |
| t1 | next pulse (MTTH 2 d; 7 d in performance mode) | — | edge: purge fires once | — |
| t2 | next monthly pulse | — | — | weight emitted / retired |

The Battle of Britain programme has one more step in front: the park (written by the pulse) crosses
its bar at t0, the latch flips at the next on_weekly (≤ 7 d; on_monthly ≤ 31 d in performance mode)
and only then do the lines flip; purge at the next pulse after that, weights at the next monthly
reconcile (in performance mode the same on_monthly, right after the latch). DERIVED worst case
t0→purge: 7 d + one pulse (MTTH 2 d); performance mode 31 d + one pulse (7 d lockout + MTTH 2 d).

Worst case: a line cancelled up to one pulse late, never early; a new type weighs 0 for up to one
month (its `min_factories 1` keeps it alive).

**Entry accumulation.** One `unit_ratio` entry per type per change, at most one change per type
per monthly pulse: DERIVED hard bound 6 entries / month / country, 648 over a 108-month campaign
if every type flipped every month; the armour budget runs the same profile. A Battle of Britain flip
retires or re-emits every non-fighter LAND weight at once, attacker and strike included. The 17 park caps and
the Battle of Britain bar are Schmitt pairs (close at the cap, reopen at 90 %), so a park sitting
at its cap cannot re-emit. Three inputs are NOT paired and can oscillate — each is a decision, not
a park, so the pair would hide a real change:

| Input | Flips when | Purge (2-day pulse) | Budget (monthly) |
| --- | --- | --- | --- |
| `has_no_major_air_patron` | a major joins / leaves the alliance, `is_major` rank crosses | the patron-gated lines (cas, attacker, bombers) cancel on each close | ≤ 5 entries per flip pair |
| `num_of_military_factories > tier_*` band | bombing / conquest moves the count across 29 / 49 | same lines | same |
| jet-tech vetoes | once per campaign (monotone) | fast + strike cancel once | 1 entry |

Walk for the patron flip at the real cadences: t0 a major leaves → the bomber decisions read
closed the same day (engine cadence); t1 next pulse (~2 d) → purge books clear, running bomber
lines cancelled; t2 next monthly pulse → bomber weights retired (≤ 5 entries); t3 the major
returns → decisions open the same day, lines restart at the engine's pace; t4 next monthly pulse
→ weights re-emitted (≤ 5 entries). A country whose alliance changes every month is the
pathological case (10 entries / month); nothing in the mod produces it. **Save fingerprint**: a
country carrying hundreds of persistent `unit_ratio` entries has a flapping decision — read its
`WA_AI_PRODUCTION_AIR_open_*` flags across consecutive saves to find which line.

## 7. Retuning

- A weight or the fighter floor: `common/script_constants/wa_ai_production.txt` `air_budget` (the
  carrier min-factory floors are `ai_strategy` literals in `WA_AI_PRODUCTION_DEFAULT_cv_plane.txt`) — full restart,
  the reconcile diffs against stored books.
- A cap: `air` group, cap and `_reopen` together.
- The maintenance floor (2 / 5): the `ai_strategy` literals of the maintenance-floor blocks at the
  end of `WA_AI_PRODUCTION_DEFAULT_air.txt`; the industry band that picks between them is
  `WA_AI_PRODUCTION_should_deepen_<type>_maintenance`. A role that must never be maintained loses
  its `should_maintain_<line>_line`, not its floor.
- A tech rung or an excluded model: `tools/air_tech_registry.json`, then
  `python tools/gen/gen_air_tech_gates.py` (`--check` in CI; `TREE-GAP` WARN = a tree deliberately
  barred from a line).
- Who builds what: `WA_AI_CONFIG_AIRFORCE_*` in `WA_AI_CONFIG.txt`.
- Never: a `unit_ratio` literal in the DEFAULT air file, a tag outside CONFIG, a hand edit of the
  generated trigger file.
