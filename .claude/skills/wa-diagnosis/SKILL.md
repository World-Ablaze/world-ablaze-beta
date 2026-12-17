---
name: wa-diagnosis
description: Diagnose a World Ablaze symptom. Distinguish a mod decision, a compiled mechanism, an interaction and an unresolved incident. Use for questions about why a campaign or AI action happened.
---

# Diagnosis by question

Give the verdict first. Keep the evidence below in a short table or a linked report.
Use **MEASURED**, **DERIVED** and **ASSUMED** for each claim. Check competing explanations.

| Question | Required evidence |
| --- | --- |
| What happened? | Symptom, measurement, command, date, campaign, machine, game version, mod revision and relevant DLC. |
| What did WA ask for? | Saved inputs, decision and failing term or positive control, trigger schedule and source line. A mod cause requires an editable line. |
| Which mechanism could explain it? | Consult the installed documentation, then choose the observation or matched binary lookup that separates the alternatives. Record the caller and condition. |
| Did that path explain this incident? | Match the state and show the discriminating experiment. State what could refute the conclusion. |

For a mechanism-only question, describe its scope and avoid claiming that a campaign took that path.
For an incident give **mod**, **engine**, **interaction** or **INCOMPLETE DIAGNOSIS**. If evidence
is missing, name the gap and next discriminating measurement. An engine cause needs the four
checks in `wa-engine-decompile`, even when no mod edit is appropriate. Interaction requires both
chains. For a variable effect use two unchanged baselines on the same build and at least two
dates per variant. If the spread covers the difference, label the causal interpretation **ASSUMED**.

## Techniques
### Competing hypotheses, one killing measurement each

Write 3–5 candidate causes **before** measuring. For each, name the single measurement that kills
*that one alone*. Then measure once.

A hypothesis with no killing measurement is not a hypothesis, it is a preference — and a
measurement that would be consistent with three of your five candidates has not narrowed anything.
(2026-08-17: the convoy hypothesis was refuted cleanly in one pass this way, against four rivals.)

### The positive control

Before reading a zero as "the mechanism is broken", prove the mechanism can produce a non-zero
*somewhere* in the same campaign.

(2026-08-17, expeditionary forces: checking that the engine **does** lend divisions elsewhere —
SIK→SOV, ITL→ITA — turned an ambiguous zero into a solid negative.) A zero with no positive
control cannot distinguish "broken" from "never asked", and those need opposite fixes.

### The closure test

Whenever you split a whole into buckets, find the identity that must hold and check it.

`plans.py --where` totalled per state must equal `army`'s deployed count. If it does not, the
attribution is wrong whatever the rows say — two independent agents published a wrong division
attribution before this test caught it. Find the identity **before** you trust the split.

### Naming the rival

For any reading that supports a conclusion, ask: *what else would produce exactly this reading?*

The recurring rivals in this repo: a second code path doing the same work (a building that also
reaches the queue through priority construction), a **frozen gauge** (a WA_TLM value stops updating
when its condition closes and keeps its last number forever — `savegame.py tlm` now prints
`FROZEN Nmo`), a counter that counts something other than what its name suggests (`random_item`
counts per *target*, not per decision, and is not a firing count at all).

A conclusion with no named rival is a conclusion that was never tested.

### Watching an AI country - `observe`, never `tag`

The owner watches an AI country with the console command `observe` (observer mode: no country is
controlled, every country's tabs are browsable). **Not `tag <TAG>`.** Never write a repro, a
technique or a "to reproduce, switch to GER" instruction around tagging in.

The two are not equivalent, because `tag` makes that country `is_ai = no` for the rest of the
session. Everything gated on `is_ai` flips with it:

| | under `observe` | after `tag GER` |
| --- | --- | --- |
| `is_ai` for the watched country | `yes` - unchanged | `no` |
| Player-only maintenance (`limit = { is_ai = no }` on_weekly branches) | stays off | **arms on that country and can change its state** |
| AI-only decisions (`hidden_trigger = { is_ai = yes }`) | keep firing | stop firing |

So a reading taken after a `tag` is a reading of a country the mod no longer treats as AI. Two
consequences that have both already bitten:

- **A UI panel that "shows wrong numbers for the AI" is usually not a UI bug.** It is a value whose
  only writer sits behind `is_ai = no`, so it was seeded at `on_startup` and never refreshed. The
  refinery panel is the worked example: `common/on_actions/100_wa_on_actions.txt` seeds five
  variables per resource for `every_country` in `on_startup`, refreshes them weekly only under
  `limit = { is_ai = no }`, while the AI's real refineries move through the `*_shortage_ai` /
  `reactivate_*_ai` decisions of `common/decisions/_economy_fatigue.txt`, which write none of them.
- **`tag` can be destructive, not just inert.** When a player-only branch reconciles reality to a
  stored target, tagging in hands it a target frozen at 1936 and it enforces it.

`tag` remains legitimate where the owner accepts becoming that country - the two `imgui` windows
below are written that way. Whether they also work under `observe` is **ASSUMED**, unverified.

### The live AI-strategy window - ask the running game which blocks are armed

Rung 4 ("which block armed?") has no answer in a savegame: the save serialises `ai_strategy`
entries as unnamed numeric type codes with no code-to-name map. That dead end sent several sessions
straight to an ASSUMED box. **The running game has the map.** Owner-only, local, requires the debug
build's console:

```
tag ENG
imgui show ai-strategy
```

It opens an **Ai Strategy** window with two panels:

| Panel | What it gives | What it establishes |
| --- | --- | --- |
| **Active strategies** | the flat list of every `ai_strategy` block currently ENABLED for that country, **by its script name** (`WA_AI_MILITARY_ENG_east_africa_delegated_FRONT`, `WA_AI_MILITARY_INV_reserved_scripted_target`, …) | Whether the script is armed |
| per-type trees (`front_unit_request: 28`, `invade`, `garrison`, `area_priority`, …) | one row per active ENTRY: `Token` / `Target` / **`Weighted Value`** | The values held by the engine |

Four rules for using it, each of which is how it gets misread:

1. **A name in "Active strategies" proves the block's `allowed`+`enable` passed. It proves nothing
   about a `country_trigger` or `state_trigger` INSIDE the payload** — those are evaluated later, per
   candidate. A reserved-target block can be listed and still match nothing.
2. **The per-type table lists entries, not per-area totals.** Several rows can belong to the same
   `area =` and the window does not sum them — and per rule 3 it is an open question whether the
   *engine* sums them either. Do not read a row as "the bid for that area".
3. **`Target` is not the area id.** Calibrated 2026-08-24 against ENG at 1940.11.1 (`db5029c2`),
   28 of 28 rows reconciled to a `file:line`, zero ambiguity:
   - When the entry sets `target = <name>`, Target holds that resolved value (`target = italy` → 8,
     the ai_area load index).
   - Otherwise — `area =` / `tag =` / `state =` / `strategic_region =` / `state_trigger` — Target
     holds an **auto handle equal to the entry's load position** among `front_unit_request` +
     `front_control` + `invasion_unit_request` entries only. Other types interleaved in the same file
     consume no id. One constant base reproduces every row. **The base is BUILD-SPECIFIC and shifts
     whenever any earlier-loading file gains or loses a counted entry** — the 2026-08-24 deletion of
     `africa_war_3` (2 `front_control` entries) moved every handle. Recorded values (ENG_FRONT 102,
     archetypes 736, ALLIES_FRONT 779) are calibration snapshots, NOT constants; a NEP window at
     1942.2 reconciled **9/9 at a single base of 183 for the whole folder**. **Always re-solve, and
     do it mechanically:** enumerate the three counted types across `common/ai_strategy/*.txt` in
     alphabetical load order, then score every candidate base by how many observed (Target, Weighted
     Value) pairs land on an entry carrying that value. A correct base is unambiguous — 9/9 against a
     runner-up at 6/9 with value mismatches — and consecutive entries of one block landing on
     consecutive Targets corroborates it.
   - `Token` is 0 throughout because WA never sets `id` on these entries.

   **The consequence is bigger than the decode.** Four entries all targeting `area = north_africa`
   land on four DIFFERENT Targets (120, 123, 134, 781). If Target is the engine's aggregation key,
   then entries sharing an `area =` are **not** summed per area, and the net-bid arithmetic this repo
   does everywhere ("+75 −40 −20 +10 = +25 for north_africa") is not what the engine computes.
   **ASSUMED, unresolved** — the window shows a struct field, which need not be the arbitration key.
   Settle it before tuning any `front_unit_request` value: it decides whether the lever is a sum or a
   set of independent entries.

4. **`target =` on a `front_unit_request` is undocumented and vanilla never uses it.**
   The game install's `common/ai_strategy/_documentation.md` (install path, not in this repo) lists
   exactly six targeting fields for this type — `tag`,
   `state`, `strategic_region`, `area`, `country_trigger`, `state_trigger` — and `target` is
   documented only for `build_building`, where it is "treated as province". Zero of the install's 49
   vanilla `common/ai_strategy/*.txt` files use it here; WA uses it in **18 entries** (CAN_FRONT 8,
   ALLIES_FRONT 8, ENG_FRONT 2). The window proves the engine parses and resolves it (those rows
   carry area indices, not auto handles); it does not prove the front code reads it. Treat those 18
   entries as **unverified** until an A/B says otherwise.

It settled in one screenshot what a four-save campaign extraction could not: whether ENG's East-Africa
stand-down was armed (it was), which left cross-AREA `front_unit_request` ordering as the sole
surviving hypothesis. **MEASURED** in the binary, not inferred: the literals `Active strategies` and
`Weighted Value` each occur exactly once in `hoi4.exe`, against a control string that occurs zero
times — the window is native engine, not a mod artefact.

Limits, stated plainly: it is **owner-run only** (an agent cannot open it), it shows **one country at
the current instant** — no history, no cross-save trend — and it is a screenshot, so what reaches a
session is whatever the owner captured. It replaces neither `savegame.py` (trends, every country) nor
a `WA_TEST_*` harness (repeatable, logged). Ask for it when the blocking question is *"is this block
armed right now"* or *"what value does the engine actually hold"*.

### The live AIFC window - is the engine actually launching a concentrated push

Sibling window, same owner-run rules, a different question. `ai-strategy` answers *"is the block
armed"* and this one answers *"did the engine turn the armed AIFC strategies into a live
push, on which front, with how many units"* — the arbitration itself, which is engine-runtime and
never in a save.

```
tag ENG
imgui show ai_force_concentration
```

One row per front: `AIFC score=N, Front <n> rawFrontId=<id>, sectionId=<id> <enemy>`. Expand the top
row for the detail block: `2 enemies`, `Should receive N units`, `N assigned units`, `Army N led by
<leader>`, `Freshness: <f>`, and `7 strategic Targets` with per-target scores and costs (supply-hub
/ naval-base targets). A row expanded with a `=>` marker and a filled detail block is a front with a
LIVE plan; the rest are scored candidates.

| Field | Meaning | In a save? |
| --- | --- | --- |
| `=>` active-plan marker + detail block | this front has a running push | **YES** — the `ai` section carries one `force_concentration_target={ target from progress }` block per active push; `aifc.py` prints it as `active push` |
| `Freshness: <f>` | how long the plan has been running | **YES** — the block's `progress` field, byte-equal (verified 41.94396, 2026-11) |
| `rawFrontId` / `sectionId` | the front's engine identity | **YES, indirectly** — the push order's type-2 `order_instance` carries `root_front={id=<rawFrontId>}` / `root_section=<sectionId>` |
| `AIFC score` per front | the arbitration ranking | **NO** — recomputed per tick, never serialised (searched, not found) |
| `Should receive` / `N assigned units` | the concentration mass target and fill | **NO** — only inferable as the assigned army's division count (`plans.py --armies`), the outcome not the target |
| `7 strategic Targets` + scores | the engine's objective list inside the push | **NO** — engine-recomputed each `AIFC_UPDATE_FREQUENCY_DAYS` (5) |

The diagnostic split this opens: **sector armed + no active push** (WA's arrays are set, `aifc.py`
shows a corridor, but this window shows no `=>` row and the save shows no
`force_concentration_target`) means the engine is declining to mass — look at
`force_concentration_factor` (is a posture brake at -100?), at whether the front has any
*non-essential* surplus to pull, and at `AIFC_MAX_NR_FRONTS` (4) competition. **Sector armed + active
push** but the corridor unmanned means the push exists but is losing or starved — `plans.py
--where` and `control`. Verified 2026-11: USA held an active push on Gabès (Army 9, 3 units) while
ENG, with a live WA sector on Suez, had **zero** active push — the gap this window exists to see.

Same limits as technique 5: owner-run, one country, one instant, a screenshot. The save-side half
(`active push` in `aifc.py`) is what carries it into a cross-save trend.

## Evidence and handoff

For engine internals run `python tools/wa.py engine` and follow `wa-engine-reference` and
`wa-engine-decompile`. A stale address cannot prove a current decision. A field interpretation
is **DERIVED** until named. A static branch cannot establish observed frequency. Keep decompiled
code local. A subagent reports the same evidence and labels. Do not upgrade a claim in transit.
Link the detailed evidence, record durable lessons and attach verification to the owning subject.

## Routing

| You need | Go to |
| --- | --- |
| To read the state in a savegame | skill `wa-savegame-analysis` |
| To watch an AI country live | ask the owner for `observe` - never `tag`; see the `observe`/`tag` section |
| To learn which `ai_strategy` blocks are armed / what values the engine holds | ask the owner for `imgui show ai-strategy` |
| To learn whether the engine is actually launching an AIFC push, on which front, with what mass | ask the owner for `imgui show ai_force_concentration`; the save-side half is `aifc.py`'s `active push` line |
| To know which WA system owns the decision | skill `wa-ai-systems`, then `documentation/AGENT_REFERENCE.md` |
| To investigate a compiled mechanism | skills `wa-engine-reference` and `wa-engine-decompile` |
| To check the cause is not one already known | subagent `wa-lessons-reviewer` |
| To record the result | skill `wa-campaign-checklist` (probe) or `wa-lessons-learned` (rule) |
