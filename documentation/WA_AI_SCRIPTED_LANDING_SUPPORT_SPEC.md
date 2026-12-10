# Naval and air support for scripted landings

**Spec of 10 December 2026, implemented the same day (§7) · `scripted-landing-support` · every scripted invasion.**

**Decision.** The calendar announces an operation to prepare. The landing system publishes its beaches and its participants. Each AI country involved gets a dominance priority on the seas of its beaches and a bombing priority on their air region. The land event keeps the decision to land. Each operation gets the regions of its eligible waves. An all-paradrop operation gets air regions only. Success is measured by the ships and planes actually committed before the first wave.

**DERIVED** — The [full catalogue, per operation and per country](WA_AI_SCRIPTED_LANDING_SUPPORT_CATALOGUE.md) gives the naval dominance IDs, the bombing IDs and the regions tested at launch. It covers 74 directly scheduled events and the four possible D-Day variants. Disabled definitions and mentions without beaches are in the appendix.

## 1. Where to hook preparation

| Current code | Consequence for the design |
|---|---|
| **MEASURED** — The KDE calendar schedules events per country. For Husky, `.47` (United Kingdom) and `.5` (United States) share the same 189-day offset in 1943. [Calendar](../common/scripted_effects/WA_KDE_AI_effects.txt#L203) | **DERIVED** — The date and the launcher are known before the landing. Keep two identifiable contributions so that cancelling one leaves the other intact. |
| **MEASURED** — The reservations generator lists 74 active numeric entries for five launchers in `--dry-run` mode. It emits the anchor state and a D+45 deadline. The monthly update marks the country controlling that state. [Generator](../tools/gen/gen_ai_landing_reservations.py#L55) · [Update](../common/scripted_effects/WA_AI_LANDING_effects.txt#L227) | **DERIVED** — Reuse the calendar reading. Add the opening date, the operation ID and the beaches. A reservation on the target country can precede by years the date at which the fleet should commit. |
| **MEASURED** — Husky checks the enemy controller of southern Sicily, the launcher's situation and friendly control of Tunisia (458). The sea test in 29 is conditional on a human defender and a delay. A failure can schedule a new attempt seven days later. [Husky East](../events/WA_AI_invasions.txt#L3913) · [Husky West](../events/WA_AI_invasions.txt#L4371) | **DERIVED** — Share the political and departure conditions with preparation. Exclude from the support trigger the sea control that the support is trying to obtain. Keep the sea test and its delay in the launch event. |
| **MEASURED** — `WA_AI_DIVISION_spawn_invasion` creates divisions per province for the current country. An operation calls it several times. Announcement and invasion freeze then go through a 14-day guard per invader/target pair. [Creation](../common/scripted_effects/WA_AI_DIVISION_CREATOR_effects.txt#L2656) · [Registration](../common/scripted_effects/WA_AI_DIVISION_CREATOR_effects.txt#L2854) | **DERIVED** — This point comes too late to prepare missions and can merge two operations. Report a confirmation back to the event that ordered the waves, with the operation's identity. |
| **MEASURED** — For the 1944 D-Day, the draw happens 100 days before launch. The country keeps variant 88, 89, 90 or 95. Some waves run under another country. The early D-Day `.96` also has a 60-day re-examination. [Draw and dispatch](../events/WA_AI_invasions.txt#L67) · [British wave](../events/WA_AI_invasions.txt#L8101) · [Re-examination](../events/WA_AI_invasions.txt#L8890) | **DERIVED** — Recognise the calendar's named calls and the variant actually chosen. Separate the country that schedules, the one that lands and the one that provides support. |

## 2. Contract between calendar, map and AI

| Proposed owner | Input → output and rule |
|---|---|
| Generator, next to `gen_ai_landing_reservations.py` | Read the calendar's active calls, the event branches and the spawn waves. Produce for each occurrence a stable key (launcher, calendar entry, occurrence, variant), the scheduled date, the anchor, the operation conditions, the participants and their province batches. A retry keeps the key. Conditional branches keep their condition. Factor any shared condition into a named trigger of the landing system. |
| Map, at generation time | For air, use the strategic region containing each target province. For sea, take the regions of the **sea** provinces touching the beaches of the amphibious waves. Reuse the colour reader and adjacency of the [naval generator](../tools/gen/gen_naval_sea_control.py#L93) before its grouping by state. Compare each province with the declared spawn state. Isolate mismatches and keep the batch's other provinces. A paradrop wave completes the air footprint. An island attached to a region named after a sea keeps that ID for air. An extra transit strait needs an operation-specific justification. No pixel-by-pixel computation at run time. |
| Coverage check | Produce the list of active operations and their status (amphibious, paradrop only, auxiliary event, variant selection). Require a coverage line for each active call and each indirectly called variant. Flag an unknown ID, a beach without a region or an unresolved branch, and suspend only the contribution concerned. An amphibious operation without a validated beach needs a documented decision. Provide an explicit map exception for special crossings and the map seam. Verify the generation with `--check`. |
| Persistent state, on the launcher | Record key, phase, next known attempt, participants and requests per zone. Country IDs cross delayed events as persistent data. When a save is reopened, reconcile data by key. For an old game, initialise future operations whose deadline is identifiable and accept new attempts issued after migration. Require proof of scheduling to resume a past operation. |
| Beneficiary selection | In the first version, take the countries that have a scheduled and allowed wave. Husky provides its two countries through the calendar. For an ally that supports without landing, plan an explicit opt-in per operation. Check every cycle that the beneficiary exists, is AI, fights the controller concerned and is still on the launcher's side. An isolated country can support its own waves. |
| Decision per domain | The navy checks a surface capability and respects forbidden zones. The air side checks national bombers fit for the mission and fighters for the escort effect sought. A coalition air category is not enough to qualify the beneficiary. Real base availability and range are checked in game if script can only estimate them. The two decisions are independent. |
| Country strategies | Generate one block per **domain and region used**, with a literal region ID, a `should_*` trigger and `abort_when_not_enabled = yes`. The region becomes active for the beneficiary as soon as at least one eligible operation asks for it. Two waves, a retry or two operations on the same zone give a single support contribution. Compute the union of requests before removing one. |

Geographic data goes in the generated files. Preparation and end conditions go in `WA_AI_LANDING_triggers.txt` and the landing effects. Naval decisions feed `WA_AI_NAVAL_DEFAULT_*`, air decisions `WA_AI_MILITARY_DEFAULT_AIR_*`. Country archetypes stay in CONFIG. Shared durations go in the system's constants. Strategy literals come from a per-domain generator setting. [Division of responsibilities](WA_AI_LAYERS.md#L13)

## 3. Lifecycle of a request

| Proposed transition | Rule |
|---|---|
| Scheduled → preparation | For catalogue operations, open at **D−28** if the variant, the war, control of the departure point and the operation's own conditions hold. **ASSUMED** — Four weeks is a trial delay, to be calibrated on the date the first force appears. Also handle windows that start in the previous year. |
| Preparation → kept or suspended | Reconcile weekly only the operations inside their window. Publish or withdraw each country's requests separately. When the event runs, reconcile its outcome immediately. A target turned friendly, a beneficiary turned human, peace or a change of side withdraws the contribution concerned. |
| Attempt postponed | The event reports its real next deadline. At seven days, keep the support if the preparation conditions hold. At 60 days for a missing strategic prerequisite, suspend, then re-examine as the next attempt approaches. After the scheduled date, only an explicitly rescheduled attempt can extend support. An expired safety deadline removes any orphaned request. |
| Attempt executed | Set a local witness at the first province for which the unit-creation path was actually called. The witness survives the event's later waves. At the end of the event, consume the operation's key once and remove its preparation priorities. A skipped wave or an empty province list leaves the witness blank. |
| Hand-off after landing | Let the beachhead and theatre rules take over at closure. Another landing still in preparation can keep its request on the same zone. Withdrawal names the operation's contribution, without setting a delay for the engine to redeploy units. |
| Variant, divergent game, double fire | Use the WA difficulty and the conditions of the event concerned. In a game where Tunisia is lost or southern Sicily already friendly, Husky mobilises nobody. Another valid operation uses the same contract with its own participants. Replaying the same transition twice must produce the same state. |

## 4. What the two AIs consume

| Domain | Facts and integration choices |
|---|---|
| Naval dominance | **MEASURED** — The engine documents `naval_dominance` with a region ID and a value from 0 to 100. The 1.20.1 engine survey says a positive entry creates an objective, blocked regions are skipped and a base is required. WA gives this objective a priority range of 10 to 50. [WA objective](../common/ai_navy/goals/goals_generic.txt#L47) · [Engine survey](../.claude/skills/wa-engine-decompile/references/known-entry-points.md#L116) |
| Proposed naval consumer | Use the existing dominance setting of **100** as the initial value. Reuse the existing contribution when it already gives this country that objective on that region. For region 29, either share the straits block's condition with the operation's for its dominance term only, or inhibit the new block when the old one already gives 100. Preserve the avoidance decision and the other regions. Tests must separate objective created, fleet assigned and control obtained. |
| Bombing and escort | **MEASURED** — The 1.20.1 survey describes an enemy zone of type 4 (strategic bombing). Its factories and supply nodes feed bomber demand. Escort depends on it and asks for the country's available bombers. WA sets the enemy fighter threshold at 3,000, the ratio at 1.5 and the escort floor at 2,000 requested planes. [Engine survey](../.claude/skills/wa-engine-decompile/references/known-entry-points.md#L185) · [WA settings](../common/defines/05_defines.lua#L1301) |
| Proposed air consumer | Use `strategic_air_importance` (regional air priority) to favour the chosen region. **DERIVED** — From the survey, this lever ranks demand that already exists. If the region is mixed, if demand is zero or if the country lacks usable bombers, the "bombing → escort" effect cannot be promised. Check the priority group, the demand per mission and the squadrons in flight. When the region becomes a land front, hand over to the theatre rule. |
| Priority conflicts | **MEASURED** — Depending on conditions, region 238 carries −150,000 from the Italian restriction, −20,000 before a foothold, +100,000 after part of Sicily is taken, +50,000 for a contested theatre, or −300,000 for a small air force that stays home. At sea, the straits rule already provides 100 in 29, and the British fallback can ask avoidance at +2,000 in 29 and 218. [Allied air](../common/ai_strategy/WA_AI_MILITARY_FACTION_ALLIES_AIR.txt#L143) · [Theatre air](../common/ai_strategy/WA_AI_MILITARY_DEFAULT_AIR_theatres.txt#L108) · [Straits](../common/ai_strategy/WA_AI_NAVAL_FACTION_ALLIES.txt#L755) · [Fallback](../common/ai_strategy/WA_AI_NAVAL_COUNTRY_ENG.txt#L377) |
| Proposed arbitration | For a qualified beneficiary, try +100,000 on its air region only. During preparation, isolate the target region's line from the two Italian pre-conditions and suspend that line for this beneficiary. Respect the small-air-force home stay, naval safety bans and the other Italian regions. At closure, re-evaluate the ordinary rules, including those whose exit conditions differ from their entry. Apply this arbitration rule to every country/region pair of the catalogue. Inventory its competing strategies before enabling. Several simultaneous operations in one theatre share the same regional block. |

## 5. Reading the catalogue · Husky

| Contribution | Air over the targets | Seas touching the amphibious beaches |
|---|---|---|
| **DERIVED** — United Kingdom, `.47`, infantry and armour waves | 238, **Southern Italy**, shared by the waves and the paratroopers | 29, Strait of Sicily, and 218, Ionian Sea. Province 4014 touches both. The provinces of the northern paradrop wave must not add a British naval mission in 169. |
| **DERIVED** — United States, `.5`, infantry and armour waves | 238, including the two provinces of the paradrop wave | 29 and 169, Tyrrhenian Sea. Province 7059 touches both. |

**DERIVED** — Computed by linking the provinces of both events to the regions and pixel contacts of the WA map. The launch test in sea 29 stays a separate condition. The air objective also covers the Italian mainland. Check in game its occupation from each country's point of view before concluding that the engine opens a bombing mission there. [British waves](../events/WA_AI_invasions.txt#L3960) · [American waves](../events/WA_AI_invasions.txt#L4419) · [Region 238](<../map/strategicregions/238-Southern Italy.txt#L4>) · [Adjacency method](../tools/gen/gen_naval_sea_control.py#L93)

## 6. Validation and delivery order

### Prerequisite · Fix the wave provinces

| Event | Change in the invasion script | Expected check |
|---|---|---|
| Legazpi `.14` | **ASSUMED** — Replace `4337` with `4377` as the second beach of state 624. The corrected digit is a guess at the original intent. | **MEASURED** — 4377 belongs to 624 and touches 4228, the first beach. Check both beaches at division creation and recompute their adjacent seas. The expected air priority is 160 (Philippines). [Wave](../events/WA_AI_invasions.txt#L1446) · [State 624](<../history/states/624-Central islands.txt#L38>) · [Adjacency](../common/scripted_effects/WA_AI_MAP_province_connections.txt#L16900) |
| Sumatra `.28` | **ASSUMED** — Replace `10502` with `10522` in the paradrop wave only. | **MEASURED** — 10522 belongs to state 672 and touches Medan (4652). Check that the paradrop contributes to air region 187 and that seas 72 and 335 come from the amphibious beaches. [Wave](../events/WA_AI_invasions.txt#L2754) · [State 672](../history/states/672-Sumatra.txt#L86) · [Adjacency](../common/scripted_effects/WA_AI_MAP_province_connections.txt#L18158) |
| Weserübung `.3` | **DERIVED** — Split the mixed wave into two spawn calls. Assign 3034 to state 144 and 3145 to state 878 (Troms). Reset the province list between the calls. | Check the same template and the same number of divisions per province for both calls. The expected air list becomes **11, 191 and 297**. [Wave](../events/WA_AI_invasions.txt#L404) · [State 144](../history/states/144-Nord-Norge.txt#L32) · [State 878](../history/states/878-Troms.txt#L35) |
| Timor `.41` | **DERIVED** — In the second wave, replace state 667 with **1108** for provinces 1355 and 4358. The first wave uses state 721. | Check both lists separately and find seas 92 and 93 and air region 158 for the whole operation. [Waves](../events/WA_AI_invasions.txt#L2986) · [State 1108](<../history/states/1108-Indonesian Timor.txt#L24>) |
| British Shingle `.33` · when re-enabled | **DERIVED** — For infantry then armour, split the mixed wave between state 2 (11846 and 6862) and state 856 (13257 and 13259). Restore state 2 for the next wave on 923. | When re-enabled, check that each province receives the planned strength once per template. [Commented waves](../events/WA_AI_invasions.txt#L3630) · [State 856](../history/states/856-Rome.txt#L30) |

Before hooking the support, check the ownership of the five corrected provinces of the active events, then regenerate the catalogue from the corrected waves. For each split wave, compare strength per province and equipment and manpower costs before and after the split. Postpone the Shingle check until it is re-enabled.

### Support integration

| Step | Pass criterion |
|---|---|
| 1 · Catalogue and map | Reproduce every catalogue row for the five launchers. Check the additional contributions of the countries that have waves, the 74 direct entries, the four variants and the filtered province lists. For D-Day, only the drawn variant produces requests. The west-coast variant `.95` covers air regions 20 and 290 (**DERIVED** from the provinces of the [event](../events/WA_AI_invasions.txt#L8574) and the map). For Market Garden, all paradrop, publish air 5 only. [Event](../events/WA_AI_invasions.txt#L6641) |
| 2 · Script contract | Provide `WA_TEST_explain_landing_support` (console diagnosis) exposing operation, phase, country, variant, regions, reason for activation or refusal and competing strategies. Check retry, cancellation, two operations on the same region, two separate theatres, change of controller, human player and save/reload. Compare launch dates and conditions with support disabled. Run the layer and constants checks on the new code. |
| 3 · Husky experiment | From the same save before D−28, compare control, navy only, air only, then both. At opening, after the AIs re-evaluate, just before the landing and after closure, record per country and region the active strategies and their value. In `imgui show ai_navy`, read objective, base, assigned forces and mission. In the air region's AI view, read type, importance and bomber/fighter demand. Check squadrons, their missions and range on the map. [Reading the air view](../.claude/skills/wa-engine-decompile/references/known-entry-points.md#L222) |
| 4 · Campaign acceptance | In an eligible case with means available, observe **before** the first wave a naval objective with ships in the requested seas and bombers with fighters on mission over the land region. Compare dominance and air superiority with the control at the same date. Record separately a zone already dominated, a priority alone, a request without planes and a failed superiority. After closure, the contributions disappear; other operations and theatre protections follow their own rules. |
| 5 · Integration coverage | The hook uses the whole active catalogue. For in-game validation, sample Husky, one D-Day variant, a branching Japanese operation, an island without a bombing target, a paradrop and two simultaneous operations. Check in particular fighters moving away from home defence and ships moving away from convoy escort. A `WA_TLM_*` save probe can count open and closed requests. Only fleet, mission and control observations establish the military result. [Telemetry rules](WA_TLM_TELEMETRY_SYSTEM.md#L196) |

**ASSUMED** — The D−28 delay and the proposed air weight will be enough to produce a gain before the landing with a campaign's ordinary bases and forces. Measure both parameters in several theatres before generalising their values.

## 7. Implementation

**MEASURED** — The generator reads 78 reachable operations (74 direct calls, 4 D-Day variants) and 90 country/branch groups. It reproduces the catalogue's 88 operation–country pairs, with Weserübung also getting air region 191 after its fix. `--check` exits 0.

| Piece | File | Role |
|---|---|---|
| Generator | [`gen_ai_landing_support.py`](../tools/gen/gen_ai_landing_support.py) | `--dry-run` / `--write` / `--check`. Reads the KDE calendar, the events and the map. Refuses a province outside the declared state, an unrecognised wave branch, a skipped wave, a naval dominance writer without `abort_when_not_enabled`, and an unconditional negative air writer. |
| Deadlines | `WA_AI_LANDING_support_generated.txt` (effects); [`WA_AI_LANDING_support.txt`](../common/scripted_effects/WA_AI_LANDING_support.txt) keeps only `set_horizon` | One `WA_AI_LANDING_begin_<op>` / `_finish_<op>` per operation and one `WA_AI_LANDING_retry_<op>_<days>` per retry delay used in the events (HOI4 scripted effects take no `$PARAM$`). Each retry records the real deadline (7 days, 60 days for `.96`) and schedules the event. The generator refuses an event without exactly one begin and one finish call. |
| Initial windows | `WA_AI_CONFIG.txt`, block `BEGIN/END generated landing support windows` | One `WA_AI_CONFIG_landing_window_<date>` window per calendar date: used while the deadline is not yet recorded (a January operation prepared in December, an old save). |
| Requests | `WA_AI_LANDING_support_generated.txt` (effects and triggers) | `WA_AI_LANDING_refresh_<op>` weekly on the launcher (`on_weekly_<TAG>`, `common/on_actions/WA_AI_LANDING_support_generated.txt`) and at the end of each attempt. An 8-day `claim_<op>_<group>` flag on each landing country; an ally that lands must pass `WA_AI_LANDING_can_support_partner`. |
| Strategies | `WA_AI_NAVAL_DEFAULT_landing_support_generated.txt` (48 seas), `WA_AI_MILITARY_DEFAULT_AIR_landing_support_generated.txt` (39 regions) | `naval_dominance` 100 and `strategic_air_importance` +100,000, one per region, union of all requests. A dominance already provided by an existing rule is not doubled. |
| Air arbitration | same air file, `landing_lift_*` blocks | Each negative writer on a requested region is cancelled (opposite value) for the beneficiary only, while it can be armed. `home_only` writers (small Allied air force) are never lifted: the air request is refused on their regions while they can be armed. |
| Harness | `WA_TEST_explain_landing_support_generated.txt`, [`wa_test_explain_landing_support.txt`](../events/wa_test_explain_landing_support.txt), interpreter `landing` in `tools/read_harness_log.py` | `tag <country>` then `event wa_explain_landing.1`, or `.2` for every launcher and claimant. Log per operation (window, eligibility) and per region (request, decision, lifts). |

| Parameter | Value | Status |
|---|---|---|
| Opening | D−28 (`constant:wa_ai_landing_support.window.lead_days`) | **ASSUMED** — to calibrate (§3). |
| Naval dominance | 100 (generator constant `DOMINANCE`) | **ASSUMED** — value of the existing rules. |
| Air priority | +100,000 (`AIR_PRIORITY`) | **ASSUMED** — to measure (§6, step 3). |
| Naval capability | at least one surface ship (`@WA_AI_LANDING_SURFACE_SHIPS_ABOVE = 0`, single reading file) | **DERIVED** — `constant:` is not validated inside `has_navy_size`: local `@` constant. |
| Air capability | deployed fighters and bombers (strategic or tactical) | **DERIVED** from the engine survey, §4. |

### Air arbitration · choice and balance

**DERIVED** — §4 proposed suspending the competing line for the beneficiary. The implementation adds an opposite block (a "lift") next to each negative writer, without changing those writers. Mine covers that proposal because, when the writer is armed, the sum is identical; it avoids rewriting 11 blocks in two faction files (principle 3, additive change). Its cost is an overshoot when a latching writer (`abort` without `abort_when_not_enabled`) is not disarmed but was never armed.

| Region 238, United Kingdom before Husky | Existing writers | Support + lifts | Net |
|---|---|---|---|
| Italian blackout armed, `avoid_italy_no_foothold` armed | −150,000 −20,000 | +100,000 +150,000 +20,000 | **+100,000** |
| Italian blackout disarmed (`abort` true) | −20,000 | +100,000 +20,000 | **+100,000** |
| Blackout allowed, not disarmed, never armed | −20,000 | +100,000 +150,000 +20,000 | **+250,000** (overshoot) |
| Small air force at home, can be armed | −300,000 (and others) | request refused, no lift | unchanged |

**DERIVED** — The maximum overshoot stays below the Battle of Britain (+500,000); its effect on the global share of planes against D-Day (+200,000, other regions) is **ASSUMED**, to read in the Husky trial.

**DERIVED** — The Italian blackout releases when the coalition reaches a raid force (`allies_bombers_reach_raid_force`). The lift bypasses it with a weaker test (fighters + at least one bomber) because the imminent landing itself creates the reason to fight over the target: fighter cover over the beaches. Without usable bombers, the bombing mission creates no demand and the priority has no effect (engine survey, §4).

**Binding.** The lifts copy the writers' values and conditions at generation time. Any change to a negative writer or a `naval_dominance` writer requires `gen_ai_landing_support.py --check` (validation-matrix row in `AGENTS.md`).
