# AI air-base doubling (`[ai-airbase-double]`) — a TEMPORARY engine workaround

> **This system exists only because of a bug in the HOI4 engine. When Paradox fixes it, remove
> the whole system with the checklist in §5 and put everything back as it was.**

## 1. Why it exists — the engine bug

Investigated in the thread *"HOI4 AI Idle US Air Squadrons"* (2026-12-05), from the decompiled
`hoi4.exe 1.20.1.0` and a series of 7 savegames (January 1944):

| Fact | Label |
| --- | --- |
| On an air base its own country controls, the air AI starts from the full capacity. | **MEASURED** (decompiled engine) |
| On an air base it does NOT control (an ally's base), the free room is `capacity − every plane stationed − every plane incoming`, **its own wings included**. | **MEASURED** (decompiled engine) |
| The next day's "can this wing stay" check then subtracts the wing's size from that room **a second time**. | **MEASURED** (decompiled engine) |
| So a guest air force holds at most about **half** of the free room, `(C − O) / 2`; a wing above it is sent on day 1 and cancelled or re-based on day 2. | **DERIVED** |
| In the saves: 35 % of guest wings above half the free room left the base within 24 h, against 7 % below it and 0 % on their own bases. | **MEASURED** (7 saves) |
| WA already sets `NDefines.NBuildings.AIRBASE_CAPACITY_MULT = 100` (vanilla 200), so a level holds half the vanilla planes before the bug halves it again. | **MEASURED** (`common/defines/05_defines.lua:174`) |

The Allied guests (the USA and the Commonwealth in Britain, everyone in North Africa) are the ones
hit: idle squadrons at home and endless re-basing.

No engine modifier raises air-base capacity for the AI alone (**MEASURED**: none in
`documentation/modifiers_documentation.md` of the install); the only AI-only lever is to add
air-base **levels**.

**Rejected alternative:** `AIRBASE_CAPACITY_MULT` back to 200. It is global, so it doubles every
player's bases too, and the owner ruled that players must not be affected; it would also undo
WA's deliberate halving. Shadow levels give the same capacity to AI Allied bases only.

## 2. What it does

In the doubled areas (`WA_AI_AIRBASE_is_doubling_area`: Great Britain, Malta, Tunisia, Libya,
Algeria), **while an AI Allied country controls the state** (`WA_AI_AIRBASE_should_double_state`:
controller `is_ai = yes` and `WA_AI_CONFIG_AIRBASE_is_doubling_country` = ENG, USA or a member of
their faction), every **real** air-base level is matched by one free **shadow** level. Raising the
capacity `C → 2C` lifts the guests' stable ceiling from `(C − O) / 2` to `C − O / 2` (**DERIVED**,
same source). It does not remove the bug: above the new ceiling the re-basing goes on.

| Part | Where | What |
| --- | --- | --- |
| Bookkeeping | state variables `WA_AI_AIRBASE_shadow_levels`, `WA_AI_AIRBASE_real_level` | real = `building_level@air_base − shadow` |
| Reconcile | `WA_AI_AIRBASE_reconcile_state` | shadow target = min(real, 40 − real, 2 × tech cap − real); shadow levels only grow while the state qualifies; a state that stops qualifying is stripped |
| Daily sweep | `WA_AI_AIRBASE_daily_tick`, `on_daily` | one global pass per day, claimed by a timed global flag |
| Capture | `on_state_control_changed` | reconciles the state at once: a player or a non-Allied captor gets the real levels only (exactly the counted shadow levels are removed, never "half the level") |
| PC completion | `WA_AI_CONSTRUCTION_PRIORITY_core.txt`, `_build_type = 2` | a level priority construction finishes is doubled the same day |
| Tech cap | `common/technologies/WA_AI_airbase_shadow.txt` | shadow levels count against the tech cap (**ASSUMED**), so a hidden tech gives 2× the real air-base tech (8/16/24/32 for 4/8/12/16); granted to an AI Allied controller by every reconcile, never to a player. **Permanent**: `set_technology = 0` removes nothing (harness runs 2-3), so the system never tries to take it back (owner ruling 2026-12-06) |
| State cap | `common/buildings/00_buildings.txt` `state_max` 20 → 40 | room for real + shadow. Players are capped by tech at 16, so they never see it |
| Cost | dynamic modifier `WA_AI_AIRBASE_cost_compensation` (`state_production_speed_air_base_factor`) | the engine prices the next level on the total level (**ASSUMED**); the bonus `(1 + F) × (cost(total) / cost(real) − 1)` cancels the surcharge, F = the controller's air-base and all-buildings speed factors plus the state's all-buildings factor (`modifier@`), 0 when `1 + F ≤ 0` — a flat bonus would cancel ENG's start spirit (−100 % air-base speed) in doubled states only. F skips `state_production_speed_air_base_factor`: the bonus itself lives there, and reading it back would make the bonus feed on itself; the only other writer in these areas is the wasteland state category (−5, `273` Libyan Desert, `514` Algerian Desert), which blocks the build either way (**MEASURED** grep of `common/`) |
| Priority construction | every PC read of an air-base level | reads the REAL level (`WA_AI_AIRBASE_get_real_level`, `WA_AI_AIRBASE_is_real_level_below/_equal`); PC plans as if the system did not exist |

Only noticeable by a player: AI Allied air bases in those areas show twice the level, with a
construction-speed modifier on the state. A player who builds in such an AI-controlled state
(air bases are `allied_build`) gets the doubling and the speed bonus there too — accepted.

### Timing at the real cadences

| Event | t0 | t1 | t2 | Label |
| --- | --- | --- | --- | --- |
| Engine (not PC) finishes a real level in a doubled state | level +1, shadow unchanged, `real_level` var 1 low | next daily sweep (day +1, or day +2 if a `days = 1` global flag survives to the next day's first pulse): shadow +1, var exact | — | **DERIVED**; flag expiry timing **ASSUMED** |
| PC finishes a real level | level +1 and the same effect reconciles: shadow +1, var exact | — | — | **DERIVED** |
| An eligible country loses its last doubled state | capture on_action strips the state at once | — | it keeps the 2× tech for good (owner-accepted) | **DERIVED** |
| A speed factor changes (spirit step, law, focus) | engine applies it at once; the bonus still scaled on the old F | next daily sweep: bonus rescaled on the new F | — | **DERIVED**: at most one day of a bonus off by `ΔF × (cost(total)/cost(real) − 1)`, no feedback (F never reads the bonus) |
| Bombing damages a doubled base | if `building_level` drops (**ASSUMED**, harness test 5): real reads low, clamped at 0; PC may see room for a project | sweep: shadow unchanged (shadow only grows), var low | repair: real back, var exact on the next sweep | **DERIVED** |

### Known residuals

| Residual | Label |
| --- | --- |
| Covers only Allied guests in the listed areas. Axis guests (e.g. the Luftwaffe in Italy) and Comintern guests hit the same engine bug with no workaround — owner scope decision 2026-12-06, widen `WA_AI_CONFIG_AIRBASE_is_doubling_country` / `WA_AI_AIRBASE_is_doubling_area` to extend. | **DERIVED** |
| The ceiling gain `(C − O)/2 → C − O/2` is stated in planes; the engine checks nominal wing sizes (100 / 200 / 300 in WA), so a large wing still needs a large free block. | **DERIVED** |
| `WA_AI_airbase_priority` (`WA_AI_CONSTRUCTION_triggers.txt`) still tests the total `air_base < 4`; reachable only when the SOV builds in a doubled state next to a German-held one. | **DERIVED** from the trigger |
| The hidden tech is country-wide and permanent: an Allied AI country that once controlled a doubled state can build any of its states to 2× its tech, for the rest of the game, even after it loses the areas (owner-accepted 2026-12-06, twice). | **DERIVED** |
| `WA_AI_AIRBASE_real_level` can lag an engine-built level by one day (daily sweep). | **DERIVED** |
| The compensation is exact only if the engine ADDS country and state speed factors (**ASSUMED**: unproven, since at the 1936 start ENG's 1 + F ≤ 0 makes the bonus 0; check once ENG's spirit is gone), a state air-base factor other than the wasteland one is absent, and F changes no faster than the daily reconcile. | **DERIVED** |
| F is read on the CONTROLLER. An ally building in the state through the engine queue builds at its own country factors (**ASSUMED**), so its compensation is off by the difference. Priority construction is not affected: it accumulates its own progress on the real-level price and finishes with `instant_build`. | **DERIVED** |
| The real tech caps 4/8/12/16 (`WA_AI_AIRBASE_get_real_tech_cap`) and the hidden techs 8/16/24/32 copy the `enable_building` levels of `common/technologies/industry.txt` by hand; no checker holds them equal. Re-check both if the air-base techs change. | **MEASURED** (all 8 match on 2026-12-06) |
| `free_building_slots` (PC's slot gate) counts total levels against the CONTROLLER's cap: the USA, own cap 4, gets a free slot on Cornwall at total 4 (harness run 2, test 6), so a guest PC build is not stopped at half its tech. | **DERIVED** |
| `set_technology = { tech = 0 }` removes nothing: `has_tech` stays true (harness run 2) and the 2× cap stays (run 3, test `.7`: Essex free slot at total 4 = real cap 4, control Derna none; the same Essex row before any grant, run 5: none). A country that once hosted a doubled state keeps its 2× cap for good. | **MEASURED** |

## 3. Assumptions the harness must settle (owner console run)

Run from a freshly started game (never after `reload` / `reloadfile`, which poisons country
triggers); every test prints a scope line that must read `1 1 1 1 0`, or the run measures nothing.

| # | Assumption | Test |
| --- | --- | --- |
| 1 | `building_level@air_base` reads a level added by `instant_build` within the same effect (the counter relies on it) | `event wa_test_airbase_double.2` |
| 2 | The tech cap counts total levels, and `enable_building` levels take the MAX, not the sum | `.2` (no "engine refused" line) and `.3` |
| 3 | `instant_build` obeys or ignores the tech cap; `set_technology = { tech = 0 }` really removes the hidden tech | `.3` — settled: ignores; does not remove (**MEASURED** run 1-2) |
| 4 | The strip removes exactly the shadow levels | `.4` |
| 7 | Whose tech cap `free_building_slots` uses when the builder is not the controller | `.6`, fired once as the controller and once as an ally (`event wa_test_airbase_double.6 USA`) |
| 6 | `building_level@air_base` counts damaged levels (or not); shadow levels survive a reconcile under damage | `.5` |
| 8 | The 2× cap is gone after `set_technology = 0`, even though `has_tech` stays true | settled: it stays (**MEASURED** `.7`, runs 3 and 5). `.7` is now a probe of the permanent cap: Essex free-slot 1 once granted, 0 before |
| 9 | The compensation reads the other speed factors (`modifier@`) | `.8` at the 1936 start: Essex country-ab −1.00, shadow > 0, comp-mod 1, comp 0.000 (country read **MEASURED** run 5) |
| 5 | The engine prices the next level on the total level; the bonus cancels it | owner, in the UI: queue an air base in a doubled state and compare its days with an undoubled state of the same real level |

## 4. Tuning

Areas: `WA_AI_AIRBASE_is_doubling_area`. Countries: `WA_AI_CONFIG_AIRBASE_is_doubling_country`.
Numbers: `common/script_constants/wa_ai_airbase.txt` (the state cap) and
`wa_ai_pc.cost.air_base` / `air_base_per_level` (the price, shared with priority construction), all
mirrors of `00_buildings.txt` checked by `python tools/check_constants.py`. Off switch: global flag `WA_AI_AIRBASE_disabled`.

## 5. Removal checklist — when Paradox fixes the engine

Check first that the fix is real: in a vanilla game, two allied wings of 100 on an empty allied
level-2 base must still be there two days later.

1. **Clean the saves first.** In the last build that still has the system, run
   `event wa_test_airbase_double.9` (`WA_AI_AIRBASE_strip_all`) in each running campaign: it removes
   every shadow level and sets the off switch. Without it, old saves keep the free levels forever.
   It cannot remove the hidden techs (`set_technology = 0` is a no-op); deleting their file in
   step 2 must (**ASSUMED**: the engine drops a tech it no longer defines when it loads a save).
   Test it before shipping the removal: load a save that holds the techs on the build without the
   file — no crash, and `event wa_test_airbase_double.7` is gone with the harness, so check in the UI
   that an ENG state at its tech level cannot queue one more air-base level.
2. Delete the files:
   `common/scripted_effects/WA_AI_AIRBASE_effects.txt`,
   `common/scripted_triggers/WA_AI_AIRBASE_triggers.txt`,
   `common/on_actions/WA_AI_AIRBASE_on_actions.txt`,
   `common/technologies/WA_AI_airbase_shadow.txt`,
   `common/dynamic_modifiers/WA_AI_AIRBASE_modifiers.txt`,
   `common/script_constants/wa_ai_airbase.txt`,
   `common/scripted_effects/WA_TEST_airbase_double.txt`,
   `events/WA_TEST_airbase_double.txt`,
   `localisation/replace/WA_AI_airbase_l_english.yml`, and this document.
3. Remove `WA_AI_CONFIG_AIRBASE_is_doubling_country` from `common/scripted_triggers/WA_AI_CONFIG.txt`.
   Remove the `[ai-airbase-double]` comment and the `state_production_speed_air_base_factor` line
   from `common/synchronized_dynamic_tokens/tokens.txt`.
4. `common/buildings/00_buildings.txt`: `air_base` `state_max` back to **20**.
5. Put back every reader (grep `ai-airbase-double` across `common/`):
   - `WA_AI_CONSTRUCTION_PRIORITY_core.txt`: `_level_cost = building_level@air_base` (cost) and
     `final_building_level_ = building_level@air_base` (project target); delete the reconcile call
     after the `_build_type = 2` instant build.
   - `WA_AI_CONSTRUCTION_PRIORITY_strategies.txt`: `_uk_air_site_level_`, `_uk_hosting_capacity_` and
     `_thair_state_levels_` back to `building_level@air_base`; the two UK walks back to
     `check_variable = { building_level@air_base < constant:wa_ai_pc.air.uk_target_level_cap }`;
     the theatre walk back to `check_variable = { building_level@air_base = _thair_try_level_ }`;
     delete the two `_ab_cmp_level_` assignments.
   - `WA_AI_CONSTRUCTION_scoring.txt`: `subtract_from_variable = { WA_AI_airbase_slot_score = building_level@air_base }`.
6. `tools/constants_registry.json`: delete the `airbase_state_max` entry (KEEP
   `cost_air_base_per_level`: priority construction prices air bases with it); regenerate `.claude/skills/wa-constants-registry/references/registry.md` with
   `python tools/check_constants.py --markdown`.
7. `WORK.md`: close `ai-airbase-double`. Run `python tools/check_constants.py`,
   `python tools/check_ai_layers.py`, `python tools/check_worklist.py`.
8. `grep -rn "ai-airbase-double\|WA_AI_AIRBASE" common events localisation tools` must return nothing.
