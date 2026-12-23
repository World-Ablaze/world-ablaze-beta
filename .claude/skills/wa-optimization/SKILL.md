---
name: wa-optimization
description: Use when designing, editing or reviewing HOI4 scripts, content volume, trigger frequency, AI strategies, events, decisions, on-actions, defines, UI refresh, game speed, save size or load time. Includes the WA and vanilla comparison, measured engine paths, safe rewrites and a repeatable timing protocol.
---

# Optimize the work the game repeats

Read the relevant rows before adding content or changing behaviour. Keep `AGENTS.md` impact analysis, archetypes, layer boundaries, reviews and owner tests. Edit a generator at its source.

| Question | Reference |
|---|---|
| How often, and for whom? | `documentation/optimization/triggers.md`. Match owner **and** field. A reused trigger has every caller's schedule. |
| Which setting and value? | `documentation/optimization/defines.md` and `documentation/optimization/all-defines.tsv`. Compare local values, inherited defaults and repeated assignments. |
| Which branch actually uses it? | `documentation/optimization/engine.md`. Run `python tools/wa.py engine` first. Use the installed guides for drifted documents. Keep decompiled code local. |
| Quick search | `python tools/wa.py optimize target_trigger` or `python tools/wa.py optimize EVENT_PROCESS_OFFSET`. Use `python tools/gen/gen_optimization_reference.py --check` to check the values against this install. |

## First count the work

1. Identify the constrained resource. Separate mod initialization, save size, save/load, simulation time per game day and interface frame time. **ASSUMED** Budget for every extra definition, including otherwise idle ideas, equipment variants, AI strategies, focuses and technologies. Reuse an existing representation before multiplying entries.
2. Trace the owner, schedule, eligible population, targets, nested loops and repeated UI or AI callers. Count active and inactive cases. **ASSUMED** Charge each reachable operation at each evaluation. Do not rely on compiler folding, automatic caching or a universal execution model.
3. Compare opportunities per period as calls × eligible roots × candidates per root × nested visits. Count setup and cache maintenance separately. **DERIVED** In a hypothetical daily check over 80 countries and 1,000 states, four eligible roots with four targets each change 80,000 candidate opportunities to 16 plus root checks. This arithmetic estimates visits only.
4. Preserve the result, scope chain, timing tolerance, randomness and player feedback. Check historical and divergent paths, released countries, civil wars, human/AI handoffs and save reloads where relevant. Record what can go stale or disappear. A changed date, eligibility rule or AI response is a gameplay decision.

## Remove unnecessary calls first

| Situation | Editing rule |
|---|---|
| Static eligibility | Use `allowed` wherever that owner supports it and the exclusion is invariant. **MEASURED** Installed decisions § allowed includes save load. Installed special projects § allowed accepts only `tag`, `original_tag` and `has_dlc`. Check each schema. In `WA_AI_*` use CONFIG classification where legal. Check focus tree assignments, scripted tree changes and direct activation before inferring eligible countries. A country name in a file or focus ID alone is insufficient. Leave a dynamic gate if the static field cannot express it. Never freeze war, ideology, faction, control, adopted tree or current AI status at startup. |
| Known change | Put the work on the focus completion, transition, event or existing effect that owns it. Cover every entry and exit, repeated grants, expiry, cancellation and missed initialization. Use `cancel_trigger` or `remove_trigger` for changes that genuinely need repeated checks. Check manual removal semantics and refund/timeout effects first. |
| Periodic work | Reuse an existing hook at the longest interval that still meets the deadline. Prefer `on_daily_TAG`, `on_weekly_TAG` or `on_monthly_TAG` for a genuine single-country responsibility. Keep generic behaviour available to other eligible countries. A counter still pays the outer dispatch. Check deadlines at the worst phase, including month boundaries. |
| AI strategies | Use static filters, then narrow `enable` to the actual useful window and retire obsolete contributions. Preserve intentional persistence, weights, stacking, maintenance floors and reverse targets. **DERIVED** Engine trace S shows work for active and inactive entries. Merely disabling an entry leaves a candidate. Check peak active count and all eligible entries. |
| Fixed-date events | Use the Known Date Event (KDE) procedure below when the date is the only scheduling condition. Keep observation or a transition hook for “first eligible after date”, random recurrence and changing targets. |

## Decisions and missions

**Player-only decisions.** Set the acting country's AI weight to a constant `ai_will_do = { factor = 0 }`. Never use `is_ai` in `visible` or `available` to enforce player-only selection. Remove that check from both places if duplicated. Do not move it into the category or `allowed`. Keep the actual gameplay requirements and omit any later weight additions.

**MEASURED** WA's `abandon_the_entente` in `common/decisions/BALTIC.txt:55–109` keeps the flag requirements and a zero AI weight. The shared faction check lives in `common/decisions/categories/BALTIC_decision_categories.txt` under `BALTIC_entente`. When reviewing a change, distinguish the acting country from a target in `FROM`. Preserve rules about the target's controller. Check scripted activation, mission completion and AI-only decisions separately. **DERIVED** With `cancel_if_not_visible = yes`, a controller check can also cancel an active decision. Preserve that local check until the handoff has an equivalent cancellation path.

| Order | What to do |
|---|---|
| 1. Eligibility | Restrict static roots in `allowed`. Move identical, actor-only `visible` checks to the category if all children share them and hiding the category is correct. Keep target scope and independent call paths intact. |
| 2. Targets | Prefer `targets` or `target_array`. Otherwise use the narrowest valid `state_target` such as `any_owned_state`, `any_controlled_state` or a continent. **MEASURED** Installed decisions § state_trigger uses that heading, while installed `common/decisions/AFG.txt:1075,1290,1850` uses `state_target`. WA `common/decisions/AUS.txt:116–123` pairs `state_target = yes` with an array. |
| 3. Daily filters | Put cheap actor-only conditions in `target_root_trigger` before target-specific `target_trigger`. **MEASURED** Installed decisions §§ target_root_trigger and target_trigger distinguish daily root checks from per-target checks. Use these only where daily freshness is sufficient. Revalidate time-critical conditions when acting. |
| 4. Display | Keep mandatory same-scope eligibility checks in `visible` alone when safe. Preserve independent guards (below), OR alternatives, entire conditional branches, mission completion tests and explicit tooltips. Check direct activations and repeated fields before moving conditions. Verify greyed-out reasons, map icons, hotkeys, AI selection and rapid state changes. |
| 5. Missions | Omit `visible` for missions. Use `activation` for a genuinely polled start, `available` for completion or selectable eligibility. For known starts prefer `activate_mission` or `activate_targeted_decision`. **MEASURED** Installed effects §§ activate_mission and activate_targeted_decision bypass ordinary guards. The targeted effect also bypasses cooldown and fire-only-once. Enforce equivalent restrictions, target validity and duplicate protection at the caller. |

**Exception for dependent reads.** Treat each decision's `visible` and `available` as independently callable. Keep an existence or validity check in **each block that needs it**, before the first dependent read, even if the same check remains in the category or another block. This also applies when lifting shared visibility to a category. Trace nested conditions, `hidden_trigger` and scripted triggers. Preserve checks that establish a country, saved event target, faction leader or variable is valid. Include indirect safeguards such as `is_in_faction_with = FRA` before a `FRA` lookup. If safety is unclear, keep the original local order.

**DERIVED** Engine trace G shows that ordinary AI selection can check `available` before `visible`. **MEASURED** In `common/decisions/YUG.txt`, both `YUG_arm_communist_militants` and `YUG_communist_coup` check `country_exists = event_target:YUG_communist_coup_target` before entering that target in each block. **DERIVED** A check inside the target comes too late to protect entry. Compare the original and edited blocks with the target unset, present and cleared. Run `python -m unittest tools.tests.test_optimization.DecisionGuards` to verify the four Yugoslav checks.

## Fixed dates in WA

**DERIVED** From engine traces E and Q, the first eligible day of a periodically checked event can precede the actual check. For unchanged gameplay, keep the original check unless the schedule reproduces its timing and retries, including later starts and existing saves.

**MEASURED** `common/on_actions/WA_KDE_on_actions.txt` starts 1936 under AIU, then compares the year on `on_monthly_AIU`. `common/scripted_effects/WA_KDE_AI_effects.txt` contains the AI schedule. Put events for all controllers in `common/scripted_effects/WA_KDE_effects.txt` and use the separate yearly calls in the same on-action file. Follow the existing owner and the landing-support generation checks in `documentation/AGENT_REFERENCE.md` when relevant.

- Find every dispatch and recipient. For a deterministic due date, queue once in the matching year with `is_triggered_only = yes` on the event. Convert a strict `date > D` into the first eligible day after D, counting January 1 as day zero. Once the calendar is the only timing source, remove that date check from the event. Keep independent guards and omit an empty `trigger`. Preserve hour, scope, originator, recipient and one-shot behaviour. Check January 1, year end, both bookmarks, save/reload and recipients that may not yet exist. **DERIVED** Existing saves that passed the scheduling hook can miss newly converted events until a new campaign.
- **MEASURED** Installed `documentation/effects_documentation.md` supports delays for `country_event`, `news_event`, `state_event`, `unit_leader_event` and `operative_leader_event`. The last two need character scope. A delay in months means 30 days per month. Check the actual event type before following a country example.
- **DERIVED** Engine traces E and Q separate polling from queue processing. Keep any required `trigger` guard. A failed one-time attempt can lose an event that polling would retry. Test guard changes before delivery in both directions. Count the annual scheduling burst, hourly visits to pending country events, dispatch and effects. Never claim zero cost.

## Make each remaining call smaller

| Work | Preferred implementation |
|---|---|
| Conditions | **DERIVED** Trace B supports early exit. Among independent, equally cheap terms put likely failures first in AND and likely successes first in OR. Prefer a cheap discriminating flag before an expensive scan. Preserve scope guards, temp writes, random draws, tooltip order, scripted dependencies and ordered branches. Never sort effects, weights or nested negations mechanically. |
| Iteration | Narrow `any_*`, `all_*`, `every_*` and `random_*` at the source. Use `any_core_state` for cores, ownership for owned territory and control for controlled territory. Include subjects only when intended. For a reused fixed set, build a scoped array once on `on_startup`, then use `any_state_in` with `array` or decision `target_array`. Prefer an existing array. Account for persistent save cost, duplicate entries, mutable membership and old saves. Restrict alias searches too. **MEASURED** Installed `common/country_tag_aliases/tag_aliases.txt:11–22` warns about falling back to all countries. |
| Boolean and numeric state | **ASSUMED** Use flags for booleans, variables for mutable numbers, and direct math expressions for repeated arithmetic. These are defaults without a speed benchmark. Check fixed-point precision, rounding, zero divisors, absent values and scope lifetime. **MEASURED** `common/scripted_effects/Economy_Fatigue_scripted_effects.txt:2–24` computes a clamped value before swapping ideas only when changed. |
| Modifiers | Prefer static country ideas for fixed values. Reserve dynamic modifiers for variable values, state scope or other scopes that need them. **MEASURED** Installed dynamic modifier header and effects § force_update_dynamic_modifier describe daily and forced updates. Avoid forcing a refresh after every small change. |
| Combat | Minimize `gain_xp` and `gain_xp_leader` work, especially in late-game combat. Prefer direct math over temporary variable chains. **MEASURED** `common/unit_leader/00_traits.txt:1492–1503` uses `check_expr` for a cavalry ratio. Test boundary equality and keep the custom tooltip accurate. |
| Scripted GUI | Use `ai_enabled` only for immutable AI exclusions. Limit `ai_test_scopes`, `ai_check` and `ai_check_scope`. Use a `dirty` variable for expensive properties and update it at every dependency change, including initialization and selection changes. Keep visibility cheap independently. Verify AI and human paths with the panel both hidden and open. |
| Division and ship names | Omit `can_use` entirely when unconditional, including `always = yes`. Preserve real restrictions. **DERIVED** Engine trace L shows an hourly name update with an always-available group shortcut. **ASSUMED** Exact handling of literal `always = yes` and cost per eligibility call are unmeasured. |

## Prove the change

| Check | Method |
|---|---|
| Static | Record the before/after caller counts, period, population and worst nested scan. Keep unknowns explicit. Check that moving work into a cache or timer does not create extra writers or miss a transition. |
| Correctness | Use the existing system tests and owner console contract. Compare effects, dates, targets and cancellations on both sides of thresholds. A changed outcome needs an explanation. Keep timing tests free of new logging, loops or telemetry. |
| Runtime | Use matching build, mods, DLC, machine, observer, speed, autosave and panel state. Compare the same early and late saves when compatible. For startup-only changes use matched new games. Warm up consistently. Alternate baseline and candidate for at least three paired runs over identical game dates. Report median and range of seconds per game day. Time cold starts, reloads, save bytes and UI frame time separately. |
| Instruments | **MEASURED** Installed `documentation/console_commands_documentation.md` lists `timer_restart`, `timer_stop`, `timer_dump` and `profile`. It marks `profile_capture` unavailable in release builds. Verify counters locally or time a fixed date span externally. Save outcomes alone cannot measure cost. |
| Handoff | Name the workload removed, remaining cost, gameplay risk and measurement source. Mark estimates **DERIVED** and untested speed claims **ASSUMED**. Never turn a static count, failed check or unavailable timer into a measured improvement. |
