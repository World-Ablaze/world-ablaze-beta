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

One pass per AI country every `DAYS_BETWEEN_AIR_PRIORITIES_UPDATE` days scores EVERY strategic region, then hands wings to the best ones. Region entry = 0x4e8 bytes: `+0x0` region, `+0x8` type, `+0x10` importance (fixed-point, 100000 = 1.0), `+0x68 + 8*m` demand (planes wanted) for mission slot m (18 slots), `+0x1c + 4*m` the same demand as an int, `+0xf8 + 8*m` planes already assigned. Slot 0 = air superiority, slot 2 = interception (DERIVED: `AI_FRACTION_OF_FIGHTERS_RESERVED_FOR_INTERCEPTION` splits the fighter pool between them).

| Address | What it is | Anchor | Label |
| --- | --- | --- | --- |
| `FUN_1413612c0` | Update entry: rescoring every N days (`DAT_1433ebca4`), then converts each demand long to the int `+0x1c` array | reads `DAYS_BETWEEN_AIR_PRIORITIES_UPDATE` | MEASURED |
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
