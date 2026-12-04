# Known entry points in hoi4.exe

**Valid ONLY for the binary named in the header of each table.** Ghidra's `FUN_<address>` names
are addresses, and every game patch moves them. After an update, find the same function again from
its anchor string or its RTTI class (the "Anchor" column), never from the old address.

These are addresses and behaviour descriptions only. Decompiled code never goes into this file.

## Naval AI - hoi4.exe 1.20.1.0 (sha256 `b6eac19f…e432`), mapped 2026-12-04

| Address | What it is | Anchor | Label |
| --- | --- | --- | --- |
| `FUN_141ba73b0` | imgui "Naval AI" debug window (`imgui show ai_navy`). It reads the AI navy structures directly, which makes it the place to learn what each field means. | string `"Naval AI"` at `142abb348` | MEASURED |
| `FUN_141ba73b0`, the `AI Type` column | The engine-side task-force type labels | strings at `142ab9c30` and following | MEASURED |
| `FUN_141afb400` | Task-force tracker build and fleet organiser (one pass per AI country) | called next to `FUN_141aff460` | MEASURED (subagent) |
| `FUN_141aff460` → `FUN_141afd4a0` | Objective assignment pass | — | MEASURED |
| `FUN_141afd4a0` | The "no Patrol" short-circuit (see below) | — | MEASURED |
| `FUN_141afecb0` | Sends task forces left without an objective to mission 0 (Hold) and gathers them into one fleet | called at the end of `FUN_141afd4a0` | MEASURED (subagent) |
| `FUN_141b03800` | Moves a task force whose composition is no longer in the template map to reserve (`CSetAsReserveFleetCommand`) | — | MEASURED (subagent) |
| `FUN_141afe4f0` | Merges a task force whose ships no longer satisfy its template into the reserve fleet | — | MEASURED (subagent) |
| `FUN_141b02ac0` | Deletes a task force with 0 ships, then skips the whole tracker update for that day | `CDeleteUnitCommand` | MEASURED (subagent) |
| `142b2b1d8` … `142b2b6e8` | vftables of the `NAiNavalGoals::C*Objective` classes. Each objective type id is read from slot `+0x28`. | RTTI | MEASURED |
| `142b0a9f8` | vftable of `NAiNavalGoals::CObjective` (the base class) | RTTI | MEASURED |
| `FUN_1407a4b20` / `FUN_1407834d0` | Reader and getter of the define `NAI.AI_TASKFORCE_REQUIRED_RESERVE_RATIO` | string `"AI_TASKFORCE_REQUIRED_RESERVE_RATIO"` | MEASURED |

### The engine's task-force AI type enum

| Value | Type |
| --- | --- |
| 0 | Hold |
| 1 | Patrol |
| 2 | Strike Force |
| 3 | Convoy Raiding |
| 4 | Convoy Escort |
| 5 | Mines Planting |
| 6 | Mines Sweeping |
| 7 | Training |
| 8 | Reserve Fleet |
| 9 | Naval Invasion Support |

**MEASURED**: the switch in `FUN_141ba73b0`.

### Objective type ids

| Id | Objective |
| --- | --- |
| `0x4164` | coast_defense |
| `0x4166` | convoy_protection |
| `0x27e2` | naval_dominance |
| `0x2fba` | training |
| `0x4172` | invasion_support |

**MEASURED** by the subagent, from the objective vftables.

### Tracker entry layout

Each tracker entry is 0x20 bytes:

| Offset | Field |
| --- | --- |
| `+0x14` | AI type |
| `+0x18` | objective pointer |

A task force's own mission is stored at `TF+0x374`; a value of 8 means reserve.

**MEASURED**, spot-checked in `FUN_141afd4a0`.

### Behaviour already established: the "no Patrol" short-circuit

**MEASURED** (`FUN_141afd4a0`): the assignment pass checks whether any non-reserve task force has AI type 1 (Patrol). When none does, and a Strike Force plus a coast_defense objective both exist, it:

1. puts that one strike force on the coast_defense objective;
2. returns at once.

That return skips three things:

- every other objective;
- clearing the objective pointers;
- the Hold command for unused task forces.

**DERIVED**: the bypass repeats on every pass while no Patrol task force exists. Every other task force then sits with no order and outside the reserve.

**Owner check**: in `imgui show ai_navy`, look at the Taskforces tab and its `AI Type` column.

## Naval AI - region reachability (hoi4.exe 1.20.1.0, same binary), mapped 2026-12-04

Question answered: does the naval AI know that a task force cannot reach an objective (a closed sea such as the Black Sea in wartime)? **No.** Nothing on the assignment path reads where the task force is.

| Address | What it is | Anchor | Label |
| --- | --- | --- | --- |
| `FUN_141affe20` | Staffs one objective: collects eligible TFs, selects them, then sets the fleet's home base | called 3x from `FUN_141afd4a0` | MEASURED |
| `FUN_141afd240` | TF eligibility filter for an objective: valid, not reserve (mission 8), AI type matches, template filter, then a RANGE test on the objective's regions | callers `141affe20`, `141aff720` | MEASURED |
| `FUN_140f1fe80` | Range test: distance from the country's (and, with flag 1, allies') nearest naval base to the region, against half the TF's range. The TF's own position is not an input. | called by `141afd240` | MEASURED |
| `FUN_141affba0` + `FUN_141af8740` | Selection: sorted by TF `+0x4a8` and fuel cost (`FUN_140c8e6c0`), taken while the fuel budget lasts. No position term. | — | MEASURED |
| `FUN_141f4c8a0` → `FUN_141f50750` | Picks the objective's naval base: own bases (then allied) scored by max distance to the objective's regions, level < 3 x0.8. Logs `"Did not find any relevant naval b..."` when none. | string | MEASURED |
| end of `FUN_141affe20` | Issues `CSetFleetHomeBaseCommand` (`FUN_1413e2c60`) when the fleet's base differs from the picked base | RTTI | MEASURED |
| `FUN_140ef1040` / `FUN_140f27070` | Region-to-region distance = lookup in a ushort triangular matrix at map `+0x2a8` (index map `+0x2c0`) | — | MEASURED |
| `FUN_140ab0770` | Builds that matrix. Only caller chain: `FUN_140ab63a0` ← `FUN_14018d970` (InitMap, loading step `"PRECALC_NAVAL_DIST"`). Computed once at map load. | string `"PRECALC_NAVAL_DIST"` | MEASURED |
| `FUN_140c59630` | Unit movement: `"Cancel movement: strait blocked."` - the only place the dynamic strait block was seen to act | string | MEASURED (string ref only) |

**DERIVED**: a load-time matrix cannot know wartime strait control, so a Baltic TF scores as able to serve a Black Sea objective whenever the country owns a base there (Sevastopol); the AI then rebases the fleet to that base and the movement layer cancels the voyage at the strait. Nothing on the AI side records the failure, so the same assignment is re-issued on the next pass. **ASSUMED**: re-issue frequency (pass cadence not read).

## Naval AI - objective generation (hoi4.exe 1.20.1.0, same binary), mapped 2026-12-04

Script (`common/ai_navy/goals/`) sets only each goal's priority range and `available_for`/`blocked_for`; WHICH objectives exist and their importance are engine-side. Each type has an `NAiNavalGoals::CObjectiveTypeTracker<T>` (vftables `142b0abb0`…`142b0acd0`): slot 1 drops objectives whose validity method fails, calls the type's generator, then refreshes every objective.

| Address | What it is | Label |
| --- | --- | --- |
| `FUN_1420125e0` | coast_defense generator. For each contiguous controlled land area of the country (country `+0x548`, `CControllerArea`), splits its adjacent sea regions into clusters (`SplitAreaToRegionClusters`, flood fill over the static strategic-region neighbour list, `FUN_142012460`), one objective per cluster; flag "area holds the capital" passed in | MEASURED (RTTI lambda name) |
| `FUN_14207e170` | CCoastDefenseObjective constructor; picks the objective's base at creation (`FUN_141f4cc60` → `FUN_141f50750`) | MEASURED |
| `FUN_14207e530` | coast_defense importance: `naval_dominance` ai_strategy value / 100 if it names a region of the cluster; else 1.0 (capital area and `FUN_141f4cbd0` true) / 0.1 (capital area) / 0 (any other area) | MEASURED (constants read from .rdata) |
| `FUN_14207e800` | coast_defense requirement: 1 Patrol TF, up to 3 (one per region) when `FUN_141f4cbd0`; adds a Strike Force when a summed enemy figure > 10 | MEASURED; meaning of `FUN_141f4cbd0` ASSUMED (threat) |
| `FUN_14207e9a0` | coast_defense region refresh: drops regions whose access level for the country is 2 (Blocked) | MEASURED |
| `FUN_140f1d680` | country naval region access level, byte array country `+0xb0` by region index: 0 Allowed, 1 Avoid, 2 Blocked | MEASURED (tooltip keys `NAVAL_REGION_ACCESS_*`) |
| `FUN_1413a7b90` | AI sets its own access levels each pass: an ai_strategy of type id `0x2a` per region (>0 Avoid, ≥500 Blocked) and a per-region threat counter against `NAI.REGION_THREAT_LEVEL_TO_AVOID_REGION` / `_TO_BLOCK_REGION`, then `CSetNavalRegionAccessCommand` | MEASURED; `0x2a` = `naval_avoid_region` DERIVED |
| `FUN_1420142d0` | naval_dominance generator: one objective per `naval_dominance` ai_strategy entry with value > 0 (id = AI area or region) | MEASURED |
| `FUN_142012ae0` | convoy_protection generator: one objective per route of the global route list the country uses | MEASURED; "route" DERIVED |

### CNavalDominanceObjective methods (vftable `142b2b5e8`)

| Address | What it does | Label |
| --- | --- | --- |
| `FUN_142082b30` (slot 1, validity) | Valid while the `naval_dominance` strategy entry (strategy type id `0x6b`) still has value > 0 AND `FUN_141f4cc40`: region list non-empty and a base was found | MEASURED |
| `FUN_142082780` (slot 2, importance) | strategy value / 100 | MEASURED |
| `FUN_1420825c0` (slot 4) | Patrol mission; TF count scaled by enemy strength in the regions (`FUN_141f50af0`) | MEASURED; "enemy strength" ASSUMED |
| `FUN_1420809c0` (slot 8) | adds a Strike Force when `FUN_141f4cbd0` | MEASURED |
| `FUN_1420827a0` (slot 10) | regions = the AI area's (or the single region) minus access level 2 (Blocked) | MEASURED |
| `FUN_141f4cc60` (all objectives) | refresh: rebuild regions, pick base (`FUN_141f50750`, own then allied); objective `+0x2c` = base id or -1 | MEASURED |

## `is_ai` trigger and country controllers - hoi4.exe 1.20.1.0, mapped 2026-12-04

| Address | What it is | Anchor | Label |
| --- | --- | --- | --- |
| `1428154e8` | `CIsAITrigger` vftable; slot 22 = evaluate | RTTI | MEASURED |
| `FUN_1403f8b50` | `is_ai` evaluate: true for `is_ai = yes` when the country is AI OR the global `human_ai` flag is set; true for `is_ai = no` only when the country is human AND the flag is clear | vftable slot 22 | MEASURED |
| `FUN_1401f8600` | Country is AI = `_CountryControllersEnable[tag]` set AND `_HumanControllersCount[tag] == 0` (gamestate `+0x370` / `+0x388`) | assert `"_HumanControllersCount[ TagIndex ] >= 0"` | MEASURED |
| `DAT_1433e3f29` | Global "human_ai" flag, set by the launch arguments `-ai_testing`, `-hands_off`, `-mr_hands_off`, `-human_ai` (`FUN_140126650`) | memcmp strings | MEASURED |
| `FUN_1401f04d0` / `FUN_140201960` / `FUN_140201480` | Set AI-enable flag / decrement / zero the human-controller count of a tag | asserts naming the two arrays | MEASURED |
| Writers of controller state | only commands: `CSetCountryControllerCommand`, `CSetCountryControllerTypeCommand`, `CChangeCountryControllerCommand`, `CAddHumanCommand`, `CRemovePlayerCommand`, and `CPostHotJoinCommand` (`FUN_1401e2820`, "Applying country controllers": all tags AI, then re-applies humans) | vftable slot 10 of each | MEASURED (callers of the setters) |
| `FUN_1401ae750` | ResetGame: loads `CHistoryDataBase`, then "Executing HistoryEntries" (history files' effects run here) | log strings `"Resetting game"`, `"Executing HistoryEntries. Time: "` | MEASURED |
| `FUN_1406c7640` | ResetGame wrapper; callers: `CSelectBookmarkCommand`, `CSetDLCsCommand`, `CFrontEndIdler` slot 11, `CInGameIdler` slot 105 | vftables | MEASURED |
| `FUN_1416e18a0` | `CStartGameCommand` execute (the Play button): clears a gamestate flag and hands off to the session object; does not call ResetGame directly | vftable slot 10 | MEASURED (direct callees only) |

## AI production "Need Equipment" - hoi4.exe 1.20.1.0, mapped 2026-12-04

The imgui production window shows one row per archetype: `Archetype | Need Equipment | Needed Factories | Assigned Factories`. "Need Equipment" is a per-archetype double array, built by the passes below in this order.

| Address | What it is | Anchor | Label |
| --- | --- | --- | --- |
| `FUN_141b84950` | imgui production window, archetype table (strategy rows listed by the archetype's `ai_type`) | strings `"Need Equipment"`, `"Needed Factories"` | MEASURED |
| `FUN_141b85180` | the same window, AI-role table (`"Best variant for role: %s %s (%s)"`) | string `"AI Role"` | MEASURED |
| `FUN_1413a7700` | Builds the need array: base pass, then additive and multiplicative passes | sole caller of `FUN_141c2bd60` | MEASURED |
| `FUN_141c2bd60` | Base pass. Land archetype: need = demand - stockpile (clamped at 0). Air archetype: need = `build_airplane` for its `ai_type`, or 0 when there is no air demand at all. For a carrier-capable archetype (flag at `+0x448`), it is then multiplied by `clamp(1 + BOOST * (1 - x / BUFFER), 0, 1 + BOOST)`. Here x = (have - target) / target, clamped at >= 0. target = total carrier deck capacity * this archetype's weight share. have = stockpile + equipment in the country's air wings | reads `PRODUCTION_CARRIER_PLANE_BUFFER_RATIO` (`DAT_1433eb7e0`) and `..._PRODUCTION_BOOST_TO_BUFFER` (`DAT_1433eb880`) | MEASURED (formula); the meaning of the per-archetype weight `FUN_140a44b50` is ASSUMED |
| `FUN_141394130` | Collects the carrier inputs: deck capacity summed over the country's stateless air bases (= carriers), and per carrier-capable archetype the stockpile plus the amount held in wings | — | MEASURED (code) / DERIVED (meaning) |
| `FUN_141c2b7c0` | Last pass: need *= (value + 100) / 100 for strategy type 0x19, keyed by equipment. That is `equipment_variant_production_factor`: GER multirole 937 * (1 - 1000/100) = -8433, which matches the window | — | MEASURED (code) / DERIVED (name) |
| `FUN_141c2a870` | Floor from strategy type 0x1a (min factories, both ids), divided by the unit cost | — | MEASURED (code) / ASSUMED (name) |
| `FUN_141c2af80`, `FUN_141c2aa50` | Ship passes (`build_ship`, strategy type 7) | — | MEASURED |
