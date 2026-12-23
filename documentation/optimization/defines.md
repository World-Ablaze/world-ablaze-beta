# Performance settings

**MEASURED** HOI4 1.20.2.1 and WA assignments in each tree’s `common/defines/`. Each row gives the install source followed by the mod source. Values retain Lua expressions.

**DERIVED** 133 settings selected for review out of 4533 distinct keys. [All keys and source lines](all-defines.tsv) include 890 WA assignments by unique key. A missing override inherits the installed value. Later assignments in one layer win. WA-only means no matching installed declaration. Verify engine support before relying on one.

**DERIVED** Selection covers explicit performance comments, timing, search limits, batch sizes, retention, rendering and diagnostic controls. Read the workload column as a review guide. No row measures a speedup. See [engine evidence](engine.md) for the bracketed references and [trigger timing](triggers.md) for what each schedule governs.

Regenerate with `python tools/gen/gen_optimization_reference.py --write` after reviewing the dry run. Edit the generator for selection changes.

## Script and simulation

| Key | Vanilla | WA | Workload | Install / WA |
|---|---|---|---|---|
| `NCountry.EVENT_PROCESS_OFFSET` | 20 | 7 | Country and state event scan, days per slot [E] | 00_defines.lua:304 / 05_defines.lua:97 |
| `NGame.MAX_EFFECT_ITERATION` | 1000 | 1000 | Safety limits on effect loops and localisation recursion | 00_defines.lua:25 / inherit |
| `NGame.MAX_SCRIPTED_LOC_RECURSION` | 30 | 30 | Safety limits on effect loops and localisation recursion | 00_defines.lua:26 / inherit |
| `NGame.TRADE_ROUTE_RECALCULATE_FREQUENCY_DAYS` | 45 | 45 | Trade route recalculation, days. Zero disables periodic work here | 00_defines.lua:14 / inherit |
| `NGame.GAME_SPEED_SECONDS` | { 2.0, 0.5, 0.2, 0.1, 0.0 } | { 0.5, 0.24, 0.20, 0.08, 0.0 } | Simulation pacing and multiplayer lag thresholds | 00_defines.lua:12 / 05_defines.lua:19 |
| `NGame.LAG_DAYS_FOR_LOWER_SPEED` | 10 | 300 | Simulation pacing and multiplayer lag thresholds | 00_defines.lua:10 / 05_defines.lua:16 |
| `NGame.LAG_DAYS_FOR_PAUSE` | 25 | 100 | Simulation pacing and multiplayer lag thresholds | 00_defines.lua:11 / 05_defines.lua:17 |
| `NGame.COMBAT_LOG_MAX_MONTHS` | 12 | 12 | Retained history or log window | 00_defines.lua:15 / inherit |
| `NGame.AIR_LOG_TIMEOUT_HOURS` | 24 | 24 | Retained history or log window | 00_defines.lua:18 / inherit |
| `NResistance.GARRISON_LOG_MAX_MONTHS` | 12 | 12 | Retained history or log window | 00_defines.lua:581 / inherit |
| `NNavy.NAVAL_COMBAT_RESULT_TIMEOUT_YEARS` | 2 | 2 | Retained history or log window | 00_defines.lua:1679 / inherit |
| `NNavy.CONVOY_LOSS_HISTORY_TIMEOUT_MONTHS` | 24 | 24 | Retained history or log window | 00_defines.lua:1680 / inherit |
| `NMilitary.GENERATE_AI_DIV_COMMAND_HISTORY_ENTRIES` | true | true | Division history generation or duplicate search | 00_defines.lua:822 / inherit |
| `NMilitary.ENTRIES_TO_CHECK_FOR_DUPLICATE` | 2 | 2 | Division history generation or duplicate search | 00_defines.lua:818 / inherit |
| `NMilitary.GENERATE_AI_DIV_COMMAND_MEDALS` | 0.10 | 0.10 | Division history generation or duplicate search | 00_defines.lua:823 / inherit |
| `NMilitary.MAX_ENTRY_ELISION_COUNT` | 4 | 4 | Division history generation or duplicate search | 00_defines.lua:821 / inherit |
| `NCountry.EQUIPMENT_UPGRADE_CHUNK_MAX_SIZE` | 10 | 10 | Distribution batch size | 00_defines.lua:321 / inherit |
| `NCountry.REINFORCEMENT_MANPOWER_CHUNK` | 0.1 | 0.1 | Distribution batch size | 00_defines.lua:320 / inherit |
| `NCountry.INTERPOLATED_FRONT_STEPS_SHORT` | 2 | 2 | Front approximation for non-player countries | 00_defines.lua:376 / inherit |
| `NRailwayGun.RAILWAY_GUN_POSSIBLE_RANGES` | { 30, 15, 45 } | { 30, 15, 45 } | Predefined range choices referenced by index | 00_defines.lua:2294 / inherit |
| `NMilitary.TACTIC_SWAP_FREQUENCEY` | 12 | 12 | Combat tactic swap interval, hours | 00_defines.lua:928 / inherit |
| `NAir.CARRIER_HOURS_DELAY_AFTER_EACH_COMBAT` | 3 | 0 | Carrier battle interval, hours | 00_defines.lua:1337 / 05_defines.lua:593 |
| `NDiplomacy.DIPLOMACY_HOURS_BETWEEN_REQUESTS` | 24 | 24 | Minimum request interval, hours | 00_defines.lua:132 / inherit |
| `NMilitary.REINFORCEMENT_REQUEST_DAYS_FREQUENCY` | 7 | 7 | Request or order interval, days | 00_defines.lua:981 / inherit |
| `NMilitary.ATTACHED_WINGS_ORDER_UPDATE_DAYS` | 5 | 5 | Request or order interval, days | 00_defines.lua:1214 / inherit |
| `NNavy.NAVAL_HOMEBASE_CALCULATION_DISTANCE_CUTOFF` | 550 | 550 | Search distance or mission extent | 00_defines.lua:1585 / inherit |
| `NNavy.MISSION_MAX_REGIONS` | 0 | 0 | Search distance or mission extent | 00_defines.lua:1644 / inherit |
| `NSupply.SUPPLY_PATH_MAX_DISTANCE` | 15 | 15 | Search distance or mission extent | 00_defines.lua:4431 / 05_defines.lua:979 |
| `NNavy.MIN_HOURS_TO_SHUFFLE_NEWLY_ASSIGNED_PATROLS` | 7 * 24 | 7 * 24 | Minimum patrol reshuffle delay, hours | 00_defines.lua:2006 / inherit |

## AI schedules and search

| Key | Vanilla | WA | Workload | Install / WA |
|---|---|---|---|---|
| `NAI.RESEARCH_DAYS_BETWEEN_WEIGHT_UPDATE` | 7 | 7 | Research need weights, days [S] | 00_defines.lua:2399 / inherit |
| `NAI.EQUIPMENT_MARKET_UPDATE_FREQUENCY_DAYS` | 11 | 11 | Equipment market pass, days | 00_defines.lua:2440 / inherit |
| `NAI.UPGRADE_DIVISION_RELUCTANCE` | 7 | 14 | Field upgrade and refit consideration interval | 00_defines.lua:2832 / 05_defines.lua:1449 |
| `NAI.REFIT_SHIP_RELUCTANCE` | 28 | 7 | Field upgrade and refit consideration interval | 00_defines.lua:2836 / 05_defines.lua:1344 |
| `NAI.UPGRADE_PERCENTAGE_OF_FORCES` | 0.20 | 0.2 | Share of forces considered for changes | 00_defines.lua:2833 / 05_defines.lua:1462 |
| `NAI.REFIT_SHIP_PERCENTAGE_OF_FORCES` | 0.1 | 1.0 | Share of forces considered for changes | 00_defines.lua:2837 / 05_defines.lua:1345 |
| `NAI.EQUIPMENT_DESIGN_MAX_FAILED_DAYS` | 60 | 60 | Retention of failed designs or unused templates, days | 00_defines.lua:2829 / inherit |
| `NAI.REMOVE_OBSOLETE_TEMPLATE_DAYS` | 180 | 180 | Retention of failed designs or unused templates, days | 00_defines.lua:2834 / inherit |
| `NAI.MAX_DISTANCE_NAVAL_INVASION` | 200.0 | 200.0 | Invasion search distance or coastline per order | 00_defines.lua:2858 / 05_defines.lua:1079 |
| `NAI.INVASION_COASTAL_PROVS_PER_ORDER` | 24 | 28 | Invasion search distance or coastline per order | 00_defines.lua:2841 / 05_defines.lua:1083 |
| `NAI.DAYS_BETWEEN_CHECK_BEST_DOCTRINE` | 30 | 7 | Best upgrade or doctrine check, days | 00_defines.lua:2535 / 05_defines.lua:1585 |
| `NAI.DAYS_BETWEEN_CHECK_BEST_TEMPLATE` | 7 | 14 | Best upgrade or doctrine check, days | 00_defines.lua:2536 / 05_defines.lua:1590 |
| `NAI.DAYS_BETWEEN_CHECK_BEST_EQUIPMENT` | 7 | 7 | Best upgrade or doctrine check, days | 00_defines.lua:2539 / 05_defines.lua:1595 |
| `NAI.HOURS_BETWEEN_ENCIRCLEMENT_DISCOVERY` | 72 | 24 | Army encirclement search, hours | 00_defines.lua:2712 / 05_defines.lua:1033 |
| `NAI.DAYS_BETWEEN_AIR_PRIORITIES_UPDATE` | 4 | 2 | Air priority refresh, days [A] | 00_defines.lua:2927 / 05_defines.lua:1308 |
| `NAI.MAX_AIR_REGIONS_TO_CARE_ABOUT` | 6 | 15 | Regions considered or wings released per update | 00_defines.lua:3016 / 05_defines.lua:1309 |
| `NAI.MAX_AIR_WINGS_RELEASED_PER_UPDATE` | 1 | 1 | Regions considered or wings released per update | 00_defines.lua:3017 / inherit |
| `NAI.AI_UPDATE_ROLES_FREQUENCY_HOURS` | 48 | 48 | Country roles, hours [N] | 00_defines.lua:3411 / inherit |
| `NAI.AI_NAVAL_GOALS_UPDATE_FREQUENCY_DAYS` | 7 | 7 | Naval objective generation, days [N] | 00_defines.lua:3412 / inherit |
| `NAI.AI_CONVOY_COUNT_CACHE_REBUILD_INTERVAL_HOURS` | 20 | 20 | Convoy recount, hours [N] | 00_defines.lua:3413 / inherit |
| `NAI.CONVOY_RAIDING_TARGET_RECALC_DAYS` | 15 | 15 | Naval objective retargeting, days | 00_defines.lua:3591 / inherit |
| `NAI.STRIKE_FORCE_TARGET_RECALC_DAYS` | 5 | 5 | Naval objective retargeting, days | 00_defines.lua:3592 / inherit |
| `NAI.AI_OBJECTIVE_DEFAULT_TARGET_RECALC_DAYS` | 5 | 5 | Naval objective retargeting, days | 00_defines.lua:3593 / inherit |
| `NAI.UPDATE_SUPPLY_BOTTLENECKS_FREQUENCY_HOURS` | 168 | 168 | Supply checks, hours | 00_defines.lua:3415 / inherit |
| `NAI.UPDATE_SUPPLY_MOTORIZATION_FREQUENCY_HOURS` | 52 | 48 | Supply checks, hours | 00_defines.lua:3418 / 05_defines.lua:1056 |
| `NAI.PEACE_AI_EVALUATE_FOR_SUBJECTS` | true | true | Peace recipients considered per conference turn | 00_defines.lua:3497 / inherit |
| `NAI.PEACE_AI_EVALUATE_FOR_ALLIES` | true | true | Peace recipients considered per conference turn | 00_defines.lua:3498 / inherit |
| `NAI.PEACE_AI_EVALUATE_FOR_NON_ALLIES` | false | false | Peace recipients considered per conference turn | 00_defines.lua:3499 / inherit |
| `NAI.PEACE_AI_EVALUATE_OTHER_IF_CORE` | true | true | Peace recipients considered per conference turn | 00_defines.lua:3500 / inherit |
| `NAI.PEACE_AI_EVALUATE_OTHER_IF_CLAIM` | true | true | Peace recipients considered per conference turn | 00_defines.lua:3501 / inherit |
| `NAI.PEACE_AI_EVALUATE_OTHER_ALWAYS` | false | false | Peace recipients considered per conference turn | 00_defines.lua:3502 / inherit |
| `NAI.AIFC_UPDATE_FREQUENCY_DAYS` | 5 | 5 | Force concentration update, days [F] | 00_defines.lua:3518 / inherit |
| `NAI.AIFC_UNIT_NUDGE_FREQUENCY_DAYS` | 15 | 15 | Division replacement check, average days | 00_defines.lua:3529 / inherit |
| `NAI.AIFC_PATH_MAX_COST` | 7.0 | 7.0 | Force concentration path search extent | 00_defines.lua:3556 / inherit |
| `NAITheatre.AI_THEATRE_GENERATION_HOME_THEATRE_DEPTH_RESTRICTION` | 2 | 2 | Theatre generation, merge and expansion limits | 00_defines.lua:4450 / inherit |
| `NAITheatre.AI_THEATRE_GENERATION_BORDER_SIZE_RESTRICTION` | 7 | 7 | Theatre generation, merge and expansion limits | 00_defines.lua:4451 / inherit |
| `NAITheatre.AI_THEATRE_GENERATION_DEPTH_TO_START_CONSIDERING_BORDERSTATES` | 2 | 2 | Theatre generation, merge and expansion limits | 00_defines.lua:4452 / inherit |
| `NAITheatre.AI_THEATRE_GENERATION_MINIMUM_STATE_COUNT` | 3 | 3 | Theatre generation, merge and expansion limits | 00_defines.lua:4453 / inherit |
| `NAITheatre.AI_THEATRE_GENERATION_MAX_DISTANCE_TO_MERGE` | 200 | 200 | Theatre generation, merge and expansion limits | 00_defines.lua:4454 / inherit |
| `NAITheatre.AI_THEATRE_GENERATION_MAX_DISTANCE_TO_FILL` | 350 | 350 | Theatre generation, merge and expansion limits | 00_defines.lua:4455 / inherit |
| `NAITheatre.AI_THEATRE_STATE_UPDATE_MAX_STATE_COUNT_TO_EXPAND` | 25 | 25 | Theatre generation, merge and expansion limits | 00_defines.lua:4462 / inherit |
| `NAITheatre.AI_THEATRE_BREAKDOWN_MAX_DISTANCE_TO_MERGE` | 200 | 200 | Theatre generation, merge and expansion limits | 00_defines.lua:4465 / inherit |
| `NAITheatre.AI_THEATRE_BREAKDOWN_MIN_STATE_COUNT` | 3 | 3 | Theatre generation, merge and expansion limits | 00_defines.lua:4464 / inherit |
| `NAITheatre.AI_THEATRE_SEARCH_SUPPLY_NODE_MAX_DEPTH` | 5 | 5 | Supply node search depth | 00_defines.lua:4467 / inherit |
| `NAI.RAIDS_CREATE_FREQUENCY_DAYS` | 45 | 45 | Raid creation attempts, days | 00_defines.lua:3576 / inherit |
| `NRaids.MAX_STATE_TARGETS_TO_EVALUATE_PER_HOUR` | 50 | 50 | Hourly raid budgets, separate scans [R] | 00_defines.lua:4545 / inherit |
| `NRaids.MAX_DETECTED_TARGETS_PER_HOUR` | 1 | 1 | Hourly raid budgets, separate scans [R] | 00_defines.lua:4553 / inherit |
| `NAI.AIFC_PATH_COST_ADJ_NORMAL` | 1.0 | 1.0 | Path costs change reach under the same search budget | 00_defines.lua:3557 / inherit |
| `NAI.AIFC_PATH_COST_ADJ_RIVER` | 2.0 | 2.0 | Path costs change reach under the same search budget | 00_defines.lua:3559 / inherit |
| `NAI.AIFC_PATH_COST_ADJ_RIVER_LARGE` | 3.0 | 3.0 | Path costs change reach under the same search budget | 00_defines.lua:3560 / inherit |
| `NAI.AIFC_PATH_COST_ADJ_STRAIT` | 4.0 | 4.0 | Path costs change reach under the same search budget | 00_defines.lua:3558 / inherit |
| `NAI.AIFC_PATH_COST_HAS_NAVAL_BASE` | 0.5 | 0.5 | Path costs change reach under the same search budget | 00_defines.lua:3571 / inherit |
| `NAI.AIFC_PATH_COST_HAS_SUPPLY_HUB` | 0.5 | 0.5 | Path costs change reach under the same search budget | 00_defines.lua:3570 / inherit |
| `NAI.AIFC_PATH_COST_PER_FORT_LEVEL` | 0.3 | 0.3 | Path costs change reach under the same search budget | 00_defines.lua:3569 / inherit |
| `NAI.AIFC_PATH_COST_RAILWAY_CONNECTION` | 0.75 | 0.75 | Path costs change reach under the same search budget | 00_defines.lua:3572 / inherit |
| `NAI.AIFC_PATH_COST_TRN_DESERT` | 1.2 | 1.2 | Path costs change reach under the same search budget | 00_defines.lua:3563 / inherit |
| `NAI.AIFC_PATH_COST_TRN_FOREST` | 1.2 | 1.2 | Path costs change reach under the same search budget | 00_defines.lua:3562 / inherit |
| `NAI.AIFC_PATH_COST_TRN_HILLS` | 1.2 | 1.2 | Path costs change reach under the same search budget | 00_defines.lua:3564 / inherit |
| `NAI.AIFC_PATH_COST_TRN_JUNGLE` | 3.0 | 3.0 | Path costs change reach under the same search budget | 00_defines.lua:3565 / inherit |
| `NAI.AIFC_PATH_COST_TRN_MARSH` | 3.0 | 3.0 | Path costs change reach under the same search budget | 00_defines.lua:3568 / inherit |
| `NAI.AIFC_PATH_COST_TRN_MOUNTAINS` | 3.0 | 3.0 | Path costs change reach under the same search budget | 00_defines.lua:3561 / inherit |
| `NAI.AIFC_PATH_COST_TRN_PLAINS` | 0.8 | 0.8 | Path costs change reach under the same search budget | 00_defines.lua:3566 / inherit |
| `NAI.AIFC_PATH_COST_TRN_URBAN` | 1.0 | 1.0 | Path costs change reach under the same search budget | 00_defines.lua:3567 / inherit |

## Display, loading and memory

| Key | Vanilla | WA | Workload | Install / WA |
|---|---|---|---|---|
| `NRaids.MAX_TARGETS_TO_UPDATE_PER_FRAME` | 100 | 50 | Raid icon refresh budget per frame [R] | 00_defines.lua:4589 / 05_defines.lua:1655 |
| `NRaids.RAID_TARGET_ITEM_POOL_SIZE` | 512 | 512 | Raid UI pool reservation | 00_defines.lua:4546 / inherit |
| `NRaids.RAID_TYPE_ICON_ITEM_POOL_SIZE` | 512 | 512 | Raid UI pool reservation | 00_defines.lua:4547 / inherit |
| `NGraphics.MAX_MESHES_LOADED_PER_FRAME` | 10 | 10 | Meshes loaded per frame or texture count | 00_graphics.lua:744 / inherit |
| `NGraphics.MAX_NUMBER_OF_TEXTURES` | 10000 | 10000 | Meshes loaded per frame or texture count | 00_graphics.lua:729 / inherit |
| `NGraphics.COUNTRY_FLAG_TEX_MAX_SIZE` | 256 | 2048 | Flag texture dimensions or allocation | 00_graphics.lua:940 / 00_magic.lua:1 |
| `NGraphics.COUNTRY_FLAG_MEDIUM_TEX_MAX_SIZE` | 1024 | 1024 | Flag texture dimensions or allocation | 00_graphics.lua:943 / inherit |
| `NGraphics.COUNTRY_FLAG_SMALL_TEX_MAX_SIZE` | 256 | 2048 | Flag texture dimensions or allocation | 00_graphics.lua:946 / 00_magic.lua:2, 06_graphics.lua:21 |
| `NGraphics.COUNTRY_FLAG_STRIPE_TEX_MAX_WIDTH` | absent | 10 | Flag texture dimensions or allocation | absent / 00_magic.lua:3 |
| `NGraphics.COUNTRY_FLAG_STRIPE_TEX_MAX_HEIGHT` | absent | 8196 | Flag texture dimensions or allocation | absent / 00_magic.lua:4 |
| `NGraphics.COUNTRY_FLAG_LARGE_STRIPE_MAX_WIDTH` | absent | 41 | Flag texture dimensions or allocation | absent / 00_magic.lua:5 |
| `NGraphics.COUNTRY_FLAG_LARGE_STRIPE_MAX_HEIGHT` | absent | 24000 | Flag texture dimensions or allocation | absent / 00_magic.lua:6 |
| `NGraphics.RAID_ARROW_NAVAL_SUBDIVISIONS` | 20 | 20 | Raid arrow rendering work | 00_graphics.lua:1299 / inherit |
| `NGraphics.RAID_ARROW_LAND_SUBDIVISIONS` | 20 | 20 | Raid arrow rendering work | 00_graphics.lua:1303 / inherit |
| `NInterface.MAX_DECISIONS_IN_DECISION_ALERT_TOOLTIP` | 5 | 5 | Alert tooltip length | 00_graphics.lua:1471 / inherit |
| `NAirGfx.AIRPLANES_CURVE_POINT_DENSITY` | 2.0 | 2.0 | Flight path sampling | 00_graphics.lua:681 / inherit |
| `NAirGfx.BOMBERS_DIVISION_FACTOR` | 30 | 180 | Air entities displayed per region, divisors | 00_graphics.lua:709 / 06_graphics.lua:40 |
| `NAirGfx.MISSILES_DIVISION_FACTOR` | 60 | 180 | Air entities displayed per region, divisors | 00_graphics.lua:710 / 06_graphics.lua:41 |
| `NAirGfx.FIGHTERS_DIVISION_FACTOR` | 30 | 180 | Air entities displayed per region, divisors | 00_graphics.lua:711 / 06_graphics.lua:42 |
| `NAirGfx.SCOUT_PLANE_DIVISION_FACTOR` | 30 | 180 | Air entities displayed per region, divisors | 00_graphics.lua:712 / 06_graphics.lua:43 |
| `NGraphics.MAP_ICONS_STATE_GROUP_CAM_DISTANCE` | 180.0 | 450.0 | Icon grouping and visibility cutoffs | 00_graphics.lua:985 / 06_graphics.lua:29 |
| `NGraphics.VICTORY_POINT_MAP_ICON_TEXT_CUTOFF` | {150, 250, 500} | { 250, 300, 500 } | Icon grouping and visibility cutoffs | 00_graphics.lua:950 / 06_graphics.lua:31 |
| `NGraphics.VICTORY_POINT_MAP_ICON_TEXT_CUTOFF_MIN` | 100.0 | 200.0 | Icon grouping and visibility cutoffs | 00_graphics.lua:951 / 06_graphics.lua:33 |
| `NGraphics.VICTORY_POINT_MAP_ICON_TEXT_CUTOFF_MAX` | 800.0 | 800.0 | Icon grouping and visibility cutoffs | 00_graphics.lua:952 / 06_graphics.lua:34 |
| `NGraphics.VICTORY_POINT_MAP_ICON_DOT_CUTOFF_MIN` | 100.0 | 250.0 | Icon grouping and visibility cutoffs | 00_graphics.lua:953 / 06_graphics.lua:35 |
| `NGraphics.VICTORY_POINT_MAP_ICON_DOT_CUTOFF_MAX` | 1000.0 | 1000.0 | Icon grouping and visibility cutoffs | 00_graphics.lua:954 / 06_graphics.lua:36 |
| `NGraphics.PROVINCE_NAME_DRAW_DISTANCE` | 500.0 | 500.0 | Visible range | 00_graphics.lua:758 / inherit |
| `NGraphics.DIRECTION_POINTER_DRAW_DISTANCE` | 1200.0 | 1200.0 | Visible range | 00_graphics.lua:759 / inherit |
| `NGraphics.RAID_MAP_ICON_DRAW_DISTANCE_MIN` | 10.0 | 10.0 | Visible range | 00_graphics.lua:1312 / inherit |
| `NGraphics.RAID_MAP_ICON_DRAW_DISTANCE_MAX` | 500.0 | 500.0 | Visible range | 00_graphics.lua:1313 / inherit |
| `NGraphics.RAID_MAP_ICON_MAX_DRAW_DISTANCE_IN_RAID_MAP_MODE` | 1600.0 | 1600.0 | Visible range | 00_graphics.lua:1314 / inherit |
| `NGraphics.NAVAL_DOMINANCE_ICON_MAX_DRAW_DISTANCE` | 1000.0 | 1000.0 | Visible range | 00_graphics.lua:1319 / inherit |
| `NGraphics.ROOT_FRONT_MAX_INTERSECTION_TESTS_FRONT` | 30 | 30 | Front drawing intersection checks | 00_graphics.lua:791 / inherit |
| `NGraphics.ROOT_FRONT_MAX_INTERSECTION_TESTS_ORDER` | 25 | 25 | Front drawing intersection checks | 00_graphics.lua:792 / inherit |
| `NGraphics.GRADIENT_BORDERS_FIELD_COUNTRY_REFRESH` | 10 | 10 | Border rebuild threshold, range or repaint frequency | 00_graphics.lua:864 / inherit |
| `NGraphics.GRADIENT_BORDERS_OPTIMIZATION_RANGE` | 30.0 | 30.0 | Border rebuild threshold, range or repaint frequency | 00_graphics.lua:904 / inherit |
| `NGraphics.GRADIENT_BORDERS_REFRESH_FREQ` | 0.12 | 0.12 | Border rebuild threshold, range or repaint frequency | 00_graphics.lua:905 / inherit |
| `NGraphics.MAPICON_GROUP_PASSES` | 20 | 20 | Map icons grouped per frame | 00_graphics.lua:989 / inherit |
| `NGraphics.DIVISION_NAMES_GROUP_MAX_TOOLTIP_ENTRIES` | 15 | 15 | Name list display limit | 00_graphics.lua:1005 / inherit |
| `NGraphics.NAMES_GROUP_MAX_NAME_LIST_ENTRIES` | 25 | 25 | Name list display limit | 00_graphics.lua:1006 / inherit |
| `NInterface.SLOW_INTERFACE_THRESHOLD` | 5000 | 5000 | Debug warning threshold in microseconds, diagnostic only | 00_graphics.lua:1484 / inherit |
