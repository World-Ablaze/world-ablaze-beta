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
| `FUN_141c2a870` | Floor from strategy type 0x1a, divided by the unit cost. The strategy-name table (section "AI wanted planes" below) names 0x1a `equipment_production_surplus_management`, not min factories (0x1b) | — | MEASURED (code, name table) |
| `FUN_141c2af80`, `FUN_141c2aa50` | Ship passes (`build_ship`, strategy type 7) | — | MEASURED |
| `FUN_141c2ba10` | Train pass (`BestTrainArchetypeIndex`): adds max(0, wanted - held) to the best train archetype. wanted = max(strategy 0x57, train usage x `DEFAULT_SUPPLY_TRAIN_NEED_FACTOR` (`DAT_1433e5c48`) x (1 + strategy 0x58 / 100)). Usage and held come from the supply object (`FUN_140737440`, `+0x80`->`+0x140` and `+0x110`) | assert `"BestTrainArchetypeIndex >= 0"` | MEASURED (code); 0x57/0x58 = `min_wanted_supply_trains` / `wanted_supply_train` DERIVED from the define comment |
| `FUN_141c2bc40` | Truck pass (`BestTruckArchetypeIndex`): adds max(0, `+200` - `+0x138`) of the supply object | assert `"BestTruckArchetypeIndex >= 0"` | MEASURED (code) / ASSUMED (meaning) |
| `FUN_141b85720` | imgui row breakdown "from recruitment": equipment needed for divisions being recruited minus the stockpile (the base pass) | string `" needed for divisions being recruited"` | MEASURED |
| `FUN_141b85bd0` | imgui row breakdown: surplus for fielded divisions (`PRODUCTION_EQUIPMENT_SURPLUS_FACTOR`) and garrison (`..._GARRISON`) | strings | MEASURED |

## AI air-wing training - hoi4.exe 1.20.1.0, mapped 2026-12-04

| Address | What it is | Anchor | Label |
| --- | --- | --- | --- |
| `FUN_141149150` | Per-country fuel allocation pass: splits fuel between air and navy demand (`FUN_141140400`), funds air missions, then calls the training pass with the air fuel left over. The whole block runs only when the byte at `AI+0x5b8` is set | caller of `FUN_141357e40` | MEASURED (code) / ASSUMED (meaning of the gate byte) |
| `FUN_141358920` | Builds the training candidate list (`airAI+0x320`, 0x18-byte entries, fuel cost at `+0x10` initialised to 0). Built only when the array counted at `country+0xf88 -> +0x104` is empty. Excludes every wing assigned to an air-region mission slot | — | MEASURED (code) / ASSUMED (`+0x104` = wars, i.e. "at peace") |
| `FUN_140fe48e0` | Wing filter: mission-capability bit 11 at `wing+0x30`, `wing+0x218` (XP) < `AIR_WING_XP_TRAINING_MAX`, plus two location checks (`FUN_142288010`, `FUN_140feac30`) | reads `DAT_1433e9a00` = `AIR_WING_XP_TRAINING_MAX` | MEASURED (code) / ASSUMED (location checks) |
| `FUN_141357e40` | Training pass. Funds air-region missions first; if air fuel budget > 0, cap = `MAX_FUEL_CONSUMPTION_RATIO_FOR_AIR_TRAINING` * `country+0xbe8 -> +0x420`; pass 0 keeps wings already training (bit 11 at `wing+0xa0`), pass 1 issues `CStratAirSetMissionCommand(wing, 0x800, 1, 1)` | sole reader of `DAT_1433e7df8` (the ratio define) | MEASURED |
| `FUN_1419d0130` | `CStratAirSetMissionCommand` constructor (wing, mission mask, enable, ...) | RTTI vftable | MEASURED |

## Air AI region priorities - hoi4.exe 1.20.1.0, mapped 2026-12-04

Every call of the air update (from `FUN_141149150`, called by `FUN_141146c10`, profiler label `ai_theatres.daily`) rebuilds the base and wing lists, re-runs the whole allotment (`FUN_141357bb0` -> `FUN_14135ccd0`, flag `+0x31c` set unconditionally by `FUN_1413612c0`) and applies it (`FUN_141357e40`). Only the region SCORING (`FUN_14135c0d0`) waits `DAYS_BETWEEN_AIR_PRIORITIES_UPDATE` calls; between two scorings the region list, scores and demands are frozen but wings are still picked, kept, moved and cancelled every call. Owner test 2026-12-05: the define at 14 changed no visible behaviour. Region entry = 0x4e8 bytes: `+0x0` region, `+0x8` type, `+0x10` importance (fixed-point, 100000 = 1.0), `+0x68 + 8*m` demand (planes wanted) for mission slot m (18 slots), `+0x1c + 4*m` the same demand as an int, `+0xf8 + 8*m` planes already assigned. Slot 0 = air superiority, slot 2 = interception (DERIVED: `AI_FRACTION_OF_FIGHTERS_RESERVED_FOR_INTERCEPTION` splits the fighter pool between them).

| Address | What it is | Anchor | Label |
| --- | --- | --- | --- |
| `FUN_1413612c0` | Update entry, every call: base list, wing lists, plan lists reset, demand `+0x68` copied to the remaining-demand array `+0x1c`, planning flag `+0x31c` = 1. Only `FUN_14135c0d0` (rescoring) is gated by call counter `+0x318` % `DAT_1433ebca4` | reads `DAYS_BETWEEN_AIR_PRIORITIES_UPDATE` | MEASURED |
| `FUN_14135c0d0` | Region list build: inits every entry (type 5, importance 1.0, demands 0), fills occupation flags, then scores in three passes (`FUN_14135b5c0`, `FUN_14135bb10`, `FUN_14135b890`) | — | MEASURED |
| `FUN_1413571f0` | `NAIAirEvaluation::FillRegionOccupationData` (RTTI lambda): per-region flag byte. bit 1 = a province controlled by us or an ally; bit 2 = enemy-controlled provinces >= provinces * `AIR_AI_ENEMY_PROV_RATIO_FOR_COMBAT_REGION`; bit 4 = that enemy matches a reference country/continent pair | reads `DAT_1433ea420` | MEASURED (code) / ASSUMED (bit 4 meaning) |
| `FUN_14135b890` | Pass over all regions not yet scored. Type: no flags -> 5 (left at 1.0, NOT scored, excluded later); enemy only -> 4; friendly only -> 1 (3 if sea); both -> 0 or 2 | — | MEASURED |
| `FUN_14135b5c0` | First pass, over a per-country list of located objects (ASSUMED air bases); types their regions the same way | — | MEASURED (code) / ASSUMED (list) |
| `FUN_14135bb10` | Types the SEA regions adjacent to land regions found by the first pass (type 5 here IS scored) | — | MEASURED |
| `FUN_14135eb10` | Per-region scorer dispatch: 0/2 -> land combat, 1/3 -> land defense (sea variant `FUN_14135a040`), 4 -> strategic bombing, 5 -> importance 1.0. Then adds `ai_strategy` type `0x5e` keyed by region id, * 1.0, to importance ONLY (never to demand) | assert `"not handled region type for air ai type"` | MEASURED; `0x5e` = `strategic_air_importance` DERIVED (region-keyed, air context) |
| `FUN_141358e30` | Land combat scoring. Importance = enemy planes * `LAND_COMBAT_AIR_SUPERIORITY_IMPORTANCE` + own/friend/enemy army and combat terms + forts, * `LAND_COMBAT_IMPORTANCE_SCALE`. Fighter demand = max(enemy planes * `LAND_COMBAT_FIGHTERS_PER_PLANE`, CAS demand * a ratio), floored at `LAND_COMBAT_MIN_EXCORT_PLANES` when CAS or bomber demand > 0. CAS demand = max(min(enemy armies * `CAS_PER_ENEMY_ARMY`, `..._LIMIT`), combats * `CAS_PER_COMBAT`) | reads `DAT_1433e6b90`, `DAT_1433e7088`, `DAT_1433e74f8` | MEASURED; ratio global `DAT_1433e6778` = `AIR_SUPERIORITY_FOR_FRIENDLY_CAS_RATIO` DERIVED |
| `FUN_141359780` | Land defense scoring (own regions). Fighter demand = enemy planes * `LAND_DEFENSE_FIGHERS_PER_PLANE`, plus `FIGHERS_PER_RAID` per enemy raid; factory terms add importance only, and only above `LAND_DEFENSE_MIN_FACTORIES_FOR_AIR_IMPORTANCE` | reads `DAT_1433e62c0`, `DAT_1433e6988` | MEASURED |
| `FUN_14135aa00` | Strategic bombing scoring (enemy-only regions). Bomber demand = enemy civ/mil/naval factories and supply hubs * `STR_BOMB_PLANES_PER_*`, only while enemy fighters <= `STR_BOMB_MIN_ENEMY_FIGHTERS_IN_AREA`. Fighter demand = max(enemy planes * `STR_BOMB_FIGHTERS_PER_PLANE`, `STR_BOMB_MIN_EXCORT_PLANES`) ONLY when that bomber demand > 0, else 0 | reads `DAT_1433e7680`, `DAT_1433e7e28` | MEASURED |
| `FUN_141357bb0` | Pass driver: sorts the region index list, then calls the assignment | — | MEASURED |
| `FUN_14135ccd0` | Assignment. Fighter pool split by `AI_FRACTION_OF_FIGHTERS_RESERVED_FOR_INTERCEPTION`. Walks regions in sorted order; a region is selected only if importance > 0, type != 5, rank < `MAX_AIR_REGIONS_TO_CARE_ABOUT` among selected regions, AND some mission has demand > 0 with planes available. Stops at the first region with importance < 1 | reads `DAT_1433e6898`, `DAT_1433e6668` | MEASURED; sort key = importance DERIVED (from the stop rule) |
| `FUN_14135d760` | Per-region share: planes per mission = pool * region importance / summed importance of selected regions, capped by the region's demand, leftovers carried down. In a type-4 region the air-superiority demand is zeroed unless bombers are wanted and available | — | MEASURED |
| `FUN_14135d360` | Keeps a wing on its base when that base covers more than `AI_AIR_MISSION_COVERAGE_TO_STAY_PUT` of the region's provinces (stay-put hysteresis, not a pull) | reads `DAT_1433eb380` | MEASURED (code) / DERIVED (coverage meaning) |

**Consequence (DERIVED from the rows above):** `strategic_air_importance` ranks a region and enlarges its share of the pool; it never creates demand. A region with zero demand (an enemy-held region with no bomber target, or any region with no enemy planes, armies or combats) receives no wings at any value. A negative value that brings importance below 1 removes the region (the stop rule cuts every region below 1).

## AI air-region mission planner - hoi4.exe 1.20.1.0, mapped 2026-12-04

Region entries are 0x4e8 bytes: `+0x8` region type, `+0x10` score, `+0x18` selected flag, `+0x1c` int demand per mission (18 slots), `+0x68` fixed-point demand per mission (18 slots, 8 bytes each). Slot 0 = air superiority, slot 2 = interception (both DERIVED from `AI_FRACTION_OF_FIGHTERS_RESERVED_FOR_INTERCEPTION`), slot 11 = training (DERIVED: mission mask `0x800`), slot 15 = naval patrol (DERIVED from `NAVAL_PATROL_PLANES_PER_SHIP_*`), slot 17 = SAM (DERIVED from `LAND_DEFENSE_SAM_MISSILE_IMPORTANCE_FACTOR`).

| Address | What it is | Anchor | Label |
| --- | --- | --- | --- |
| `FUN_1413612c0` | Planner entry: recomputes priorities every `DAYS_BETWEEN_AIR_PRIORITIES_UPDATE` calls, always sets the training-list rebuild flag | sole reader of that define | MEASURED |
| `FUN_14135c0d0` | Priority pass: occupation data, then three region-typing passes | — | MEASURED |
| `FUN_1413571f0` | `NAIAirEvaluation::FillRegionOccupationData` lambda. Per strategic region, bit 1 = we/ally control land provinces, bit 2 = enemy-controlled provinces >= `AIR_AI_ENEMY_PROV_RATIO_FOR_COMBAT_REGION`, bit 4 = a specific enemy target | function name from the parallel-job vftable | MEASURED (code) / ASSUMED (bit 4, and that the country array is "at war with") |
| `FUN_14135b890` | Region type from occupation: none → 5 (ignored); enemy only → 4 (strategic bombing); ours only → 1 land / 3 sea (defence); both → 0 / 2 (combat) | — | MEASURED |
| `FUN_14135b5c0`, `FUN_14135bb10` | Same typing for a second region list and for sea regions next to land regions | — | MEASURED (code) / ASSUMED (what the first list is) |
| `FUN_14135eb10` | Score dispatcher: 0/2 → land combat or naval, 1/3 → land defence or naval (naval when region `+0xa0` >= 0.5, DERIVED: sea share), 4 → strategic bombing; then distance factor `AIR_SCORE_DISTANCE_IMPACT` | string `"not handled region type for air ai type"` | MEASURED |
| `FUN_141359780` | Land defence: score from factories/supply hubs (>= `LAND_DEFENSE_MIN_FACTORIES_FOR_AIR_IMPORTANCE`), demand only from enemy planes, raids, passing-through planes, and SAM | reads the `LAND_DEFENSE_*` defines | MEASURED |
| `FUN_141358e30` / `FUN_14135a040` / `FUN_14135aa00` / `FUN_14135a890` | Land combat / naval / strategic bombing / mine planting scoring | reads `LAND_COMBAT_*`, `NAVAL_*`, `STR_BOMB_*`, `MINES_PLANTING_*` | MEASURED |
| `FUN_14135ccd0` | Assignment: pool per mission (fighters split by the interception fraction); walks regions by priority; selects at most `MAX_AIR_REGIONS_TO_CARE_ABOUT` regions with score > 0, type != 5, and int demand > 0 on a mission that has planes; then `FUN_14135d760` assigns (not read) | reads both defines | MEASURED |

## AI air-wing rebasing (which base a wing moves to) - hoi4.exe 1.20.1.0, mapped 2026-12-05

Follows `FUN_14135ccd0` -> `FUN_14135d760`. A wing only leaves its base for a region that was selected (demand > 0) AND for which some base in the list below has room and range.

| Address | What it is | Anchor | Label |
| --- | --- | --- | --- |
| `FUN_14135e310` | Builds the base list (`airAI+0x2e8`, 0x18-byte entries: base, free capacity, pointer to the host country's budget) from the country's air container. Land bases only (carriers excluded), capacity > 0, access checks `FUN_140cb6390` / `FUN_140cb9d30`. Free capacity = full capacity (planes already there ignored) when the base state's controller is us or in our group (`FUN_140c0a340(a,b)` = `table[a] == table[b]`, a per-country int table at gamestate `+0x340`, hundreds of callers), else `FUN_140cabea0` = capacity minus every plane stationed there | assert `"Country thinks it has access to an airbase that it should not have access to."` | MEASURED (code) / ASSUMED (meaning of the `+0x340` group; save `test_why_usa_planes_in_homeland`: 0 of 34 non-US bases holding US planes are over capacity while a US home base is, which fits "faction allies are NOT in the group") |
| `FUN_141361830` -> `FUN_1407405e0` | Per-host-country plane budget: the air-volunteer cap (host base capacity / `DAT_1433e6254` × `AIR_VOLUNTEER_BASES_CAPACITY_LIMIT`, plus modifier 0xf5 on both sides, capped by `FUN_140734f60`, which uses `AIR_VOLUNTEER_PLANES_RATIO`). Applies only when the host is in the country's list at `+0x1428` (`FUN_140746060`); otherwise -1 (unlimited) | define readers `FUN_14083fef0`, `FUN_140840100` | MEASURED (code, define names) / DERIVED (`+0x1428` = volunteer recipients) |
| `FUN_140fe6100` | Wing range in map pixels = wing `+0x500` / `MAP_SCALE_PIXEL_TO_KM` (`DAT_1433e6b98`, reader `FUN_14088b0c0`), × (1 + range modifiers) | define reader string | MEASURED |
| `FUN_140a20280` | Squared pixel distance between an air base point and a province point (map-wrap aware). `FUN_14109c680` counts the region provinces with distance² ≤ range² | — | MEASURED |
| `FUN_140e7e970` | **In-game owner instrument.** The air-region map tooltip, "AI VIEW" section, recomputes the region list on hover (`FUN_14135e7a0`, then `FUN_14135c0d0`) and prints the region entry: `Strategic Importance` = `+0x10`, `Priority Group` = `+0x8` = the region TYPE (0/2 combat, 1/3 defence, 4 strategic bombing, 5 ignored), and `Requested planes for <mission>` = the `+0x68` demand per slot (raw demand, before the pool share and before subtracting planes already assigned). Ctrl+Alt adds a DEBUG block | strings `"Priority Group: "`, `"Requested planes for "` | MEASURED (code) / ASSUMED (that the country evaluated is the observed one) |
| `FUN_14135da80` | Per region: keeps the wings already on its missions while their base still has room | — | MEASURED |
| `FUN_14135e630` | Next wing for (mission, region): returns at once a wing whose current mission (`+0xa0`) or `mission_to_assign` (`+0x74`) matches AND whose current region (`+0x90`) or `region_to_assign` (`+0x70`) is this region. Otherwise the nearest wing measured from `FUN_140fe7370`'s base (the DESTINATION for a wing in transit), wings with no current mission (`+0xa0 < 1`) first. A wing in transit with no current mission therefore looks idle and sits at its destination for every region processed before its own | — | MEASURED |
| `FUN_14135d360` | Base choice. Stays put on `FUN_140fe7370`'s base when its coverage > region provinces × `AI_AIR_MISSION_COVERAGE_TO_STAY_PUT` (`DAT_1433eb380`) **AND that base's free room ≥ the wing's planes**; otherwise picks the base that covers the most region provinces (`FUN_14109c680`, squared distance ≤ range², range from `FUN_140fe6100`) among bases with free capacity ≥ the wing's planes and budget left. **No base -> return: that mission of that region gets nothing more, and no other wing is tried** | — | MEASURED |
| `FUN_14135eb10` tail | Distance factor = distance from the CAPITAL (`FUN_1407356a0`, assert `"all nations need a capital!"`) to the region, weighted by `AIR_SCORE_DISTANCE_IMPACT` (`DAT_1433ebc08`). It scales score only, never demand | — | MEASURED |
| `FUN_14135aa00` + `FUN_14135d760` head | In a type-4 (enemy-only) region the fighter demand (slot 0) is non-zero only as an escort: bomber demand (slot 3 or 9) > 0 and enemy fighters ≤ `STR_BOMB_MIN_ENEMY_FIGHTERS_IN_AREA`; `d760` zeroes it again when we own no wing for slot 3/4 | reads `STR_BOMB_MIN_EXCORT_PLANES` | MEASURED |

| `FUN_141358e30` tail | Land-combat demands (fighter, CAS, bomber) are multiplied by `max(min(1, MIN_ALLIED_DEFENSE_FACTOR_AIRWING_REQUESTS × max(1, LAND_COMBAT_GUIDE_DISTANCE / distance capital→region)), min(1, our divisions / other friendly divisions in the region's friendly provinces))`. A junior partner far from home asks for as little as 7% of the full demand | `DAT_1433e92b8` = `MIN_ALLIED_DEFENSE_FACTOR_AIRWING_REQUESTS` (reader `FUN_1407ed7d0`), `DAT_1433e6808` = `LAND_COMBAT_GUIDE_DISTANCE` | MEASURED |

| `FUN_140cab840` → `FUN_140cac0c0` | "Enemy planes" in a region = for each enemy, planes (wing `+0x7c`) of the active wings in that enemy's per-region list (air container `+0x98`, indexed by region id), split in three classes, plus a SAM term | — | MEASURED (code) / ASSUMED (that the per-region list = wings on missions in the region) |
| `FUN_14135d760` carry | A region takes ALL leftover planes carried from regions ranked above it, adds its own pool share (pool × score / Σ selected scores), assigns up to its demand, and passes the rest DOWN. A region never gets back the leftovers of regions ranked below it. When a share exceeds `AIR_WING_AVERAGE_SIZE` (100, `DAT_1433e6254`), `AI_ALLOWED_PLANES_KEPT_IN_RESERVE` (0.1, `DAT_1433ec118`) of it is withheld and passed down. The TOP region therefore gets at most 0.9 × its proportional share, whatever its demand. A region with demand but no wing for that mission loses its share (it is not carried) | define readers `FUN_1408202b0`, `FUN_140822d30` | MEASURED |

**Consequence (DERIVED; save `test_why_usa_planes_in_homeland`, 1944-01):** the engine creates no fighter demand in a region the Allies hold no land in, except as an escort for the country's OWN bombers. When France is fully Axis, Western Europe is type 4 for the USA, so its fighters wait at home despite free room on UK bases.

### Transfer, cancel and the in-transit wing (same binary, mapped 2026-12-05)

| Address | What it is | Anchor | Label |
| --- | --- | --- | --- |
| `FUN_140fe7370` | A wing's base for every AI test: the transfer DESTINATION (wing `+0x48`) while transferring and `+0x78` is clear, else the current base (`+0x38` -> `+0x18`) | — | MEASURED |
| wing `+0x78` | The `transfer_cancelled` flag: set by the cancel (`FUN_140fe4ca0`); `FUN_140fe7370` falls back to the origin when set, `FUN_140fe4540` refuses a second cancel when set | save key `transfer_cancelled`, field next to `transferring_to` (a STATE id) | MEASURED |
| `FUN_140cabea0` | Foreign-base free room = capacity (`+0x78`) − planes of every country's pools stationed there (`+0x48` per-country entries -> `+0xb8` pools -> `FUN_140fe3fa0`) − planes of the wings TRANSFERRING to it (list `+0x18`, appended by the transfer start `FUN_140fef540` -> `FUN_140caad80`). **A wing counts against its own base, in transit and after landing: the keep test and the stay-put test both need room ≥ its planes on top of itself.** Own/group bases skip this (full capacity, `FUN_14135e310`) | assert `"AirWing is not supported by this airbase"` in `FUN_140caad80` | MEASURED |
| `FUN_14135da80` | Keep test, two loops: wings on the region's missions, then wings whose `region_to_assign` is this region. A wing is kept only if the mission's remaining raw DEMAND (`+0x1c`, decremented by each kept wing; the pool share is applied after, in `FUN_14135d760`) ≥ its FULL plane count AND its base (`FUN_140fe7370`, so the destination while in transit) has free room ≥ its planes and budget. A wing that fails is removed and can be re-picked | — | MEASURED |
| `FUN_141357e40` loop -> `FUN_14135efb0(wing, base, region, mission, allowCancel=1)` | Applies every planned (region, mission, wing, base). In `efb0`: not transferring, or base == destination -> set region/mission, or `CStratAirTransferCommand` (ctor `FUN_1419d03a0`) to the new base. **Transferring to a DIFFERENT base -> `CStratAirCancelTransferCommand` (ctor `FUN_1419cfe00`), never a redirect.** The wing flies back to its origin; with `+0x78` set it cannot be re-ordered until it lands | RTTI `CStratAirCancelTransferCommand`, vtables `142a9bb08` / `142a9ba48` | MEASURED |
| `FUN_140fef540` | Transfer start: clears the previous transfer (`FUN_140fe4d30`), appends the wing to the destination's incoming list, writes `region_to_assign` `+0x70` / `mission_to_assign` `+0x74`, destination `+0x48`, total length `+0x58` = origin-to-destination distance (`FUN_140fe3360`). Progress is `+0x50` (`transfer_progress`); the map arrow draws `+0x50 / +0x58` (`FUN_14170deb0`, string `air_transfer_progress`). What advances `+0x50` is not mapped | — | MEASURED |
| `FUN_14135ccd0` head + region loop | Builds the pending list handed to `FUN_14135da80`'s second loop: (wing, `mission_to_assign`, `region_to_assign`) for every wing transferring to an air base with `region_to_assign` > 0 (plus wings flagged `+0x79` or under strength). Then walks the regions in RANK order and runs `FUN_14135d760` (keep, then new picks) for one region before the next: an in-transit wing promised to a lower region is still in the candidate lists while every higher region picks | — | MEASURED |
| `FUN_141357e40` lists | Per region and mission two lists: kept wings (0x18 entries, from `FUN_14135da80`) only charge the order budget and issue NO command; new picks (0x20 entries, from `FUN_14135d360`) go to `FUN_14135efb0`. A wing kept by its own region and picked by a higher one therefore receives only the higher region's order | — | MEASURED |
| `FUN_141361ac0` | Leftover (unassigned) wings: stay on the current or destination base if it has room, else move to the first base with room in the list sorted by `FUN_1413520f0`. Calls `efb0` with allowCancel = 0, so a leftover wing in transit is never cancelled | — | MEASURED |

**Consequence (DERIVED):** an in-transit wing is cancelled whenever a later pass gives it a base other than its destination: the keep test drops it (share now below its size, or destination room short once it counts itself) and the base choice, whose stay-put branch needs the same room, picks another base. Owner test 2026-12-05: `AI_AIR_MISSION_COVERAGE_TO_STAY_PUT = 0.1` changed nothing, so the room term binds, not the coverage term.

**Define reach (MEASURED, `DefineUsers.java` over 177 air keys, 2026-12-05):** inside the planner (`0x14134xxxx`-`0x14136xxxx`) only demand/score functions (`141358e30`, `141359780`, `14135a040`, `14135aa00`, `1413571f0`, `14135eb10`), the region cap (`14135ccd0`), the share (`14135d760`: `AIR_WING_AVERAGE_SIZE`, `AI_ALLOWED_PLANES_KEPT_IN_RESERVE`), the stay-put threshold (`14135d360`) and the cadence (`1413612c0`) read a define. The keep test, the wing picker, the base room, the plan applier and the cancel read none. The cancelled wing returns to its origin and can be sent again: the transatlantic ping-pong of the USA (save `test_why_usa_planes_in_homeland`, 4 of 12 US wings in transit carry `transfer_cancelled=yes`, all US -> UK/India).

## AI wanted planes (`build_airplane`) - hoi4.exe 1.20.1.0, mapped 2026-12-04

Anchor: the five `WANTED_*_PLANES_*` define readers each write one global, and all five globals have a single consumer, `FUN_14069a320`. Fixed-point values are scaled by 100000.

| Address | What it is | Anchor | Label |
| --- | --- | --- | --- |
| `FUN_1406b27b0` | `CStrategicAI::UpdateStrategy`. In order: refreshes wanted divisions (`+0x232c`) once the flag at `+0x2285` is set; runs `FUN_1406b02f0` (focus weights); removes last pass's dynamic strategies (0x71 per-type lists from `+0xb98`, each 0x18 bytes, re-adding `-value`); later calls `FUN_14069c1d0` | log `"CStrategicAI::UpdateStrategy() for %s"` | MEASURED |
| `FUN_1406b02f0` | AI focus weights, 9 entries of 0x48 bytes at `*(this+0x2218)`. Aviation (`+0x200`) = min(5 x N, 100), where N = number of air bases in the country's list, carriers included; N = 0 gives -999. Naval air (`+0x1b8`) = max(min(20 x carriers, 100), min(0.5 x country`+0x1330`, 50)), or -999 when there are no carriers and `+0x1330` < 11. Outside a war, both are x0.75. Then each weight is multiplied by (1 + its `ai_focus_*_factor` modifier), modifier ids 0x13e..0x147 | profiler label `"focusweight.daily"` | MEASURED (code); modifier id to name DERIVED (the order of the `MODIFIER_AI_*` strings); "war" = relation token `war_relation` MEASURED; the partner test `+0x1f0 < 1` is ASSUMED |
| `FUN_14069c1d0` | Writes `build_airplane`. A table of 16 air types (below). r_t = max(0, `unit_ratio`[t]) when the strategy is present, else 0. `scout_plane` is skipped unless DLC feature 0x1a is on (`FUN_1401b7a50`: DLC mask bit 5). Land mult = max(0, aviation weight / 100); carrier mult = max(0, naval-air weight / 100). A pool is skipped when its mult or its Σr is 0. value_t = trunc(pool x mult x r_t / Σr). It is written as a dynamic strategy only when value_t > 0 AND the existing `build_airplane`[t] (static or scripted) is exactly 0 | log `"CStrategicAI::AddDynamicStrategy ..."` | MEASURED |
| `FUN_14069a320` | Raw pools. Land: raw = Σ cap(state bases) x `WANTED_LAND_PLANES_PER_BASE_CAPACITY_FACTOR` + D x `..._PER_DIVISION` - planes in non-carrier wings. It is set to 0 if negative, else capped at D x `..._TOTAL_MAX_PER_DIVISION`; then x `AI_WANTED_LAND_BASED_PLANES_FACTOR` (`DAT_1433e6968`). Carrier: Σ cap(stateless bases) x `WANTED_CARRIER_PLANES_PER_CARRIER_CAPACITY_FACTOR` - planes in carrier wings, plus `..._IN_PRODUCTION_FACTOR` x Σ over production lines of carrier hulls with ≤ `CARRIER_CAPACITY_IN_PRODUCTION_MAX_DAYS_LEFT_TO_INCLUDE_FACTOR` days left; floored at 0; x `AI_WANTED_CARRIER_BASED_PLANES_FACTOR` | readers `FUN_140819140/-400/-6c0`, `FUN_140818bc0/-e80`, `FUN_1407a5340`, `FUN_1407b4ea0` | MEASURED |
| `FUN_140742560` | The country's air container (gamestate `+0x690`, by tag). List `+0x10`/`+0x1c` holds the air bases the country can use (`+0x68` = state, null for a carrier; `+0x78` = capacity). List `+0x58`/`+0x64` holds the country's air wings | assert `"Country thinks it has access to an airbase that it should not have access to."` in its iterators | MEASURED (code) / DERIVED (meaning); which relations grant access is ASSUMED |
| `FUN_140cc3f80` | Base capacity `+0x78`. State base type 0: Σ air-base building levels x `NBuildings.AIRBASE_CAPACITY_MULT`. Type 1: rocket-site levels x `ROCKETSITE_CAPACITY_MULT`. Type 2: 1. Ship: `MISSILE_LAUNCHER_CAPACITY` (missile ship) or `FUN_140cabae0` (carrier deck) | define readers | MEASURED; type 1/2 meaning DERIVED |
| `FUN_140fe3f70` / `FUN_140feaaa0` | Planes in a wing = Σ `+0x7c` over its equipment entries. Carrier-wing flag = equipment `+0x5b4` | assert `"IsAir()"` | MEASURED (code) / ASSUMED (whether `+0x7c` excludes planes still arriving) |
| `FUN_140698f70` | Wanted divisions D (imgui `"Nr Wanted Divisions: %i"`, `FUN_141b79b30`). It is the `WANTED_UNITS_*` model: fronts/manpower/factories weights x threat, at least the active division count, capped by `MAX_WANTED_CAP`, /10 in some peace cases when `force_build_armies` < 1, x `DANGEROUS_NEIGHBOR_FACTOR`, clamped to [2, 5000], then x (1 + modifier 0x148 `ai_desired_divisions_factor`) x (1 + `ai_wanted_divisions_factor`/100) | assert `"_TotalFrontDesiredNrDivisions >= 0 ..."` | MEASURED (code); modifier name DERIVED (string order) |
| `FUN_141547580` + table `142a49940` | Strategy type id -> lexer token (0x72 entries). Token -> name is read from the `MOV EDX,[k]; LEA R8,"name"` registrations in `FUN_1400837f0`. Names: 7 `build_ship`, 8 `build_airplane`, 0xf `unit_ratio`, 0x19 `equipment_variant_production_factor`, 0x1a `equipment_production_surplus_management`, 0x1b `equipment_production_min_factories`, 0x2a `naval_avoid_region`, 0x3f `force_build_armies`, 0x60 `ai_wanted_divisions_factor`, 0x6b `naval_dominance`, 0x6f `coast_defense` | imgui `"Strategy"` column | MEASURED |
| `FUN_1406a57f0` | Unit-type enum -> token. Air types: 0xb fighter, 0xc cas, 0xd interceptor, 0xe tactical_bomber, 0xf strategic_bomber, 0x10 naval_bomber, 0x11 maritime_patrol_plane, 0x12 air_transport, 0x16 suicide, 0x17 scout_plane, 0x28 heavy_fighter (these are land); 0x23-0x27 cv_fighter, cv_interceptor, cv_cas, cv_naval_bomber, cv_suicide (these are carrier) | assert `"Invalid enum value"` | MEASURED |

**Cadence.** **DERIVED**: `UpdateStrategy` runs on the daily AI tick, because the focus pass it calls unconditionally is labelled `focusweight.daily`. Its direct callers are a virtual slot (`FUN_14069f770`) and `FUN_14074e8f0`. **MEASURED**: the dynamic values are removed and recomputed on every pass.

**Owner check.** In the imgui AI window, the `Desire` tab shows `Nr Wanted Divisions` (= D), and the production window shows `build_airplane` per role.

## Resource-import AI - hoi4.exe 1.20.1.0 (sha256 `b6eac19f…e432`), mapped 2026-12-05

One pass per AI country inside the AI economy update. Defines are fixed-point (100000 = 1.0).

| Address | What it is | Anchor | Label |
| --- | --- | --- | --- |
| `FUN_141399b90` | AI economy update. Runs the trade block on one call in two (a flag toggled every call); runs `14139ed10`, then `141396050`, and starts new trades (`1413a5b30`) only if `141396050` changed nothing | callee of all below | MEASURED |
| `FUN_14139ed10` | Want list: for each resource with a negative balance (`FUN_140d0fe80`), want = −balance (plus a fuel term for oil), sorted by amount. Gated per resource by `MIN_FACTORIES_TO_WANT_TO_IMPORT` against the civ count | reads `DAT_1433ec430` | MEASURED |
| `FUN_141396050` | Reviews existing imports: cancels when the route is gone or convoy efficiency is low; SHRINKS an import when that resource's balance is positive by at least one trade lot; cancels when 0 < balance < one lot and the deal's amount / (its civs × lot) < `MIN_DELIVERED_TRADE_FRACTION` (a fill ratio, not deliveries over time). Returns true if anything changed | reads `DAT_1433eb180`, `DAT_1433eaf00` | MEASURED |
| `FUN_141397400` | Seller list: every country except self and except those the buyer is at war with (buyer diplo `+0x98`). Unless the seller's overlord is the buyer, also drops it when either side holds a wargoal on the other (`FUN_140da6d80`, diplo `+0x68`), justifies one (`FUN_140da80e0`, diplo `+0xe0`), or appears in the other's diplo `+0xc8` list (`FUN_140da8160`). Then drops embargo (relation `+0x2f0`), relation `+0x268` set, delivery route state 0 or 3, and convoy efficiency below threshold (land routes = 1.0, `FUN_140d0acd0`). Sorted DESCENDING by score (`FUN_140df52f0`); score = trade factor / 3 + other terms + route convoys × a define | reads `DAT_1433eb020` (`MIN_CONVOY_EFFICIENCY_TO_START_TRADES`) | MEASURED; meaning of `+0xc8` unknown; score terms DERIVED |
| `FUN_1413a5b30` | Starts trades: walks wants × sellers; needs seller max-export (`FUN_140d0e650`) ≥ clamp(1 − civs × `MINIMUM_GOOD_TRADE_RATIO_PER_CIV`, 0.5, 1) lots; amounts in whole lots; convoy check; budget from `141394490` | reads `DAT_1433ea2b0` | MEASURED |
| `FUN_1413a5b30` (decrement) | After choosing a seller, the remaining want is reduced by the deal's NEW TOTAL (existing amount + increase), not by the increase; budget and convoys by the total's cost too. The trade order (`CCreateTradeCommand`, `FUN_1416dd560`) is only posted when both countries have `+0x484 > 0` (a liveness count, DERIVED), but the want and budget are reduced either way | — | MEASURED |
| `FUN_1416ddf50` → `FUN_140d17390` | Executes the trade order: finds the seller's existing deal with the buyer (exports `+0x728`[resource]) and replaces it, or creates one (`FUN_140d071d0`); amount 0 cancels. Validity (`FUN_1416de2a0`): both tags exist, resource tradable | vtable `142a64128` slots 9/10 | MEASURED |
| diplo lists (`country+0xf88`) | `+0x98` = countries at war with (`has_war` = list non-empty, `FUN_140da7bb0`); `+0x68` = wargoals (`has_wargoal_against`, `FUN_1403f85b0`); `+0xe0` = justifying against (`is_justifying_wargoal_against`, vtable `142817c00`); `+0x188` = overlord tag. Relation `+0x2e8` = war (`has_war_with`, `FUN_1403f82b0`) | trigger vtables | MEASURED |
| `FUN_141394490` | Import budget = min(available civs `FUN_140edc9e0`, civs × `TRADEABLE_FACTORIES_FRACTION` − civs already on imports) | reads `DAT_1433ea188` | MEASURED |
| `FUN_140d08d40` | Trade lot (resource units per civ) for a buyer/seller pair = units / cic / cost factor, where cost factor = 1 + modifier `0x179` read from the SELLER's relation to the buyer (the seller's `trade_cost_for_target_factor` targeted at the buyer; × (1 + the SELLER's `overlord_trade_cost_factor`, id `0x113`, DLC-gated) when the buyer is the seller's overlord - so a subject whose own total is -1.00 or less is invisible to its overlord's AI). Cost factor <= 0 returns lot 0, and `FUN_1413a5b30` silently skips a seller whose lot is 0: a targeted total of -1.00 or less makes that seller invisible to the buyer's AI. Seen 2026-12-05: CAN->USA = -0.25 -0.50 -0.25 | modifier ids `0x179`, `0x113`, `0x17a` | MEASURED (code); modifier name DERIVED (save totals) |
| `FUN_140d0e650` | Max a seller can export to a buyer — the SAME function as the trade UI tooltip | strings `TRADE_MAX_EXPORT_DETAILS_CANT_TRADE`, `_NO_IC` | MEASURED |
| `FUN_140d07d10` | Seller-side delivery: an export deal whose buyer's trade factor is ≤ `NTrade.ALLOW_TRADE_CUT_OFF` gets nothing | reads `DAT_1433e59c8` | MEASURED |
| `FUN_1407354c0` | Cached trade factor ("trade influence") per country pair. Not serialised in the save | assert `"Trying to get cached trade influence…"` | MEASURED |
| `FUN_1406b4580` | The ONLY reader of `RESOURCE_WANT_PER_MISSING_BALANCE` / `RESOURCE_WANT_PER_CONSUMED` - not part of the import path above | `DAT_1433e81b0`, `DAT_1433e8250` | MEASURED (xrefs) |

## AI ship production need (`build_ship`, `role_ratio`) - hoi4.exe 1.20.1.0 (sha256 `b6eac19f…e432`), mapped 2026-12-05

Question answered: is ship production tied to the task-force templates? **No.** No pass of the need builder `FUN_1413a7700` reads a task-force template or the naval objective tracker. Fixed-point: 100000 = 1.0, except `FUN_14069e620` which uses 0x8000 = 1.0.

| Address | What it is | Anchor | Label |
| --- | --- | --- | --- |
| `FUN_14069e620` | Writes the dynamic `build_ship` (strategy 7) inside `CStrategicAI::UpdateStrategy` (`FUN_1406b27b0`). N = round(dockyards x `NAVAL_DOCKYARDS_SHIP_FACTOR`) is only a gate (N > 0, > 9, > 19), never a magnitude. Shares, each x (1 + `unit_ratio`[type]/100): carrier 0.2 if N > 19; capital_ship 0.2 if N > 9 (0.4 when the carrier share is 0); submarine 0.1 if N > 9; convoy 0.1; screen_ship = max(0.2, 1 - the others). `build_ship`[type] = round(100 x share). Convoy adds min(convoy shortfall x `CONVOY_NEED_SAFETY_BUFFER`, `CONVOY_DEFICIT_BUILD_BOOST_MAX`); floating_harbor = `unit_ratio` - held | reads `DAT_1433ea368` (`NAVAL_DOCKYARDS_SHIP_FACTOR`), `DAT_1433e83a8`, `DAT_1433e8448` | MEASURED; dockyards = country `+0xf68 -> +0x330` DERIVED |
| `FUN_140695540` | `AddDynamicStrategy`: with add flag 0 it writes only when the current value is exactly 0, so any scripted `build_ship` for a type REPLACES the dynamic one | log `"CStrategicAI::AddDynamicStrategy ..."` | MEASURED |
| `FUN_141c2af80` | Archetype need: `build_ship`[type] split across that type's ship archetypes by a cost weight (`SHIPS_PRODUCTION_BASE_COST` `DAT_1433e6028`, `NEEDED_NAVAL_FACTORIES_EXPENSIVE_SHIP_BONUS` `DAT_1433e6094`). Does NOT read `role_ratio` | — | MEASURED |
| `FUN_141c2aa50` | Role need (`_NeededEquipmentByRole`, need object `+0x18`): for each naval role with a chosen design, need = `build_ship`[role's ship type] x `role_ratio`[role] / 100 | — | MEASURED |
| `FUN_1413946d0` | Need -> needed factories (x unit cost, x (1 + `equipment_production_factor`/100)); per-pool totals | — | MEASURED (code) / DERIVED (cost field) |
| `FUN_1413a5660` | Shares the factory pools between archetypes AND roles together (asserts `FactoryWeightsByRole`, `NeededFactoriesByRole`); sub-calls `FUN_14139cc40`, `FUN_1413980d0` not read yet | asserts | MEASURED |
| `FUN_1413a9770` | Credits factories of EXISTING lines to a role only when the line's variant is that role's chosen design | — | MEASURED (code) / DERIVED (meaning) |
| strategy ids | 0x10 `role_ratio`, 0x16 `equipment_stockpile_surplus_ratio`, 0x18 `equipment_production_factor`, 0x1c `equipment_production_min_factories_archetype`, 0x2c `save_equipment`, 0x5a `railway_gun_divisions_ratio` | table `142a49940` + lexer registrations | MEASURED |
| unit-type enum | 5 capital_ship, 6 submarine, 7 screen_ship, 8 convoy, 0x13 carrier, 0x21 floating_harbor | `FUN_1406a57f0` tokens | MEASURED |

## Land combat strength damage - hoi4.exe 1.20.1.0 (sha256 `b6eac19f…e432`), mapped 2026-12-07

Question answered: what can raise the strength damage a division TAKES? Fixed-point: 100000 = 1.0.

| Address | What it is | Anchor | Label |
| --- | --- | --- | --- |
| `FUN_14134b930` | `CLandCombatant` vtable slot 19: one combat round; splits the attacker's hits across targets and calls `FUN_141346950` per target | vtable `142a28440` | MEASURED |
| `FUN_141346950` | One attacker → one target. Hits = attack (soft/hard blend by the target's hardness) × (1 + GIE attack bonuses) × hit share. Strength damage = dice result × `LAND_COMBAT_STR_DAMAGE_MODIFIER` × `PIERCING_THRESHOLD_DAMAGE_VALUES`[bucket of attacker piercing / target armour]; org damage the same with `LAND_COMBAT_ORG_DAMAGE_MODIFIER`. Then calls the target's vtable `+0xc0` | only reader of `DAT_1433e66a8` (STR define); reads `DAT_1433ed3a0`/`DAT_1433ed3b8` (`PIERCING_THRESHOLDS` / `_DAMAGE_VALUES`) | MEASURED; piercing = unit stat `+0x2a0`, armour `+0x298` DERIVED from the define comment |
| `FUN_14134d2f0` | Per-hit dice. A hit lands through `FUN_140c51240` (target defence, or breakthrough when the target is the attacker). Strength dice `LAND_COMBAT_STR_DICE_SIZE`, org dice `LAND_COMBAT_ORG_DICE_SIZE`; the `_ARMOR_ON_SOFT_` dice replace both when the target's piercing does not beat the attacker's armour | — | MEASURED (code); dice define names DERIVED (vanilla values 2/4/2/6) |
| `FUN_140cee030` | `CArmy` vtable slot 24: applies the damage to the division. Strength × (1 + modifier `0x295`), org × (1 + modifier `0x294`) + low-org term (`FUN_140ce1650`), each floored at 0; modifier `0x296` drives war-support loss. The modifiers come ONLY from the division's leader modifier set (`division+0xc0 → +0x88`, then `+0x408`/`+0x4c8`); a division with no leader gets × 1.0 | vtable `1429db9c8` | MEASURED (code); `0x294`/`0x295`/`0x296` = `org_damage_multiplier` / `str_damage_multiplier` / `war_support_reduction_on_damage` DERIVED (registered consecutively, `1400f3f21`…`1400f3f93`, and the war-support side effect) |
| `FUN_141348ab0` | Combat tactic tooltip. Knows only four damage lines: attacker damage, defender damage, attacker ORG damage, defender ORG damage. No strength-only tactic modifier string exists in the binary | strings `TACTICS_DAMAGE_ATTACKER`, `TACTICS_ATTACKER_ORG_DAMAGE_MODIFIER` | MEASURED |

## Combat triggers - hoi4.exe 1.20.1.0, mapped 2026-12-08

| Address | What it is | Anchor | Label |
| --- | --- | --- | --- |
| `142838af8` | vftable of `CIsAmphibiousInvasionTrigger`; slot 22 = evaluate, slot 21 = tooltip | RTTI; tooltip reads string `TRIGGER_IS_AMPHIBIOUS_INVASION` | MEASURED |
| `FUN_140493500` | `is_amphibious_invasion` evaluate: reads the combatant pointer at scope `+0x60` (same field as `is_attacker` `FUN_140493540`, `has_combat_modifier` `FUN_140493350`, `is_fighting_in_terrain` `FUN_140493720`); null combatant -> true only for `= no` | — | MEASURED |
| `FUN_141481e60` | true when at least one unit of the combatant passes `FUN_140c57b40(unit, 0)` | — | MEASURED |
| `FUN_140c57b40` | per-division "moving as an amphibious invasion": has a path, current province is sea, next is land; with arg 0 also requires the next province's controller to pass `FUN_140749580` against the unit owner (a country-relation check, war ASSUMED) | same predicate (arg 1) gates the `MOVING_AMPHIBIOUS_INVASION` movement tooltip in `FUN_140cddba0` | MEASURED (relation meaning ASSUMED) |

Behaviour: `is_amphibious_invasion` works in a tactic `trigger` (vanilla tactics rely on `is_attacker`, which reads the same pointer), but only the side whose divisions are still at sea answers yes - the landing attacker, never the coastal defender. DERIVED.

## AI division template builder (`DIVISION_TEMPLATE_DIRECT_MATCH`, `AI_BATTALION_BUILD_ORDER`) - hoi4.exe 1.20.2.0 (sha256 `7c0be4ea…3ecf`), mapped 2026-12-11

Question answered: why did `AI_BATTALION_BUILD_ORDER` stop producing 3-deep columns in 1.20.2.0? Because 1.20.2.0 added `NAI::DIVISION_TEMPLATE_DIRECT_MATCH` (default `true`), which branches around the old 1-slot editor (`FUN_141156400`, sole caller of the sole reader of `AI_BATTALION_BUILD_ORDER`) into a direct builder (`FUN_141143bc0`) that never reads `AI_BATTALION_BUILD_ORDER`.

| Address | What it is | Anchor | Label |
| --- | --- | --- | --- |
| `FUN_1407cb490` | Reader of `NAI::DIVISION_TEMPLATE_DIRECT_MATCH` -> `DAT_1433efd1d` (bool, vanilla default `true`) | string `"DIVISION_TEMPLATE_DIRECT_MATCH"` | MEASURED |
| `FUN_1407cb6a0` | Reader of `NAI::DIVISION_TEMPLATE_XP_COST_FACTOR` -> `DAT_1433f2000` (fixed-point, vanilla default `0.5`) | string `"DIVISION_TEMPLATE_XP_COST_FACTOR"` | MEASURED |
| `FUN_14094b7d0` | Reader of `NMilitary::AI_BATTALION_BUILD_ORDER` -> `DAT_1433f7858` (count at `DAT_1433f7864`) | string `"AI_BATTALION_BUILD_ORDER"` | MEASURED |
| `FUN_140971920` | Reader of `NMilitary::REGIMENTAL_SUPPORT_REQUIRED_BATTALIONS` -> `DAT_1433f7840` (count at `DAT_1433f784c`) | string `"REGIMENTAL_SUPPORT_REQUIRED_BATTALIONS"` | MEASURED |
| `FUN_141159530` | AI template upgrade orchestrator (1.20.1.0: `FUN_141156860`). Checks `DAT_1433efd1d`: `0` calls `FUN_141156400` (old 1-slot editor), non-zero calls `FUN_141143bc0` (direct match). Then applies `FUN_1417333d0` (XP cost × `DIVISION_TEMPLATE_XP_COST_FACTOR`) to both paths | sole reader of `DAT_1433efd1d` | MEASURED |
| `FUN_141156400` | Old 1-slot template editor (byte-identical size 5144 to 1.20.1.0 `FUN_141153730`), sole caller of `FUN_141144f10` | caller of `FUN_141144f10` | MEASURED |
| `FUN_141144f10` | Sole consumer of `AI_BATTALION_BUILD_ORDER` (`DAT_1433f7858`, confirmed by `XrefsTo`). Weights battalion slot `(col, row)` by `(1000 - order[row * width + col]) * 100` (inverted on removal) | string `"Battalion grid size does not match with NDefines::NMilitary::AI_BATTALION_BUILD_ORDER"` | MEASURED |
| `FUN_141143bc0` | New direct-match builder (`DIRECT_MATCH = true`): clears all regimental supports, battalions, and division supports; places battalions via `FUN_141142250`; runs a column rebalancer over already-occupied columns (`FUN_141049720`) from rightmost down to col 1 using `REGIMENTAL_SUPPORT_REQUIRED_BATTALIONS[0]` without ever opening a new empty column; then places division and regimental supports via `FUN_141142250` | called in `else` branch of `FUN_141159530` | MEASURED |
| `FUN_141142250` | Greedy slot placer for `FUN_141143bc0`: for each target subunit, picks the first column `0..max` with height `< FUN_140738d10` (country brigade height cap, 5 in WA) that passes `FUN_141146b70`. Never reads `AI_BATTALION_BUILD_ORDER` | called 3x from `FUN_141143bc0` | MEASURED |
| `FUN_1417333d0` | Scales positive AI template XP cost by `DAT_1433f2000` (`DIVISION_TEMPLATE_XP_COST_FACTOR`) | called after the `if/else` in `FUN_141159530` | MEASURED |

## AI state reserves (`put_unit_buffers`) - hoi4.exe 1.20.2.0 (sha256 `7c0be4ea…3ecf`), mapped 2026-12-12

| Anchor | Local evidence | Finding |
|---|---|---|
| `CAddAIStrategyEffect` vftable `1427fb900`, slots 4 and 13 | `140354600.c:13-16`, `1403c83b0.c:10-18`, `1406a9370.c:41-46` | **MEASURED** The effect embeds the same `CAIStrategyReader` as a database entry. The effect delegates strategy fields to that reader. |
| `CAIStrategyReader` vftable `1427ee688`, slot 4 | `1406a9a40.c:151-188`, `14068fd70.c:99-101`, `14068c8b0.c:30,49-74` | **MEASURED** Strategy 0x46 allocates a new `CBufferUnitsAtStateData` record. Its index goes in the target field, distinct from the scalar value. |
| `CBufferUnitsAtStateData` vftable `14286ab40`, slot 1 | `1406aadc0.c:17-25,83-99`, `14254d970.c:10-15`, `142552310.c:24-65`, `1402102c0.c:118` | **MEASURED** Token 0x2b6 reads a fixed-point number at +0x28. Token 0x2e3b reads an integer list at +8. **DERIVED** From their consumers and the strategy documentation these are the ratio and states. No live variable lookup was identified for either field. |
| Effect execution and strategy refresh | `140361560.c:98-101`, `140695ab0.c:13-18`, `140695fb0.c:12-38`, `1406b2c00.c:59-75`, `1406b3fa0.c:23-68` | **MEASURED** The effect appends a 12-byte entry to the list at +0x1660 plus the type stride. Refresh clears a different list (+0xbb0). The save writer walks both lists. |
| Consumer of 0x46 and the assertion about the strategy-specific index | `1411214b0.c:108-152,303-340,525-536` | **MEASURED** The consumer reads the entry's index, counts matching order IDs and divides the stored ratio by the matching count. **DERIVED** A negative scalar value or another order with the same ID is not a verified way to retire the previous reserve. |

**ASSUMED** Runtime placement and persistence across reloads need a disposable campaign.
For a discriminating test, compare a single order with a second emission on a different state
using the same order ID. Check both area-defence orders and assigned divisions after the
next strategy update and again after reloading. Do not equate an empty order with its removal.

## Area defence and hub placement — hoi4.exe 1.20.2.0 (sha256 `7c0be4ea…3ecf`), mapped 2026-12-12

| Anchor | Local evidence | Finding |
|---|---|---|
| Scripted buffer identity | `1411214b0.c:389-398`, `1410f1680.c:378-391`, `141123380.c:245-252,317-321,345-349` | **MEASURED** The strategy consumer marks a buffer at +0x1dc, also used to print its debug label. When updating that order the AI forces victory points even with the global VP switch off. A new area order starts from the global settings. A separate coastline fallback can also turn on VP. **DERIVED** A saved value of 102 alone does not prove which strategy created the order. |
| `AREA_DEFENSE_SETTING_RAILWAYS` | `1407a91b0.c:46` (1433efd6d), `141123380.c:245-252,345-349`, `141122ed0.c:98-108`, `1410bf580.c:8`, `1418d3af0.c:22` | **MEASURED** This global contributes 128 to the order settings. The AI compares it with the order field at +0xf8 and queues a setting change on a mismatch. Other flags are VP 2, ports 4, airbases 8, borders 16, forts 32, coasts 64 and facilities 256. **DERIVED** With WA defaults, 102 means VP + ports + forts + coasts. Turning on railways with the other flags unchanged gives 230, or 228 for a former 100. |
| Type 5 order dispatch and scoring | `1415766f0.c:282-323`, `14156c880.c:200-201,782-787`, `1415790e0.c:372-376`, `141566200.c:183-247`, `14096b990.c:47`, `14096bba0.c:47` | **MEASURED** Order type 5 passes the field at +0xf8 to the province scorer. The 128 flag gates both `PLAN_AREA_DEFENSE_HAS_RAIL_IMPORTANCE` (1433f01f0) and `PLAN_AREA_DEFENSE_HAS_SUPPLY_NODE` (1433f0278). Each has an additional network test. Their increments are separate. **DERIVED** Raising the node weight alone has no effect on a 102 order. A physical supply building alone does not prove the network test passes. |
| VP and placement | `140963e80.c` (1433f6360), `141566200.c:56-99,123-181,279-294`, `1415675b0.c:25-33,59-64`, `141562e40.c:25-44`, `141567240.c:56-99`, `14156c880.c:808-821` | **MEASURED** VP contribution requires a value strictly above the minimum (1 in the install). Capital bonus, forts, ports and coasts have their own rules. The candidate builder accepts positive scores and sorts small lists in descending order. Assignment also checks existing destinations and occupancy. **DERIVED** A score increase is not a dedicated division or a quota per node. |
| Province distribution (round-robin) | `1415675b0.c:31,62-63`, `14156c880.c:809-819,815-819,858-876`, `141567240.c:58-64,94-97`, `1415766f0.c:93,262-272` | **MEASURED** Candidates = the state's provinces with score > 0, sorted by descending score (no top-N cut). Each division goes to the candidate holding the strictly fewest divisions; ties go to the higher score. Soft cap per province = max(1, state divisions ÷ candidates). No province-level distance term. `PLAN_PROVINCE_PRIO_DISTRIBUTION_*` feed order type 2 only, not area defence. **DERIVED** Score only gates candidacy and breaks ties: hub 20 vs fort 2.5 with 2 divisions gives 1 + 1. Hubs-only placement needs every non-hub province at score ≤ 0, or divisions per state ≤ hubs per state. |
| Script surface | `1406aadc0.c:17-101`, installed `common/ai_strategy/_documentation.md:348-380` | **MEASURED** The buffer reader handles the order ID, ratio, states, areas and the two demand switches. No per-order railway setting appears here. **DERIVED** The national hub trigger cannot scope the global railway switch to SOV. |

**ASSUMED** The net change in coverage needs a controlled campaign. Compare cold boots
from one pre-window save with only the railway switch changed. Match settings on
the same target states after an AI update, then count held nodes with an assigned
division on the node itself. Separate front units and en-route units. Check other
countries' ports and coastlines before considering the global change.

## Buffer requests and distribution — hoi4.exe 1.20.2.0 (sha256 `7c0be4ea…3ecf`), mapped 2026-12-12

| Anchor | Local evidence | Finding |
|---|---|---|
| Initial three requests | `1411214b0.c:525-535`, `1410edaa0.c:24-31`, `140718210.c:8`, `1410ea060.c:117-143` | **MEASURED** The buffer branch multiplies the number of entries in the country's list at +0x290 by the effective ratio. Three separate integer truncations use factors 0.5, 1 and 1.2 (constants 1427a8dd4 and 142a108dc). These are initial requests. The caller can adjust the middle one. **DERIVED** The install's strategy documentation and unit iteration in `141807d50.c:994-1007` identify the list as country units. Use the actual list length if it differs from a save census. |
| Min / Desired / Max | `14110dc50.c:113-127,148-152,410,470-514,594-663,684-747,762-830`, labels 142a10c38 and 142a10c48 | **MEASURED** The allocator computes accessible requests for each pool, first the minimum, then the increment to desired, then the increment to maximum. The passes use shares of remaining capacity and can exhaust it. **DERIVED** This does not support a universal front-before-buffer rule or a guaranteed minimum. |
| Area subtraction | `14068c8b0.c:24-40`, `1406aadc0.c:24-80,90-100`, `1411214b0.c:536-556`, `14110dc50.c:212-230,308-315,355-388` | **MEASURED** The parsed AI areas are copied to the request at +0x1c0 with length at +0x1cc. The two subtraction flags are tested inside the iteration over those areas. **DERIVED** A state-only buffer with an empty area list skips these subtractions even when the flag is true. It still competes for divisions in the allocator. |

## Ship separation during transfer - HOI4 1.20.2.1 (2026-12-22)

**MEASURED** Local SHA-256 `d4584fdaf6593ca08696715c8fb773a87bde28727c92b6b7f796c9b01aab16fe`. Anchor `CTransferShip: Move command issued to separate a ship`.

| Question | Finding |
|---|---|
| Why can a selected ship fail to transfer? | **MEASURED** `140380a40.c:46-77` validates a new task force before transfer. After earlier validation, `141408ae0.c:311-364` accepts a naval base at the current location or checks movement to the fleet base. Task force method 17 (`140dd2c50.c:10-11`) requires a positive route length from `140dd80d0.c:22-64`. |
| Can straits stop this? | **MEASURED** `141a85320.c:162-215` checks crossing permissions between connected areas. `1413e93b0.c:21-30` checks individual crossings. **DERIVED** A ship in port can pass while one at sea with no route home fails. Compare the same ship at sea with only neutral passage changed. See [Repulse route evidence](../../../../scratchpad/wa-capital-refits.md#why-the-repulse-transfer-failed). |
