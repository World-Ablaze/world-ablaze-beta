# Decision checks and country eligibility

**Historical snapshot.** The [gameplay review](optimization-gameplay-review.md) supersedes these counts and the proposed eligibility restrictions below.

**DERIVED** Compared the working files with the beginning of this pass for decision changes, and with `c804f3ff6d` for eligibility. These are source counts. No game was launched.

| Result | Evidence |
|---|---|
| Repeated requirements | **DERIVED** In `common/decisions`, 1,010 ordinary decisions repeated 1,610 mandatory conditions in `available`. Their own visibility accounted for 1,494 and category visibility for another 116. Removed 267 availability blocks whose conditions were all redundant. |
| Scope | **DERIVED** Compared mandatory conditions at matching scope paths. Counted each alternative group or conditional chain as a unit. Compared individual requirements inside conjunctions, hidden checks, tooltips and matching single recipients. Preserved distinct targets, thresholds and branches. Stable actor filters moved to `allowed` where applicable. |
| Coverage | **DERIVED** A second scan of all 3,042 ordinary decisions found no repeated mandatory requirements under those matching rules. In 17 of 666 missions the two fields also overlap. Mission completion still needs its own tests. Compared every mission's activation, completion requirements, timeout effects and cancellation triggers against the starting revision. |
| Special case | **MEASURED** `common/decisions/_economy_fatigue.txt` had two `visible` blocks for `economy_loans`. The first repeated `available`. Consolidated the two visibility blocks and kept both sets of requirements. **ASSUMED** The old engine handling of repeated fields was not tested. Check the Turkish loan decision in game. |
| Eligibility | **DERIVED** 402 previously absent, empty or unrestricted `allowed` filters now limit candidates. Compared original and edited object trees to check unrelated fields, including generated prospecting weights. Tested 9,934 combinations of current and original country identity and expansion ownership for direct predicates and filters derived from members. These are static evaluations of the script, not engine tests. |

| Location under `common/` | Filters | Selection rule |
|---|---:|---|
| `decisions/` | 174 | **DERIVED** 79 from existing mandatory conditions, 95 from restricted focus access. Retained focus completion and changing requirements. |
| `decisions/categories/` | 28 | **DERIVED** Two from category conditions, 23 from member eligibility and three from the regional focus selector. Include every branch of a multi-country category. |
| Missions in `decisions/` | 23 | **DERIVED** Used stable restrictions from start conditions. Kept completion and activation checks. Left the externally activated British coup and trade union missions alone. |
| `ai_strategy_plans/` | 95 | **DERIVED** 87 from existing conditions. Eight plans in `TUR_alternate_strategy_plan.txt` reference Turkish focuses and Turkish game rules. Restricted those eight to countries with the original Turkish tag. A global game rule could previously enable these plans elsewhere. |
| `ai_strategy/` | 4 | **MEASURED** Existing actor filters in `CHI.txt`, `default_agency.txt`, `ENG.txt` and `WA_AI_MILITARY_COUNTRY_GER_INVASION.txt`. Kept diplomacy, wars and dates dynamic. |
| `characters/` | 29 | **DERIVED** Matched advisor roles to recruitment in `history/countries/`. Check advisor availability after a civil war or a change of government. |
| `ideas/` | 49 | **DERIVED** Three existing static restrictions plus 46 national spirits traced to focus rewards or country history. Preserved separate civil war inheritance conditions. |

## Scope and regression checks

| Case | Check |
|---|---|
| Dynamic focus access | **MEASURED** `events/wa_ger_events.txt` loads the German tree for GNS, `events/wa_rom_events.txt` loads the Romanian tree for RMC, and `common/scripted_effects/SOV_scripted_effects.txt` can assign the Soviet tree to a civil war side. Avoided inferring a single actor from those focus names. |
| Regional pool | **MEASURED** `common/scripted_triggers/SOUTH_AMERICA_scripted_triggers.txt` covers the 30 original tags in `common/national_focus/south_america_generic.txt`. Update both together if the country selector changes. The military region list differs. |
| Historical game | Check the Raj's Chindits actions before and after completing the focus, compare the AI actions and player versions, and test a resource project with and without Arms Against Tyranny. Verify the remaining factory requirement and the correct state. |
| Alternate game | Check warlord adoption of the Chinese tree, the Spanish branches, and a Turkish alternate game rule. Test a civil war successor, a country gaining another tree, an advisor transfer, a targeted decision after its target changes, and a selectable war bond mission across a save reload. |
| Automated checks | **MEASURED** `git diff --check` passed. `python tools/wa.py check` passed all 32 unit tests and generation checks. The existing worklist, installed documentation, constants, AI layer and template checks still fail. |
