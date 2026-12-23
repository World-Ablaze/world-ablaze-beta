# First optimization pass

**Historical snapshot.** The [gameplay review](optimization-gameplay-review.md) supersedes the changes and counts below, including all eight event conversions.

**DERIVED** Static comparison with `ca04d55071`. These counts measure changes to the scripts. No campaign or performance benchmark was run.

| Area | Check |
|---|---|
| Names | **DERIVED** Compared the contents of all 105 files in `common/units/names_divisions` and `names_ships` with the old files after omitting only unconditional true blocks and their spacing. The 820 removals span 86 division files. All 93 remaining division restrictions and 60 ship restrictions are unchanged. This includes explicit `always = no` exclusions. |
| Decisions | **DERIVED** Compared all 3,708 entries in `common/decisions` and 365 categories. Checked category and member visibility together, ignoring unconditional true, flattening explicit AND and comparing the same simple OR terms in either order. Checked that non-visibility fields stayed unchanged except for the specified player checks and AI weights. |
| Player choice | **DERIVED** 62 selectable decisions lost 67 actor checks in `visible` or `available`. Each has exactly one constant zero weight. The two Toolpack actions also lost the common category check. Automatic mission starts and checks on other countries are independent. |
| Shared visibility | **DERIVED** Removed 639 repeated conditions across 471 entries in 73 categories, plus four unconditional true blocks in `ASG_category`. This includes conditions already present at category level. Preserved the target checks in `ENG_move_to_secure_the_dominions` and `POL_is_valid_to_boost_monarchy`, which reads `FROM` in `common/scripted_triggers/POL_scripted_triggers.txt`. |
| Boundaries | **MEASURED** `HUN_regency_powers` and `PRC_peoples_power_struggle` explicitly display empty categories. **DERIVED** Adding new category restrictions could hide those panels. Kept their child checks and avoided introducing gates that would also hide missions. Left the conflicting AI and human conditions on the disabled refinery actions in `_economy_fatigue.txt` intact. |

## Calendar verification

**MEASURED** This section records the first pass. Commit `38ff03e752` subsequently moved general events into `common/scripted_effects/WA_KDE_effects.txt` and split the yearly calls in `common/on_actions/WA_KDE_on_actions.txt`. The current calendar no longer contains the separate 1939 catch-up branch described below.

**DERIVED** Scanned 5,757 definitions in `events/` across country, news, state, unit leader and operative leader events. The table compares the original strict date thresholds with offsets calculated from January 1 in a 365-day year. The date is now owned by the scheduler. Each event retains its other conditions and one-shot limit.

| Event | Original file under `events/` | First eligible date | Days | Recipient and other checks |
|---|---|---|---:|---|
| `lar_spain.1` | `LAR_Spain.txt` | 1936-02-11 | 41 | SPR with La Resistance |
| `spain.9` | `Spain.txt` | 1936-02-11 | 41 | SPR without La Resistance |
| `AUS_political_events.2` | `WUW_Austria.txt` | 1936-02-18 | 48 | AUS original tag with Gotterdammerung |
| `hun_armor.801` | `wa_hun_events.txt` | 1936-10-02 | 274 | HUN |
| `usa_armor.815` | `wa_usa_events.txt` | 1937-01-02 | 1 | USA |
| `eng_armor.801` | `wa_eng_events.txt` | 1938-01-02 | 1 | ENG original tag |
| `nzl_armor.801` | `wa_nzl_events.txt` | 1938-10-16 | 288 | NZL |
| `WA_AI_C.24` | `WA_AI_construction.txt` | 1943-04-02 | 91 | CAN under AI control |

| Path | Result |
|---|---|
| Dispatch | **MEASURED** `common/on_actions/WA_KDE_on_actions.txt` enters the 1936 scheduler on startup and dispatches the next year at the year change. `common/scripted_effects/WA_KDE_AI_effects.txt` calls the separate `WA_KDE_non_AI_effects.txt` for startup, 1937 and 1938. The Canadian event is in the 1943 AI schedule. Removed the separate `spain.9` election caller in `common/on_actions/00_on_actions.txt` to avoid firing outside the calendar. |
| Alternate start | **MEASURED** The 1939 bookmark in `common/bookmarks/blitzkrieg.txt` is after all seven general dates. The startup branch queues these after one day with the same delivery checks. |
| Random waits | **MEASURED** In `events/`, `britain.16`, `france.21`, `turkey.1`, `ger_armor.001`, `bel_armor.802`, `chi_armor.1`, `usa_armor.015` and `usa_armor.814` specify `mean_time_to_happen`. Preserved those rolls. |
| Save compatibility | **DERIVED** A save from before this change that has already passed the scheduling hook can miss that year's new entries. A recipient absent or ineligible on delivery has no later retry. Exact delivery can be earlier than the former periodic scan. See `documentation/optimization/engine.md` traces E and Q. |

## Verification

| Check | Result or in-game test still needed |
|---|---|
| Automated | **MEASURED** `git diff --check` passed. `python tools/wa.py check` passed 32 unit tests and the generation checks. Existing failures remain in the worklist, installed documentation, armor constants, AI layers and templates. The date count in `tools/ai_layers_baseline.json` was regenerated from 135 to 134. No unrelated threshold was accepted. |
| Historical start | Run from 1936 with each Spanish expansion configuration. Confirm one election, the expected flag and civil war preparation decisions. Save before a scheduled date and reload. Check for one delivery after the reload and check the January 2 events over year boundaries. |
| Divergent play | Start in 1939 and check the first two days for duplicates and invalid recipients. Check Canada under each controller on April 2, 1943. Test a civil war with an alternate tag and a missing recipient. |
| Decisions | Compare a human and AI controlling the same country. Check British dominions with different subject status, Polish monarchy targets, and the German coordinated strike in `common/operations/00_operations.txt` that starts Barbarossa directly. Check an active Chindits decision across a controller change. Zero weights control normal AI selection and do not cancel active decisions. |
