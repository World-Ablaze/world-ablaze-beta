# Gameplay review of the optimization pass

**DERIVED** Comparing the corrected scripts with `c804f3ff6d` found no remaining difference in the tested player requirements. Gameplay equivalence still needs a run with the corrected scripts loaded.

## Corrections

| Area | Evidence and decision |
|---|---|
| Event timing | **MEASURED** `common/defines/05_defines.lua:97` sets a seven-day event interval. **DERIVED** From [engine traces E and Q](../documentation/optimization/engine.md), a one-time calendar call could fire earlier or lose a later opportunity. For example, Canada could come under AI control after the first eligible date in `events/WA_AI_construction.txt`. Restored all eight original date checks, automatic checks and Spain's election path. |
| Calendar | **MEASURED** The two files under `common/scripted_effects/WA_KDE*` had already absorbed the calendar additions in `38ff03e752`. **DERIVED** Comparing their parsed contents with the committed version found just eight dispatches removed, listed below. Kept the separate yearly hooks, landing support and capital ship schedules. |
| Scripted starts | **MEASURED** `common/on_actions/100_wa_on_actions.txt` starts the Portuguese Swiss franc action and `common/operations/00_operations.txt` can start the German Barbarossa action. **DERIVED** A condition on the ordinary decision screen cannot stand in for a check on these paths. Reverted the 29 edits to directly started actions. |
| Cancellation and display | **DERIVED** From `common/decisions/`, restored local checks for 147 entries with explicit cancellation when hidden. Controller changes can matter to an active action even after AI selection has been disabled. Kept all timed actions' original visibility and eligibility, including their categories. This protects existing timers when wars or missions end. |
| Missing targets | **MEASURED** The running game's `logs/error.log` reported an invalid `event_target:YUG_communist_coup_target`. **DERIVED** The process started before the corrections, so the log cannot establish the cause or confirm a fix. Restored the original checks in 31 decisions with target, country existence or variable dependencies, including `YUG_communist_coup` in `common/decisions/YUG.txt`. |
| Country access | **DERIVED** From the history, focus and event scripts, a particular starting country or focus reward does not establish exclusive access. Withdrew inferred filters, including changes to 49 ideas, 29 advisor roles, four AI strategies and 20 AI plans. Removed the new South America helper. Preserved the original fields for missions, repeated keys and alternative branches. |

**MEASURED** The eight calendar removals are in [the general calendar](../common/scripted_effects/WA_KDE_effects.txt) and [the AI calendar](../common/scripted_effects/WA_KDE_AI_effects.txt).

| General | AI |
|---|---|
| `lar_spain.1`, `spain.9`, `AUS_political_events.2`, `hun_armor.801`, `usa_armor.815`, `eng_armor.801`, `nzl_armor.801` | `WA_AI_C.24` |

## Final comparisons

| Check | Result |
|---|---|
| Baseline | **MEASURED** The first snapshot used `ca04d55071`. The review used `c804f3ff6d` to preserve intervening work, including British conference and capital ship changes. **DERIVED** All 191 files in `events/`, the election hook in `common/on_actions/00_on_actions.txt` and `tools/ai_layers_baseline.json` match that revision after accounting for checkout line endings. |
| Coverage | **DERIVED** Parsed 3,042 decisions, 666 missions and 365 categories in `common/decisions/` before and after. Compared each entry by file, parent, name and order. The remaining changes touch 863 decisions and eight categories. No mission definition changed. All 353 entries identified by direct activation searches in `common/`, `events/`, `history/` and `tests/` match the baseline. |
| Player requirements | **DERIVED** Compared the combined category and local eligibility, visibility and availability requirements, retaining nested expressions and checking actor and target separately. Treated a mandatory player check as true for a human. Removed 1,180 repeated conditions from 796 availability blocks. The eight edited categories have 29 members. Costs, effects, timers, targeting rules and explicit tooltips were preserved. |
| AI choices | **DERIVED** From `common/decisions/`, 15 player actions use constant zero AI weight in place of a controller check. Verified that none has a scripted start, timed removal, independent activation or cancellation requirement. The comparison covers normal AI selection under that rule. |
| Static restrictions | **DERIVED** For eight decisions and 75 AI plans, compared the full condition trees across `allowed` and the previous `visible` or `enable` field. Only pre-existing original-country or expansion conditions qualify. No new country list was inferred. |
| Names | **DERIVED** Compared 105 files under `common/units/names_divisions/` and `names_ships/` with a copy of each original stripped only of unconditional true checks and associated spacing. All 820 removals were division checks. All 93 remaining division and 60 ship restrictions were unchanged. |
| Automated verification | **MEASURED** `git diff --check` passed. `python -X utf8 tools/wa.py check` passed 18 harness, eight optimization and six naval tests plus the generator checks. The full command returned an error. The same five checks failed before and after the review. The worklist had 13 errors, engine documentation seven, constants three, AI layers eight and templates four. No baseline was relaxed. |

## Remaining in-game checks

| Case | What remains unverified |
|---|---|
| Startup and reload | **ASSUMED** Original-country eligibility is stable for a newly released country, civil war successor or transferred controller. Compare the same countries at both bookmarks and after loading an existing save. A save made with the intermediate calendar can carry already queued calls. |
| Decisions | **ASSUMED** The game applies shared category checks, zero AI weights and duplicate removal consistently across the map, AI and decision panel. Compare Baltic faction changes, a player-to-AI handoff, the Raj's Chindits, active French timers, a missing Yugoslav target and a state that changes hands. Automatically generated lists of satisfied requirements may be shorter. |
| Events and names | **ASSUMED** Verify Spain with and without La Résistance, Canada changing controller after the event date, and naming newly created divisions and ships. No fresh campaign or speed benchmark was run. The existing game was left running. |
