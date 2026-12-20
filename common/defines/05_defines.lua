-- Force a checksum change by editing this line.

-- DEPRECATED DEFINES - do not set these here. hoi4.exe 1.20.2.0 loads them but no game code reads
-- them (decompile 2026-12-18: only the loader, the destructor and static init touch the global,
-- and the NAI:: name getter is referenced only by the define registry). Any value has no effect.
--   NAI.MAX_MISSION_PER_TASKFORCE                 (WA set 0/1.5/6/1.5/4/2/2/0/0/10 - removed 2026-12-18)
--   NAI.MAX_PATROL_TO_STRIKE_FORCE_RATIO          (WA set 50 - removed 2026-12-18)
--   NAI.STRIKE_FORCE_TARGET_RECALC_DAYS           (never set by WA)
--   NAI.NAVAL_STRIKE_FORCE_OBJECTIVE_IMPORTANCE   (never set by WA)
-- Re-check after a game patch before relying on any of them (see wa-engine-decompile skill).

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- Game

NDefines.NGame.END_DATE = "1952.1.1.1"
NDefines.NGame.DECISION_ALERT_TIMEOUT_DAYS = 7										-- Days left when player will be alerted about timing out events or decisions
NDefines.NGame.LAG_DAYS_FOR_LOWER_SPEED = 300										-- Days of client lag for decrease of gamespeed
NDefines.NGame.LAG_DAYS_FOR_PAUSE = 100												-- Days of client lag for pause of gamespeed.
NDefines.NGame.EVENT_TIMEOUT_DEFAULT = 7											-- Default days before an event times out if not scripted
NDefines.NGame.GAME_SPEED_SECONDS = { 0.5, 0.24, 0.20, 0.08, 0.0 }					-- Game speed
NDefines.NGame.HANDS_OFF_START_TAG = "BHU"

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- Diplomacy


NDefines.NDiplomacy.REVOKE_GUARANTEE_COST = 100
NDefines.NDiplomacy.GUARANTEE_COST = 10												-- Scale with the number of already guaranteed countries.

NDefines.NDiplomacy.LICENSE_ACCEPTANCE_OPINION_FACTOR = 0.1							-- Opinion modifier for acceptance of license production requests.
NDefines.NDiplomacy.LICENSE_ACCEPTANCE_PUPPET_BASE = 200							-- Acceptance modifier for puppets requesting production licenses.
NDefines.NDiplomacy.LICENSE_ACCEPTANCE_TECH_DIFFERENCE = 5 							-- Acceptance modifier for each year of technology difference.
NDefines.NDiplomacy.LICENSE_ACCEPTANCE_TECH_DIFFERENCE_BASE = 10    				-- Acceptance base for tech difference
NDefines.NDiplomacy.LICENSE_ACCEPTANCE_SAME_FACTION = 150							-- Acceptance modifier for being in the same faction

NDefines.NDiplomacy.JOIN_FACTION_LIMIT_CHANGE_AT_WAR = 0.75							-- if in defensive war this or your modifier is counted as limit to join factions (so if you have 80% join limit this now means you can join at 50%)

NDefines.NDiplomacy.VOLUNTEERS_PER_TARGET_PROVINCE = 0.005							-- Each province owned by the target country contributes this amount of volunteers to the limit.
NDefines.NDiplomacy.VOLUNTEERS_PER_COUNTRY_ARMY = 0.05								-- Each army unit owned by the source country contributes this amount of volunteers to the limit.

NDefines.NDiplomacy.TROOP_FEAR = 0 													-- Impact on troops on borders when deciding how willing a nation is to trade
NDefines.NDiplomacy.FLEET_FEAR = 0													-- Impact on troops on borders when deciding how willing a nation is to trade
NDefines.NDiplomacy.BASE_SEND_ATTACHE_COST = 50										-- Political power cost to send attache

NDefines.NDiplomacy.EMBARGO_THREAT_THRESHOLD = 50									-- Target-generated threat threshold to allow embargo (affected by modifiers)
NDefines.NDiplomacy.NAVAL_BLOCKADE_THREAT_THRESHOLD = 150							-- Target-generated threat threshold to allow naval blockade

NDefines.NDiplomacy.LL_TO_OVERLORD_AUTONOMY_DAILY_BASE = 0.0						-- If puppet lend leases equipment to overlord of at least same tech level as they have, they gain autonomy
NDefines.NDiplomacy.LL_TO_OVERLORD_AUTONOMY_DAILY_FACTOR = 0.0						-- If puppet lend leases equipment to overlord of at least same tech level as they have, they gain autonomy
NDefines.NDiplomacy.LL_TO_PUPPET_AUTONOMY_DAILY_BASE = 0.0							-- If overlord lend leases equipment to puppet of higher tech level as they have, puppet losses autonomy
NDefines.NDiplomacy.LL_TO_PUPPET_AUTONOMY_DAILY_FACTOR = 0.0						-- If overlord lend leases equipment to puppet of higher tech level as they have, puppet losses autonomy

NDefines.NDiplomacy.TENSION_JOIN_ATTACKER = 0										-- scale of the amount of tension added when country joins attacker side
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- Politics


NDefines.NPolitics.ARMY_LEADER_COST = 2												-- cost for recruiting new leaders, 'this value' * number_of_existing_leaders_of_type
NDefines.NPolitics.NAVY_LEADER_COST = 2												-- command power cost for recruiting new leaders, 'this value' * number_of_existing_leaders_of_type
NDefines.NPolitics.ARMY_LEADER_MAX_COST = 80										-- max cost BEFORE modifiers
NDefines.NPolitics.NAVY_LEADER_MAX_COST = 80										-- max cost BEFORE modifiers
NDefines.NPolitics.BASE_POLITICAL_POWER_INCREASE = 1.5								-- Weekly increase of PP.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- Trade


NDefines.NTrade.BASE_TRADE_FACTOR = 55												-- This is the base trade factor
NDefines.NTrade.RELATION_TRADE_FACTOR = 2											-- Trade factor is modified by Opinion value times this
NDefines.NTrade.DISTANCE_TRADE_FACTOR = -0.02										-- Trade factor is modified by distance times this
NDefines.NTrade.PARTY_SUPPORT_TRADE_FACTOR = 0										-- Trade factor bonus at the other side having 100 % party popularity for my party
NDefines.NTrade.ANTI_MONOPOLY_TRADE_FACTOR = 0										-- This is added to the factor value when anti-monopoly threshold is exceeded


----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- Characters


-- WA splits vanilla's single "theorist" slot into army/navy/air_theorist (see common/idea_tags/00_idea.txt).
-- The legacy "theorist" entry must not be listed here: the slot no longer exists, so the officer corps view
-- asks for a "theorist_cost_factor" modifier that was never registered (lexer.cpp "dynamic token does not exist").
NDefines.NCharacter.OFFICER_CORP_ADVISOR_ENTRIES_IN_MENU = { "high_command", "army_theorist", "navy_theorist", "air_theorist", "army_chief", "air_chief", "navy_chief" }
--NDefines.NCharacter.DEFAULT_PP_COST_FOR_POLITICAL_ADVISOR = 100
NDefines.NCharacter.ADVISOR_PROMOTION_COST = 5										-- Cost to promote someone to advisor
NDefines.NCharacter.SPECIALIST_ADVISOR_MIN_RANK = 3
NDefines.NCharacter.EXPERT_ADVISOR_MIN_RANK = 5
NDefines.NCharacter.GENIUS_ADVISOR_MIN_RANK = 7

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- Country



NDefines.NCountry.BASE_RESEARCH_SLOTS = 1
-- NDefines.NCountry.SUPPLY_FROM_DAMAGED_INFRA removed: the key is NSupply, not NCountry, so this bound nothing and campaigns always ran at vanilla's 0.15, not the 0.01 written here. Deletion changes no behaviour; user ruling 2026-08-18 is to keep vanilla's 0.15 rather than relocate the 0.01.

NDefines.NCountry.INVASION_REPORT_EXPERATION_DAYS = 30								-- Invasion experation days
NDefines.NCountry.SUPPLY_CONVOY_FACTOR = 0.3										-- How many convoys each supply needs
NDefines.NCountry.CONVOY_RANGE_FACTOR = 1.1                     				    -- how much range affects convoy need
NDefines.NCountry.FUEL_LEASE_CONVOY_RATIO = 0.00005									-- num convoys needed per fuel land lease

-- NDefines.NCountry.SUPPLY_PORT_LEVEL_THROUGHPUT removed: the key is NBuildings, not NCountry, so this bound nothing. Vanilla NBuildings value is the same 3 - and it is not the port supply-flow cap (documentation/WA_AI_LOGISTICS_MODEL.md section 4).
NDefines.NCountry.EVENT_PROCESS_OFFSET = 7											-- Events are checked every X day per country or state (1 is ideal, but CPU heavy)

NDefines.NCountry.AIR_SUPPLY_CONVERSION_SCALE = 0.01								-- Conversion scale for planes to air supply
NDefines.NCountry.AIR_SUPPLY_DROP_EXPIRATION_HOURS = 48							-- Air drop length after being dropped

NDefines.NCountry.REINFORCEMENT_EQUIPMENT_DELIVERY_SPEED = 0.1						-- Modifier for army equipment reinforcement speed

NDefines.NCountry.RESISTANCE_STRENGTH_FROM_VP = 0.0015								-- How much strength ticking speed gives each VP score

-- NDefines.NCountry.POLITICAL_POWER_CAP removed: absent from 1.19.2, the cap is the pair POLITICAL_POWER_LOWER_CAP / _UPPER_CAP (vanilla -500 / 2000). The 5000 written here never applied; user ruling 2026-08-18 is to keep vanilla rather than port it.

NDefines.NCountry.MAJOR_MIN_FACTORIES = 70											-- need at least these many factories to become a major

NDefines.NCountry.BASE_FUEL_GAIN_PER_OIL = 1.1										-- base amount of fuel gained hourly per excess oil
NDefines.NCountry.STARTING_FUEL_RATIO = 0.8											-- starting fuel ratio compared to max fuel for countries

-- NDefines.NCountry.GIE_CAPITULATION_WARSCORE_LEGITIMACY_FACTOR removed: the engine's key is GIE_CAPITULATION_LEGITIMACY_WARSCORE_FACTOR (same words, different order), vanilla 0.5. The 4.0 written here never applied; user ruling 2026-08-18 is to keep vanilla rather than port it.
NDefines.NCountry.GIE_EXILE_AIR_START_EXPERIENCE = 300	 							--Starting experience for exile airwings
NDefines.NCountry.GIE_ESCAPING_DIVISIONS_XP_BOOST = 50.0
NDefines.NCountry.GIE_ESCAPING_DIVISIONS_EQUIPMENT_RATIO = 0.8 						-- Base equipment ratio on escaped troops.
NDefines.NCountry.GIE_ESCAPING_DIVISIONS_AMOUNT_RATIO = 0.005 						-- Ratio on amount of divisions that escapes. Scales with starting legitimacy
NDefines.NCountry.GIE_EXILE_TROOPS_DEPLOY_TRAINING_MAX_LEVEL = 12					--Max XP exile troops can receive from training

NDefines.NCountry.VICTORY_POINTS_IMPORTANCE_FACTOR = 50.0							-- State victory points importance factor for AI and calculations
NDefines.NCountry.ATTACHE_XP_SHARE = 0.15											-- Country received xp from attaches

NDefines.NCountry.SURRENDER_LIMIT_REDUCTION_PER_COLLABORATION = 0.1 				--each percent of collaboration will lower surrender limit by this percentage
NDefines.NCountry.NUM_DAYS_TO_FULLY_DELETE_STOCKPILED_EQUIPMENT = 365				-- time in days to fully delete equipments from stockpile. when you delete an equipment, they go to a temporary hidden pool which still can be seized

NDefines.NCountry.SPECIAL_FORCES_CAP_BASE = 0.02									-- Max ammount of special forces battalions is total number of non-special forces battalions multiplied by this and modified by a country modifier
NDefines.NCountry.SPECIAL_FORCES_CAP_MIN = 10										-- You can have a minimum of this many special forces battalions, regardless of the number of non-special forces battalions you have, this can also be modified by a country modifier

NDefines.NCountry.BASE_MOBILIZATION_SPEED = 0.01									-- Base speed of manpower mobilization  #in 1/1000 of 1 %

NDefines.NCountry.WAR_SUPPORT_TENSION_IMPACT = 0									-- Total impact of world tension
-- NDefines.NCountry.STATE_VALUE_NON_CORE_STATE_FRACTION removed: absent from 1.19.2, no successor. State value is STATE_VALUE_BASE / _BUILDING_SLOTS_MULT / _MANPOWER_FACTOR, none of them overridden here.

NDefines.NCountry.BOMBING_WAR_SUPPORT_PENALTY_SCALE = -0.00015 						-- Scaling of bomber damage to war support impact, will be added weekly as a war support penalty
NDefines.NCountry.MAX_BOMBING_WEEKLY_WAR_SUPPORT_PENALTY = -0.005					-- Max penalty that will gained per week from bomber's damage
NDefines.NCountry.BOMBING_WEEKLY_WAR_SUPPORT_PENALTY_DECAY = 0.002					-- Weekly decay of bomber damage war support penalty
NDefines.NCountry.MAX_BOMBING_WAR_SUPPORT_IMPACT = -0.2								-- Max total penalty from bomber's damage

-- We handle these penalties below directly in the nuclear raid
NDefines.NCountry.NUCLEAR_BOMB_DROP_WAR_SUPPORT_EFFECT_MAX_INFRA = 0				-- Reduce enemy national war support on nuking a province, the value scales with infrastructure up to this number
NDefines.NCountry.NUCLEAR_BOMB_DROP_WAR_SUPPORT_EFFECT_MAX_VP = 0					-- War support will be scaled down if there's less VP than this in the province
NDefines.NCountry.THERMONUCLEAR_BOMB_DROP_WAR_SUPPORT_EFFECT_MAX_INFRA = 0			-- Reduce enemy national war support on nuking a province, the value scales with infrastructure up to this number
NDefines.NCountry.THERMONUCLEAR_BOMB_DROP_WAR_SUPPORT_EFFECT_MAX_VP = 0				-- War support will be scaled down if there's less VP than this in the province

NDefines.NCountry.CONVOYS_BEING_RAIDED_WAR_SUPPORT_PENALTY_SCALE = -0.01			-- Scaling of trade convoy raided to war support impact, will be added weekly as a war support penalty
NDefines.NCountry.MAX_CONVOYS_BEING_RAIDED_WEEKLY_WAR_SUPPORT_PENALTY = -0.01		-- Max penalty that will gained per week from trade convoy raided
NDefines.NCountry.CONVOYS_BEING_RAIDED_WEEKLY_WAR_SUPPORT_PENALTY_DECAY = 0.025		-- Weekly decay of trade convoy raided war support penalty
NDefines.NCountry.MAX_CONVOYS_BEING_RAIDED_WAR_SUPPORT_IMPACT = -0.3				-- Max total penalty from trade convoy raided

NDefines.NCountry.MIN_FOCUSES_FOR_CONTINUOUS = 60									-- Focuses needed to unlock continuous focuses

NDefines.NCountry.FEMALE_UNIT_LEADER_BASE_CHANCE = {
	-- applies as a factor to female unit leader randomization
	-- the values needs to be zero if you don't actually have random portraits
	0.0, -- country leaders
	0.0, -- army leaders
	0.0, -- navy leaders
	0.0, -- air leaders
	0.25, -- operatives
	0.0, -- scientists
}

NDefines.NCountry.BASE_MAX_COMMAND_POWER = 200.0									-- base value for maximum command power


NDefines.NCountry.AIR_VOLUNTEER_PLANES_RATIO = 0.1									-- Ratio for volunteer planes available for sending in relation to sender air force
NDefines.NCountry.AIR_VOLUNTEER_BASES_CAPACITY_LIMIT = 0.1							-- Ratio for volunteer planes available for sending in relation to receiver air base capacity

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- Buildings


NDefines.NBuildings.NAVALBASE_REPAIR_MULT = 0.1										-- Each level of navalbase building repairs X strength. The value is spread on all ships needed reparation. Fe Navalbase lvl 5 x 0.5 str repair = 2.5 str repaired over 10 ships, so each ship repair hourly 0.25 str.
NDefines.NBuildings.BASE_FACTORY_REPAIR = 1.0										-- Default repair rate in percentage before factories are taken into account (1.0 equals 1%).
NDefines.NBuildings.BASE_FACTORY_REPAIR_FACTOR = 2.0								-- Factory speed modifier when repairing.

NDefines.NBuildings.DESTRUCTION_COOLDOWN_IN_WAR = 180								-- Number of days cooldown between removal of buildings in war times
NDefines.NBuildings.RADAR_RANGE_BASE = 10											-- Radar range base, first level radar will be this + min, best radar will be this + max
NDefines.NBuildings.RADAR_RANGE_MIN = 10												-- Radar range (from state center to province center) in measure of map pixels. Exluding techs.
NDefines.NBuildings.RADAR_RANGE_MAX = 130											-- Range is interpolated between building levels 1-15.
NDefines.NBuildings.ANTI_AIR_SUPERIORITY_MULT = 2.0									-- How much air superiority reduction to the enemy does our AA guns? Normally each building level = -1 reduction. With this a 5.0 multiplier.
NDefines.NBuildings.MAX_SHARED_SLOTS = 60											-- Max slots shared by factories
NDefines.NBuildings.SABOTAGE_FACTORY_DAMAGE = 50.0									-- How much damage takes a factory building in sabotage when state is occupied. Damage is mult by (1 + resistance strength), i.e. up to 2 x base value.

NDefines.NBuildings.AIRBASE_CAPACITY_MULT = 100										-- Each level of airbase building multiplied by this, gives capacity (max operational value). Value is int. 1 for each airplane.

NDefines.NBuildings.OWNER_CHANGE_EXTRA_SHARED_SLOTS_FACTOR = 1

NDefines.NBuildings.INFRASTRUCTURE_RESOURCE_BONUS = 0.1								-- multiplactive resource bonus for each level of (non damaged) infrastructure
NDefines.NBuildings.SUPPLY_ROUTE_RESOURCE_BONUS = 0.1  								-- multiplicative resource bonus for having a railway/naval connection to the capital

NDefines.NBuildings.MAX_BUILDING_LEVELS = 55  										-- Max levels a building can have.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- Production
NDefines.NProduction.MAX_MIL_FACTORIES_PER_LINE = 75 --test

NDefines.NProduction.RESOURCE_TO_ENERGY_COEFFICIENT = 1.0							-- How much energy per coal produces
NDefines.NProduction.BASE_ENERGY_COST = 1.0											-- How much energy per factory consumes
NDefines.NProduction.ENERGY_SCALING_COST_BY_FACTORY_COUNT = 0.00					-- Scales energy cost based on the total number of factories

NDefines.NProduction.BASE_FACTORY_SPEED = 0.0 										-- Base factory speed multiplier (how much hoi3 style IC each factory gives).
NDefines.NProduction.POWERED_FACTORY_SPEED = 2.5									-- Powered factory speed multiplier.
NDefines.NProduction.BASE_FACTORY_SPEED_MIL = 0.0 									-- Base factory speed multiplier (how much hoi3 style IC each factory gives).
NDefines.NProduction.POWERED_FACTORY_SPEED_MIL = 2.5								-- Powered factory speed multiplier.
NDefines.NProduction.BASE_FACTORY_SPEED_NAV = 0.0					 				-- Base factory speed multiplier (how much hoi3 style IC each factory gives).
NDefines.NProduction.POWERED_FACTORY_SPEED_NAV = 4.2								-- Powered factory speed multiplier. If you change this, you must also change WA_AI_Capital_Ship_effects.txt.

NDefines.NProduction.LICENSE_EQUIPMENT_BASE_SPEED = -0.35							-- base MIC speed modifier for licensed equipment
NDefines.NProduction.LICENSE_EQUIPMENT_SPEED_NOT_FACTION = -0.25					-- MIC speed modifier for licensed equipment for not being in faction
NDefines.NProduction.LICENSE_EQUIPMENT_TECH_SPEED_PER_YEAR = 0						-- MIC speed modifier for licensed equipment for each year of difference between actual and latest equipment
NDefines.NProduction.LICENSE_EQUIPMENT_TECH_SPEED_MAX_YEARS = 1						-- Maximum years for MIC speed modifier

NDefines.NProduction.CAPITULATE_STOCKPILES_RATIO = 0.7 								-- How much equipment from deployed divisions will be transferred on capitulation

NDefines.NProduction.MAX_EQUIPMENT_RESOURCES_NEED = 6 								-- Max number of different strategic resources an equipment can be dependent on.

NDefines.NProduction.BASE_FACTORY_EFFICIENCY_GAIN = 0.5								-- Base efficiency factor.
NDefines.NProduction.BASE_FACTORY_MAX_EFFICIENCY_FACTOR = 10 						-- Base max efficiency for factories expressed in %.
NDefines.NProduction.BASE_FACTORY_START_EFFICIENCY_FACTOR = 1						-- Base start efficiency for factories expressed in %.

NDefines.NProduction.BASE_FACTORY_EFFICIENCY_VARIANT_CHANGE_FACTOR = 95				-- Base factor for changing production variants in %.
NDefines.NProduction.BASE_FACTORY_EFFICIENCY_PARENT_CHANGE_FACTOR = 95				-- Base factor for changing production parent<->children in %.
NDefines.NProduction.BASE_FACTORY_EFFICIENCY_FAMILY_CHANGE_FACTOR = 90				-- Base factor for changing production with same family in %.
NDefines.NProduction.BASE_FACTORY_EFFICIENCY_ARCHETYPE_CHANGE_FACTOR = 75 			-- Base factor for changing production with same archetype in %.

NDefines.NProduction.EQUIPMENT_MODULE_ADD_XP_COST = 5.0								-- XP cost for adding a new equipment module in an empty slot when creating an equipment variant.
NDefines.NProduction.EQUIPMENT_MODULE_REPLACE_XP_COST = 5.0							-- XP cost for replacing one equipment module with an unrelated module when creating an equipment variant.
NDefines.NProduction.EQUIPMENT_MODULE_CONVERT_XP_COST = 3.0							-- XP cost for converting one equipment module to a related module when creating an equipment variant.
NDefines.NProduction.EQUIPMENT_MODULE_REMOVE_XP_COST = 2.0							-- XP cost for removing an equipment module and leaving the slot empty when creating an equipment variant.

NDefines.NProduction.LICENSE_IC_COST_YEAR_INCREASE = 0.25							-- IC cost equipment for every year of equipment after 1936

NDefines.NProduction.CONVERSION_SPEED_BONUS = 1.0									-- Modifier to the production speed when converting equipment
-- NDefines.NProduction.MIN_NAVAL_EQUIPMENT_CONVERSION_IC_COST_FACTOR removed: the engine renamed the IC pair BASE_* (the RESOURCE pair below kept MIN_*). WA's 0.2 equalled vanilla BASE_*, so nothing was overridden.
-- NDefines.NProduction.MIN_LAND_EQUIPMENT_CONVERSION_IC_COST_FACTOR removed: same rename; WA's 0.9 equalled vanilla BASE_LAND_EQUIPMENT_CONVERSION_IC_COST_FACTOR.
NDefines.NProduction.MIN_NAVAL_EQUIPMENT_CONVERSION_RESOURCE_COST_FACTOR = 0.2		-- Minimum fraction of a naval equipment's strategic resource cost that any conversion will cost.
NDefines.NProduction.MIN_LAND_EQUIPMENT_CONVERSION_RESOURCE_COST_FACTOR = 0			-- Minimum fraction of a land equipment's strategic resource cost that any conversion will cost.

NDefines.NProduction.MIN_FIELD_TO_TRAINING_MANPOWER_RATIO = 0.15
NDefines.NProduction.MIN_POSSIBLE_TRAINING_MANPOWER = 30000							-- How many deployment lines minimum can be training

NDefines.NProduction.MAX_CIV_FACTORIES_PER_LINE = 20								-- Max number of factories that can be assigned a single production line.
NDefines.NProduction.BASE_LICENSE_IC_COST = 0										-- Base IC cost for lended license

NDefines.NProduction.DEFAULT_MAX_NAV_FACTORIES_PER_LINE = 10
NDefines.NProduction.CAPITAL_SHIP_MAX_NAV_FACTORIES_PER_LINE = 5
NDefines.NProduction.CONVOY_MAX_NAV_FACTORIES_PER_LINE = 15

NDefines.NProduction.MINIMUM_NUMBER_OF_FACTORIES_TAKEN_BY_CONSUMER_GOODS_PERCENT = 0.05	-- The minimum number of factories we have to put on consumer goods, in percent.
NDefines.NProduction.MILITARY_FACTORY_COHERENCY_BONUS = 250								-- Value we add to the weight of a production line already in progress, if we only have one military factory. (to reduce fluctuating AI production)

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- Market
NDefines.NMarket.IC_TO_CIC_FACTOR = 0.75											-- The factor for mapping IC cost to CIC cost. Should be a positive number.
NDefines.NMarket.MAX_CIV_FACTORIES_PER_CONTRACT = 30								-- Max number of factories that can be assigned for paying single contract.
NDefines.NMarket.LOW_PRICE_LEVEL_FACTOR = 0.67										-- The factor of base equipment price for low price level. Should be in range (0,1]
NDefines.NMarket.HIGH_PRICE_LEVEL_FACTOR = 1.33										-- The factor of base equipment price for high price level. Should be more than 1.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- Operations

NDefines.NOperatives.AGENCY_CREATION_FACTORIES = 20									-- Number of factories used to create an intelligence agency
NDefines.NOperatives.AGENCY_UPGRADE_DAYS = 60										-- Number of days needed to upgrade an intelligence agency

NDefines.NOperatives.MAX_OPERATIVE_SLOT_FROM_AGENCY_UPGRADES = 5					-- max operative slots gained from upgrades
NDefines.NOperatives.CONTROL_TRADE_MAX_INFLUENCE = 50.0								-- The maximum amount of trade influence that can be gained through the control trade mission
NDefines.NOperatives.BOOST_IDEOLOGY_MAX_DRIFT_BY_OPERATIVE = 0.08					-- the maximum drift an operative can cause, a negative value means no maximum
--NDefines.NOperatives.OPERATIVE_BASE_BOOST_IDEOLOGY = 0.02							-- Base amount of daily ideology drift provoked by an operative
NDefines.NOperatives.MIN_NATIONAL_COVERAGE_FOR_BOOST_IDEOLOGY = 0.01				-- Minimum network coverage required to start the mission (the code ensures that a network exists at all)
--NDefines.NOperatives.BOOST_IDEOLOGY_DEFENSE_FACTOR = 0.8							-- multiplied to the target's defense to get the amount of drift to remove from each operative's drift

NDefines.NOperatives.OPERATIVE_BASE_INTEL_NETWORK_GAIN = 0.1						-- Base amount of network strength gain per day provided by an operative
NDefines.NOperatives.INTEL_NETWORK_OPERATIVE_GAIN_STACKING_FACTOR = 0.9				-- When multiple operative are present in the same location, this factor is applied for each operative with a lower gain than the max. So if operatives have the gain [ 3, 1, 2 ] in the same location, it is sorted to [ 1, 2, 3 ] then converted to [ 1*D^2, 2*D^1, 3 ], with D being this define, so if D=0.5 we have [ 0.25, 1, 3 ] and the final gain from operative at this location will be 4.25. Putting this define to 0 is equivalent to considering the maximum value only.
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- Resistance

NDefines.NResistance.GARRISON_MANPOWER_LOST_BY_ATTACK = 0.01 						-- Ratio of manpower lost by garrison at each attack on garrison (this number will be reduced by the hardness of garrison template)
NDefines.NResistance.MIN_DAMAGE_TO_GARRISONS_MODIFIER = 0.25						-- modifier that applies to losses from resistance attack to garrisons at most can be reduced to this amount

NDefines.NResistance.FOREIGN_MANPOWER_MIN_THRESHOLD = 500000000			 			-- The minimum number of Manpower that AI will accept to give at once, in order to avoid many weird little transfer.
NDefines.NResistance.RESISTANCE_TARGET_BASE = 60.0

NDefines.NResistance.RESISTANCE_TARGET_MODIFIER_POP_LOW = -5.0						-- how much we reduce the resistance target
NDefines.NResistance.RESISTANCE_TARGET_MODIFIER_POP_VERY_LOW = -20.0				-- resistance in very low pop states

NDefines.NResistance.RESISTANCE_POP_LOW_CUTOFF = 500000
NDefines.NResistance.RESISTANCE_POP_VERY_LOW_CUTOFF = 200000

NDefines.NResistance.SUPPRESSION_NEEDED_BY_RESISTANCE_POINT = 0.75 					-- Number of suppression point we need for each 1% of resistance
NDefines.NResistance.SUPPRESSION_NEEDED_LOWER_CAP = 15.0							-- if resistance is lower than this value then we always act as though it is at the define for the purpose of suppresion requirements
NDefines.NResistance.SUPPRESSION_NEEDED_UPPER_CAP = 30.0 							-- if resistance is greater than this value then we always act as though it is at the define for the purpose of suppresion requirements

NDefines.NResistance.GARRISON_STR_POW_MANPOWER = 1.4								--Scales impact of manpower deficiency by raising that deficiency to the number here. Formula: efficiency = 1.0 - manpower_deficiency^GARRISON_STR_POW_MANPOWER
NDefines.NResistance.GARRISON_STR_POW_EQUIPMENT = 1.4								--Scales impact of euqipment deficiency by raising that deficiency to the number here. Formula: efficiency = 1.0 - equipment_deficiency^GARRISON_STR_POW_EQUIPMENT

NDefines.NResistance.RESISTANCE_ACTIVITY_CHANCE_AT_MAX_RESISTANCE = 0.200			-- sabotage

NDefines.NResistance.RESISTANCE_TARGET_MODIFIER_OCCUPIED_CAPITULATED = -10.0 		-- resistance target modifier when the enemy is capitulated
NDefines.NResistance.RESISTANCE_TARGET_MODIFIER_OCCUPIED_IS_EXILE_MIN = 2.0   		-- min & max resistance target modifier resistance target modifier for exile countries. interpolated using legitimacy
NDefines.NResistance.RESISTANCE_TARGET_MODIFIER_OCCUPIED_IS_EXILE_MAX = 5.0

NDefines.NResistance.RESISTANCE_TARGET_MODIFIER_STATE_VP = {						-- resistance target modifier pairs for vp. first entry is total vp in state and second entry is amount of target modifier that applies for that threshold
	0,   0.0, -- 0 - 5
	5,   5.0, -- 5 - 20
	20,  10.0, -- 20 - 50
	50,  15.0, -- 50 - ...
}


----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- Railways


-- NDefines.NRailwayGun.RAILWAY_GUN_RANGE removed: 1.19.2 has RAILWAY_GUN_POSSIBLE_RANGES = { 30, 15, 45 } and the range is picked by index in the equipment file. WA already selects the 15 there (common/units/equipment/railway_gun.txt, railway_gun_attack_range_index_in_define = 1; vanilla is 0 = 30), so this write was redundant, not just dead.
NDefines.NRailwayGun.ATTACK_TO_FORTS_MODIFIER_FACTOR = 1.0							-- Forts modifier is calculated by multiplying railway gun attack value with this and dividing by 100
NDefines.NRailwayGun.ATTACK_TO_ENTRENCHMENT_MODIFIER_FACTOR = 1.39					-- Entrenchment modifier is calculated by multiplying railway gun attack value with this and dividing by 100
NDefines.NRailwayGun.ATTACK_TO_BOMBARDMENT_MODIFIER_FACTOR = 0						-- Bombardment modifier is calculated by multiplying railway gun attack value with this and dividing by 100


----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- Technology


NDefines.NTechnology.BASE_TECH_COST = 85											-- Base cost for a tech. multiplied with tech cost and ahead of time penalties
NDefines.NTechnology.BASE_YEAR_AHEAD_PENALTY_FACTOR = 7								-- Base year ahead penalty (THIS IS A CURVED GRAPH, TAKE MULTIPLE REF POINTS)
NDefines.NTechnology.LICENSE_PRODUCTION_TECH_BONUS = 0								-- License production tech bonus

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- Military
NDefines.NMilitary.FIELD_MARSHAL_DIVISIONS_CAP = 12									-- how many divisions a field marshall is limited to. 0 = inf, < 0 = blocked
NDefines.NMilitary.CORPS_COMMANDER_DIVISIONS_CAP = 12								-- how many divisions a corps commander is limited to. 0 = inf, < 0 = blocked
NDefines.NMilitary.FIELD_MARSHAL_ARMIES_CAP = 10									-- how many armies a field marshall is limited to. 0 = inf, < 0 = blocked
NDefines.NMilitary.GARRISON_ORDER_ARMY_CAP_FACTOR = 1.0								-- armies gets increased cap when they are garrisoned

NDefines.NMilitary.PROMOTE_LEADER_CP_COST = 20.0									-- cost of promoting a leader

NDefines.NMilitary.COMBAT_SUPPLY_LACK_ATTACKER_ATTACK = -1.00    					-- attack combat penalty for attacker if out of supply
NDefines.NMilitary.COMBAT_SUPPLY_LACK_ATTACKER_DEFEND = -0.80     					-- defend combat penalty for attacker if out of supply
NDefines.NMilitary.COMBAT_SUPPLY_LACK_DEFENDER_ATTACK = -0.60     					-- attack combat penalty for defender if out of supply
NDefines.NMilitary.COMBAT_SUPPLY_LACK_DEFENDER_DEFEND = -0.40     					-- defend combat penalty for defender if out of supply

-- NDefines.NMilitary.BASE_COMBAT_WIDTH removed: absent from 1.19.2, combat width is per-terrain now. WA owns common/terrain/00_terrain.txt and already sets plains = 90 there.
-- NDefines.NMilitary.ADDITIONAL_COMBAT_WIDTH removed: same, superseded by the per-terrain combat_width values.

--NDefines.NMilitary.PLAN_COHESION_WEIGHTS = { 1.0, 40.0, 80.0, 100.0 }				-- for each cohesion setting, how keen on relocating from distance should we be? (default 1.0), higher weight = shorter max distance
NDefines.NMilitary.COHESION_IMMOBILE_PLANNING_SPEED_MULTIPLIER = 0.25				-- If using the 'immobile' cohesion setting, factor ALL planning speed growth by this

NDefines.NMilitary.MIN_SUPPLY_CONSUMPTION = 0.01									-- minimum value of supply consumption that a unit can get

NDefines.NMilitary.EQUIPMENT_COMBAT_LOSS_FACTOR = 1.0	 	   						-- % of equipment lost to strength ratio in combat, so some % is returned if below 1

NDefines.NMilitary.PLANNING_DECAY = 0.001
NDefines.NMilitary.PLAYER_ORDER_PLANNING_DECAY = 0.03								-- Amount of planning lost due to player manual order
NDefines.NMilitary.PLANNING_GAIN = 0.01
NDefines.NMilitary.PLANNING_MAX = 0.1                           					-- can get more from techs
NDefines.NMilitary.PLANNING_CAP_NO_HQ_SCALING = 0.95								-- Max planning scaling when no Army HQ is deployed (vanilla 0.8 = -20%; WA -5%)
NDefines.NMilitary.PLANNING_SPEED_NO_HQ_SCALING = 0.95								-- Same as PLANNING_CAP_NO_HQ_SCALING but for planning speed
NDefines.NMilitary.DIG_IN_FACTOR = 0.01						   						-- bonus factor for each dug-in level

NDefines.NMilitary.ZERO_ORG_MOVEMENT_MODIFIER = -0.25								-- speed impact at 0 org.

NDefines.NMilitary.ACCLIMATIZATION_SPEED_GAIN = 0.05								-- A variable used to balance the overall speed of gaining the acclimatization

NDefines.NMilitary.MAX_DIVISION_BRIGADE_WIDTH = 5									-- Max width of regiments in division designer (non-HQ templates).
NDefines.NMilitary.MAX_DIVISION_BRIGADE_HEIGHT = 5									-- Max height of regiments in division designer (non-HQ templates).
NDefines.NMilitary.MIN_DIVISION_BRIGADE_HEIGHT = 5									-- Min height of regiments in division designer.
NDefines.NMilitary.MAX_DIVISION_SUPPORT_WIDTH = 2									-- Max width of support in division designer (non-HQ templates).
NDefines.NMilitary.MAX_DIVISION_SUPPORT_HEIGHT = 5									-- Max height of support in division designer (non-HQ templates).
NDefines.NMilitary.MAX_REGIMENTAL_SUPPORT_WIDTH = 5									-- Max width of regimental supports in division designer.
NDefines.NMilitary.MAX_REGIMENTAL_SUPPORT_HEIGHT = 2								-- Max height of regimental supports in division designer. Capped at 2 because WA's 19 regimental companies share only 2 same_support_type families (regimental_arty_guns, regimental_at_guns) and the engine allows one company per family per regiment - a 3rd row can never offer anything. Raise this only together with a new same_support_type family.
NDefines.NMilitary.MAX_HQ_BATTALION_WIDTH = 1										-- Max width of regiments in division designer (Army HQ templates).
NDefines.NMilitary.MAX_HQ_BATTALION_HEIGHT = 4										-- Max height of regiments in division designer (Army HQ templates).
NDefines.NMilitary.MAX_HQ_SUPPORT_WIDTH = 1											-- Max width of support in division designer (Army HQ templates).
NDefines.NMilitary.MAX_HQ_SUPPORT_HEIGHT = 4										-- Max height of support in division designer (Army HQ templates).
NDefines.NMilitary.MAX_HQ_REGIMENTAL_SUPPORT_WIDTH = 0								-- Max width of regimental supports in division designer (Army HQ templates).
NDefines.NMilitary.MAX_HQ_REGIMENTAL_SUPPORT_HEIGHT = 0								-- Max height of regimental supports in division designer (Army HQ templates).
NDefines.NMilitary.REGIMENTAL_SUPPORT_REQUIRED_BATTALIONS = { 3, 3 }  				-- For each regimental support row, how many battalions are required in the regiment to be able to place a support in that row.
NDefines.NMilitary.AI_BATTALION_BUILD_ORDER = {	1,  4,  7,  10, 13,                 -- When the AI is deciding where to place battalions, it tries to place it in the position with the lowest number according to this grid.
												2,  5,  8,  11, 14,
												3,  6,  9,  12, 15,
												16, 18, 20, 22, 24,
												17, 19, 21, 23, 25 }

NDefines.NMilitary.BASE_DIVISION_BRIGADE_GROUP_COST = 0								--Base XP cost to unlock a regiment slot,
NDefines.NMilitary.BASE_DIVISION_BRIGADE_CHANGE_COST = 5							--Base XP cost to change a regiment column.
NDefines.NMilitary.BASE_DIVISION_SUPPORT_SLOT_COST = 1 								--Base XP cost to unlock a support slot
NDefines.NMilitary.REGIMENTAL_SUPPORT_SLOT_COST_MULTIPLIER = 1	 					-- Regimental support slot costs are scaled by this value compared to normal support slots

NDefines.NMilitary.UNIT_LEADER_ASSIGN_TRAIT_COST = 5								-- cost to assign a new trait to a unit leader

--NDefines.NMilitary.PLAN_EXECUTE_CAREFUL_LIMIT = 10								-- When looking for an attach target, this score limit is required in the battle plan to consider province for attack
NDefines.NMilitary.PLAN_EXECUTE_CAREFUL_MAX_FORT = 7								-- If execution mode is set to careful, units will not attack provinces with fort levels greater than or equal to this

NDefines.NMilitary.BATALION_CHANGED_EXPERIENCE_DROP = 0.75							-- Division experience drop if unit has different batalion

NDefines.NMilitary.MAX_ARMY_EXPERIENCE = 999										--Max army experience a country can store
NDefines.NMilitary.MAX_NAVY_EXPERIENCE = 999										--Max navy experience a country can store
NDefines.NMilitary.MAX_AIR_EXPERIENCE = 999											--Max air experience a country can store

NDefines.NMilitary.UNIT_EXPERIENCE_PER_COMBAT_HOUR = 0.00060
NDefines.NMilitary.FIELD_EXPERIENCE_SCALE = 0.0015
NDefines.NMilitary.FIELD_EXPERIENCE_MAX_PER_DAY = 1									-- Most xp you can gain per day

NDefines.NMilitary.XP_DECAY_RATE_PER_HOUR_IN_COMBAT = 0.00125						-- you get reduced XP as combat drags

NDefines.NMilitary.ARMOR_VS_AVERAGE = 0.4			                				-- how to weight in highest armor & pen vs the division average

NDefines.NMilitary.LAND_COMBAT_STR_ARMOR_DEFLECTION_FACTOR = 0.5					-- damage reduction if armor outclassing enemy
NDefines.NMilitary.LAND_COMBAT_ORG_ARMOR_DEFLECTION_FACTOR = 0.5					-- damage reduction if armor outclassing enemy

NDefines.NMilitary.PIERCING_THRESHOLDS = {											-- Our piercing / their armor must be this value to deal damage fraction equal to the index in the array below [higher number = higher penetration]. If armor is 0, 1.00 will be returned.
	1.30,
	1.1,
	1.0,
	0.9,
	0.75,
	0.5,
	0.00, --there isn't much point setting this higher than 0
}
NDefines.NMilitary.PIERCING_THRESHOLD_DAMAGE_VALUES = {								-- 0 armor will always receive maximum damage (so add overmatching at your own peril). the system expects at least 2 values, with no upper limit.
	1.00,
	0.90,
	0.80,
	0.70,
	0.60,
	0.55,
	0.50,
}

NDefines.NMilitary.LAND_EQUIPMENT_BASE_COST = 4										-- Cost in XP to upgrade a piece of equipment one level is base + ( total levels * ramp )
NDefines.NMilitary.LAND_EQUIPMENT_RAMP_COST = 2
NDefines.NMilitary.NAVAL_EQUIPMENT_BASE_COST = 4
NDefines.NMilitary.NAVAL_EQUIPMENT_RAMP_COST = 2
NDefines.NMilitary.AIR_EQUIPMENT_BASE_COST = 4
NDefines.NMilitary.AIR_EQUIPMENT_RAMP_COST = 2

----------- NMilitary but relevant for AI, makes attacks more human like

NDefines.NMilitary.PLAN_SPREAD_ATTACK_WEIGHT = 0.5									-- The higher the value, the less it should crowd provinces with multiple attacks. Minimum Value is 0.5, lower values cause crashes.

NDefines.NMilitary.PLAN_MAX_PROGRESS_TO_JOIN = 1000000.0							--  "Progress" refers to the sum of organization of all divisions. Only if that sum is below the threshold (0.5 vanilla) will certain support attacks be executed

NDefines.NMilitary.PLAN_AREA_DEFENSE_ENEMY_UNIT_FACTOR = -100.0						-- Factor applied to province score in area defense order per enemy unit in that province, stops ai from shuffling defense orders
NDefines.NMilitary.PLAN_AREA_DEFENSE_ENEMY_CONTROLLER_SCORE = -100.0				-- Score applied to provinces in the defense area order controlled by enemies, stops ai from shuffling defense orders
NDefines.NMilitary.PLAN_AREA_DEFENSE_HAS_RAIL_IMPORTANCE = 0.0					-- [sov-hub-defense] Rail junctions stay out of area-defence candidates; AREA_DEFENSE_SETTING_RAILWAYS is on only for the supply-node score. The engine spreads an order's divisions round-robin over every province scoring > 0, so a junction would take a hub's share.
NDefines.NMilitary.MIN_VP_NEEDED_FOR_DEFENSE_ORDER_ASSIGNMENTS = 500.0			-- [sov-hub-defense] VP no longer makes a province an area-defence candidate (buffer orders force the VP setting on). Strictly above this, capped at VP_MAX_PROVINCE_WORTH = 500, never holds; the capital bonus is separate and stays.

--NDefines.NMilitary.PLAN_EXECUTE_BALANCED_LIMIT = -20								-- When looking for an attach target, this score limit is required in the battle plan to consider province for attack

NDefines.NMilitary.FRONT_MIN_PATH_TO_REDEPLOY = 3									-- If a units path is at least this long to reach its front location, it will strategically redeploy.

-----------

NDefines.NMilitary.NON_CORE_SUPPLY_SPEED = -0.7				    					-- we are not running on our own VP supply so need to steal stuff along the way
-- NDefines.NMilitary.LAND_COMBAT_COLLATERAL_FACTOR removed: the engine split it into LAND_COMBAT_COLLATERAL_FORT_FACTOR (overridden below) and _INFRA_FACTOR (left at vanilla).

NDefines.NMilitary.ATTRITION_DAMAGE_ORG = 0.08					   					-- damage from attrition to Organisation
NDefines.NMilitary.MAX_OUT_OF_SUPPLY_DAYS = 4 				   						-- how many days of shitty supply until max penalty achieved
NDefines.NMilitary.OUT_OF_SUPPLY_ATTRITION = 2.0                					-- max attrition when out of supply
NDefines.NMilitary.OUT_OF_SUPPLY_MORALE = 0                  						-- max org regain reduction from supply
NDefines.NMilitary.OUT_OF_SUPPLY_SPEED = -1.0                   					-- max speed reduction from supply
-- NDefines.NMilitary.COMBAT_SUPPLY_LACK_IMPACT removed: the engine split it into the four COMBAT_SUPPLY_LACK_{ATTACKER,DEFENDER}_{ATTACK,DEFEND} keys, all four overridden above. Intent it carried (879ccf58b, 2020-12-20): a single -0.6 out-of-supply combat penalty. The four splits are harsher on the attacker (-1.00 / -0.80) and softer on the defender (-0.60 / -0.40), so the wish is superseded, not lost.

NDefines.NMilitary.INFRA_ORG_IMPACT = 0.25											-- scale factor of infra on org regain.
NDefines.NMilitary.STRATEGIC_REDEPLOY_ORG_RATIO = 0.1								-- Ratio of max org while strategic redeployment

NDefines.NMilitary.ARMY_STRATEGIC_DEPLOYMENT_FUEL_MULT = 0.0						-- fuel consumption ratio while doing strategic deployment

NDefines.NMilitary.STRATEGIC_SPEED_INFRA_BASE = 3.0              					-- Base speed of strategic redeployment when not on railways
NDefines.NMilitary.STRATEGIC_SPEED_INFRA_MAX = 5.0              					-- Additional speed of strategic redeployment on max-level infrastructure
NDefines.NMilitary.STRATEGIC_SPEED_RAIL_BASE = 3.0              					-- Base speed of strategic redeployment when on railways
NDefines.NMilitary.STRATEGIC_SPEED_RAIL_MAX = 15.0                					-- Additional speed of strategic redeployment on max-level railways

NDefines.NMilitary.PARACHUTE_COMPLETE_ORG = 0.6									    -- Organisation value (in %) after unit being dropped, regardless if failed, disrupted, or successful.
NDefines.NMilitary.PARACHUTE_ORG_REGAIN_PENALTY_DURATION = 24						-- penalty in org regain after being parachuted. Value is in hours.

NDefines.NMilitary.SLOWEST_SPEED = 3

NDefines.NMilitary.USE_MULTIPLICATIVE_ORG_LOSS_WHEN_MOVING = false
NDefines.NMilitary.HOURLY_ORG_MOVEMENT_IMPACT = -0.5								-- how much org is lost every hour while moving an army.
NDefines.NMilitary.ORG_LOSS_FACTOR_ON_CONQUER = 0.25              					-- percentage of (max) org loss on takign enemy province

NDefines.NMilitary.LEND_LEASE_FIELD_EXPERIENCE_SCALE = 0.000						-- Experience scale for lend leased equipment used in combat.
NDefines.NMilitary.SUPPLY_GRACE = 168												-- troops always carry 10 days of food and supply (HARDCODED, DO NOT CHANGE)
NDefines.NMilitary.SUPPLY_GRACE_MAX_REDUCE_PER_HOUR = 1         					-- supply grace is not decreased instantly when it is buffed temporarily and buff is removed

NDefines.NMilitary.ATTRITION_EQUIPMENT_LOSS_CHANCE = 0.0035							-- Chance for loosing equipment when suffer attrition. Scaled up the stronger attrition is. Then scaled down by equipment reliability. (Was 0.0015; raised to 0.0035 to clear the engine's 10^-5 fixed-point truncation dead zone on high-reliability armor while staying below vanilla's 0.005)

NDefines.NMilitary.ARMY_EXP_BASE_LEVEL = 10

NDefines.NMilitary.TRAINING_MAX_LEVEL = 15
NDefines.NMilitary.DEPLOY_TRAINING_MAX_LEVEL = 10
NDefines.NMilitary.UNIT_EXP_LEVELS = { 0.10,	0.12,	0.13,	0.14,	0.15,	0.16,	0.17,	0.18,	0.19,	0.2,	0.25,	0.3,	0.35,	0.4,	0.45,	0.5,	0.55,	0.6,	0.65,	0.7,	0.75,	0.8,	0.85,	0.9,	0.95 }		-- Experience needed to progress to the next level
NDefines.NMilitary.EXPERIENCE_COMBAT_FACTOR = 0.03
NDefines.NMilitary.TRAINING_EXPERIENCE_SCALE = 30.0
NDefines.NMilitary.TRAINING_ATTRITION = 0.04
NDefines.NMilitary.TRAINING_MIN_STRENGTH = 0.95										-- if strength is less than this, the unit will pause training until it's been reinforced
NDefines.NMilitary.UNIT_EXPERIENCE_SCALE = 0.3

NDefines.NMilitary.RIVER_CROSSING_PENALTY = -0.3                					-- small river crossing
NDefines.NMilitary.RIVER_CROSSING_PENALTY_LARGE = -0.45								-- large river crossing
NDefines.NMilitary.RIVER_CROSSING_SPEED_PENALTY = -0.25								-- small river crossing
NDefines.NMilitary.RIVER_CROSSING_SPEED_PENALTY_LARGE = -0.5						-- large river crossing

NDefines.NMilitary.RETREAT_SPEED_FACTOR = 1.5              						    -- speed bonus when retreating
NDefines.NMilitary.BASE_FORT_PENALTY = -0.18						 				-- fort penalty

NDefines.NMilitary.ENEMY_AIR_SUPERIORITY_IMPACT = -0.5      						-- effect on defense due to enemy air superiorty
	-- Algorithm for AA reduction of enemy air superiority defense penalty = a * (xp / (xp + b)) (see: https://www.desmos.com/calculator/4936qnyxqp for function with vanilla values)
	-- a = ENEMY_AIR_SUPERIORITY_DEFENSE
	-- b = ENEMY_AIR_SUPERIORITY_DEFENSE_STEEPNESS
	-- xp = anti_air ^ 1.5
NDefines.NMilitary.ENEMY_AIR_SUPERIORITY_DEFENSE = 0.75	       						-- more AA attack will approach this amount of help (diminishing returns)
NDefines.NMilitary.ENEMY_AIR_SUPERIORITY_DEFENSE_STEEPNESS = 330	 				-- how quickly defense approaches the max impact diminishing returns curve. This valu emeans 30AA = 25% reduction in enemy air superiority defense penalty = -37.5% resulting penalty

NDefines.NMilitary.ENEMY_AIR_SUPERIORITY_SPEED_IMPACT = -0.15				   		-- effect on speed due to enemy air superiority

NDefines.NMilitary.COMBAT_MOVEMENT_SPEED = 0.8										-- speed reduction base modifier in combat

NDefines.NMilitary.TRAINING_ORG = 0
NDefines.NMilitary.TRAINING_MAX_DAILY_COUNTRY_EXP = 0.05
NDefines.NMilitary.FUEL_CAPACITY_DEFAULT_HOURS = 48              					-- default capacity if not specified

NDefines.NMilitary.BASE_CAPTURE_EQUIPMENT_RATIO = 0.04								-- after a successful land combat, ratio of the equipments that are being captured/salvaged from enemy's lost equipment
--NDefines.NMilitary.REINFORCE_CHANCE = 0.1                	   						-- base chance to join combat from back line when empty

NDefines.NMilitary.NON_CORE_SUPPLY_AIR_SPEED = -0.4			   						-- we are not running on our own VP supply so need to steal stuff along the way, a bit less due to air supply

NDefines.NMilitary.LAND_AIR_COMBAT_STR_DAMAGE_MODIFIER = 0.01    					-- air global strength damage modifier from CAS
NDefines.NMilitary.LAND_AIR_COMBAT_ORG_DAMAGE_MODIFIER = 0.02    					-- air global org damage modifier from CAS
NDefines.NMilitary.LAND_AIR_COMBAT_MAX_PLANES_PER_ENEMY_WIDTH = 4 					-- how many CAS/TAC can enter a combat depending on enemy width there

NDefines.NMilitary.UNIT_LEADER_INITIAL_TRAIT_SLOT = { 								-- trait slot for 0 level leader
	1.0, -- field marshal
	1.0, -- corps commander
	1.0, -- navy general
	0.0, -- operative
}
NDefines.NMilitary.UNIT_LEADER_TRAIT_SLOT_PER_LEVEL = { 							-- num extra traits on each level
	1.0, -- field marshal
	1.0, -- corps commander
	1.0, -- navy general
	1.0, -- operative
}
NDefines.NMilitary.UNIT_LEADER_USE_NONLINEAR_XP_GAIN = false     				    -- Whether unit leader XP gain is scaled by 1/<nr_of_traits>
NDefines.NMilitary.DIVISIONAL_COMMANDER_TRAIT_XP_REQUIREMENT = 500.0				--Get a trait if any valid options & xp gained >= this
NDefines.NMilitary.FIELD_OFFICER_PROMOTION_PENALTY = 0								--Amount of division experience lost when promoting a commander (reduced by modifiers)
--NDefines.NMilitary.GENERATE_AI_DIV_COMMAND_HISTORY_ENTRIES = false				--Should we generate history entries for the AI (may cause savegame bloat)
NDefines.NMilitary.NUM_DAYS_FOR_OPERATION_ENTRY = 30								--Number of days that a unit must have been on a particular active order instance to receive a history entry.

NDefines.NMilitary.LAND_COMBAT_COLLATERAL_FORT_FACTOR = 0.03						-- Factor to scale collateral damage to forts with.

NDefines.NMilitary.ARMY_MOVEMENT_FUEL_MULT = 1.0                                    -- fuel consumption ratio while moving
NDefines.NMilitary.ARMY_COMBAT_FUEL_MULT = 0                                      -- fuel consumption ratio in combat (plus ARMY_MOVEMENT_FUEL_MULT if you are also moving. ie offensive combat)
NDefines.NMilitary.ARMY_MAX_FUEL_FLOW_MULT = 0.52
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- Air
NDefines.NAir.AIR_INVASION_PREPARE_DAYS = 30										-- base days needed to prepare an airborne invasion
NDefines.NAir.AIR_INVASION_PLAN_CAP = 1												-- base cap of airborne invasions can be planned at the same time
NDefines.NAir.BASE_AIR_INVASION_DIVISION_CAP = 1									-- base cap of divisions that can be assigned in a airborne invasion

NDefines.NAir.AI_ALLOWED_PLANES_KEPT_IN_RESERVE = 0.1								--AI allowed planes is reduced by this percentage. Overflow will be distributed to the next valid order. Worst case, this will result in this % of planes no being assigned any order.

NDefines.NAir.LEND_LEASED_EQUIPMENT_EXPERIENCE_GAIN = 0.0							-- Value used for equipment

NDefines.NAir.AIR_WING_XP_MAX = 1000.0				 								-- Per plane XP.
NDefines.NAir.AIR_WING_XP_LEVELS = { 100, 300, 700, 900 }							-- Experience needed to progress to the next level
NDefines.NAir.AIR_WING_XP_TRAINING_MAX = 300.0		 								-- Max average XP achieved with training.
NDefines.NAir.AIR_WING_XP_TRAINING_MISSION_GAIN_DAILY = 3.0		 					-- Daily gain when running training exercise mission
NDefines.NAir.AIR_WING_XP_TRAINING_MISSION_ACCIDENT_FACTOR = 0.75	 				-- Training exercises cause more accidents

NDefines.NAir.CAPACITY_PENALTY = 2													-- scales penalty of having overcrowded bases.
NDefines.NAir.AIR_WING_MAX_SIZE = 500 												-- Max amount of airplanes in wing
NDefines.NAir.MISSION_EFFICIENCY_MULT_AT_LACK_OF_FUEL = 0.05		 				-- multiplier for mission efficiency when a base lacks fuel
NDefines.NAir.AIR_DEPLOYMENT_DAYS = 7												-- Days to deploy one air wing
NDefines.NAir.AIR_WING_COUNTRY_XP_FROM_TRAINING_FACTOR = 0.01						-- Factor on country Air XP gained from wing training
NDefines.NAir.FIELD_EXPERIENCE_MAX_PER_DAY = 2.0									-- Most xp you can gain per day

NDefines.NAir.FIELD_EXPERIENCE_SCALE = 0.0001
NDefines.NAir.CLOSE_AIR_SUPPORT_EXPERIENCE_SCALE = 0.0005							-- How much the experinence gained by CAS is scaled

NDefines.NAir.AIR_WING_MAX_STATS_ATTACK = 10000										-- Max stats
NDefines.NAir.AIR_WING_MAX_STATS_DEFENCE = 10000
NDefines.NAir.AIR_WING_MAX_STATS_AGILITY = 10000
NDefines.NAir.AIR_WING_MAX_STATS_SPEED = 5000
NDefines.NAir.AIR_WING_MAX_STATS_BOMBING = 50000
NDefines.NAir.COMBAT_DAMAGE_SCALE = 0.75											-- Higher value = more shot down planes
NDefines.NAir.DETECT_CHANCE_FROM_RADARS = 0.75	 									-- How much the radars in area affects detection chance.

NDefines.NAir.AIR_WING_XP_LOSS_WHEN_KILLED = 240									-- if a plane dies, the game assumes that a pilot with this amount of xp died and recalcs average.
NDefines.NAir.AIR_WING_XP_AIR_VS_AIR_COMBAT_GAIN = 0.8 								-- Wings in combat gain extra XP
NDefines.NAir.AIR_WING_XP_RECON_MISSION_COMPLETED_GAIN = 0.1 						-- Recon mission

NDefines.NAir.COMBAT_BETTER_AGILITY_DAMAGE_REDUCTION = 1.60							-- How much the better agility (then opponent's) can reduce their damage to us.
NDefines.NAir.BIGGEST_AGILITY_FACTOR_DIFF = 3.0										-- biggest factor difference in agility for doing damage (caps to this)

NDefines.NAir.AIR_AGILITY_TO_NAVAL_STRIKE_AGILITY = 0.03         					-- conversion factor to bring agility in line with ship AA

NDefines.NAir.DISRUPTION_FACTOR = 0.5												-- multiplier on disruption damage to scale its effects on planes
NDefines.NAir.DISRUPTION_FACTOR_CARRIER = 2.0										-- multiplier on disruption damage to scale its effects on carrier vs carrier planes
NDefines.NAir.CARRIER_HOURS_DELAY_AFTER_EACH_COMBAT = 0								-- how often carrier planes do battle inside naval combat
NDefines.NAir.ACE_EARN_CHANCE_BASE = 0.005											-- Base chance % for ace pilot to be created. Happens only when successfully kill airplane/ship or damage the buildings.

NDefines.NAir.ACCIDENT_CHANCE_BASE = 0.25											-- Base chance % (0 - 100) for accident to happen. Reduced with higher reliability stat.
NDefines.NAir.ACCIDENT_CHANCE_BALANCE_MULT = 0.5									-- Multiplier for balancing how often the air accident really happens. The higher mult, the more often.
NDefines.NAir.ACCIDENT_EFFECT_MULT = 0.0005											-- Multiplier for balancing the effect of accidents

--NDefines.NAir.EFFICIENCY_REGION_CHANGE_DAILY_GAIN_DEFAULT = 0.1					-- Default how much efficiency to regain per day. Gain applied hourly.
NDefines.NAir.AIR_WING_ATTACK_LOGISTICS_TRUCK_DAMAGE_FACTOR = 0.017
NDefines.NAir.AIR_WING_ATTACK_LOGISTICS_TRAIN_DAMAGE_FACTOR = 0.005
NDefines.NAir.AIR_WING_ATTACK_LOGISTICS_TRAIN_DAMAGE_DISRUPTION_MITIGATION = 20.0 	-- Multiply Train Damage by (Smooth / (Smooth + (Disruption * Mitigation)))
NDefines.NAir.AIR_WING_ATTACK_LOGISTICS_RAILWAY_DAMAGE_SPILL_FACTOR = 0.002 		-- Portion of train damage to additionally deal to railways
NDefines.NAir.AIR_WING_ATTACK_LOGISTICS_INFRA_DAMAGE_SPILL_FACTOR = 0.0 			-- Portion of truck damage to additionally deal to infrastructure

NDefines.NAir.CAS_NIGHT_ATTACK_FACTOR = 0.1						                    -- CAS damaged get multiplied by this in land combats at night
NDefines.NAir.ANTI_AIR_MAXIMUM_DAMAGE_REDUCTION_FACTOR = 0.75 						-- Maximum damage reduction factor applied to incoming air attacks against units with AA.
-- formula for AA CAS damage reduction = enemy air superiority reduction (calculated with algorithm in NMilitary) * ANTI_AIR_ATTACK_TO_DAMAGE_REDUCTION_FACTOR
-- With current define below combined with the algorithm from NMilitary, 122AA yields the full ANTI_AIR_MAXIMUM_DAMAGE_REDUCTION_FACTOR
NDefines.NAir.ANTI_AIR_ATTACK_TO_DAMAGE_REDUCTION_FACTOR = 1.25						-- Balancing value to convert equipment stat anti_air_attack to the damage reduction modifier apply to incoming air attacks against units with AA.

NDefines.NAir.AA_INDUSTRY_AIR_DAMAGE_FACTOR = -0.036								-- 5x levels = 60% defense from bombing

--NDefines.NAir.BOMBING_TARGETING_RANDOM_FACTOR = 0.9								-- % of picking the wrong target #DOESENT WORK (UNCHARTED)
--NDefines.NAir.AIR_WING_BOMB_DAMAGE_FACTOR = 3										-- Used to balance the damage done while bombing.
--NDefines.NAir.BOMBING_PROV_BUILD_PRIO_SCALE = 1.0									-- Scale of the selected priority for provincial buildings
--NDefines.NAir.BOMBING_STATE_BUILD_PRIO_SCALE = 1.5									-- Scale of the selected priority for state buildings
NDefines.NAir.ANTI_AIR_PLANE_DAMAGE_FACTOR = 0.3									-- Anti Air Gun Damage factor
--NDefines.NAir.BOMBING_INFRA_PRIO_SCALE = 0.7										-- Scale of the selected priority for infastructure

NDefines.NAir.MISSION_COMMAND_POWER_COSTS = {  										-- command power cost per plane to create a mission
	0.0, -- AIR_SUPERIORITY
	0.0, -- CAS
	0.0, -- INTERCEPTION
	0.0, -- STRATEGIC_BOMBER
	0.0, -- NAVAL_BOMBER
	0.0, -- DROP_NUKE
	0.0, -- PARADROP
	0.0, -- NAVAL_KAMIKAZE
	0.0, -- PORT_STRIKE
	0.0, -- ATTACK_LOGISTICS
	0.0, -- AIR_SUPPLY
	0.0, -- TRAINING
	0.0, -- NAVAL_MINES_PLANTING
	0.0, -- NAVAL_MINES_SWEEPING
	0.0, -- RECON
	0.0, -- NAVAL_PATROL
	0,0, -- BARRAGE
	0,0, -- SAM
}
NDefines.NAir.MISSION_FUEL_COSTS = {												-- fuel cost per plane for each mission
	1.0, -- AIR_SUPERIORITY
	1.0, -- CAS
	0.2, -- INTERCEPTION
	1.0, -- STRATEGIC_BOMBER
	1.0, -- NAVAL_BOMBER
	1.0, -- DROP_NUKE
	1.0, -- PARADROP
	0.75, -- NAVAL_KAMIKAZE
	1.0, -- PORT_STRIKE
	1.0, -- ATTACK_LOGISTICS
	1.0, -- AIR_SUPPLY
	0.2, -- TRAINING
	1.0, -- NAVAL_MINES_PLANTING
	1.0, -- NAVAL_MINES_SWEEPING
	0.1, -- RECON
	0.3, -- NAVAL_PATROL
	0.0, -- BARRAGE
	0,0, -- NUCLEAR
	0,0, -- SAM
}
NDefines.NAir.NAVAL_STRIKE_CARRIER_MULTIPLIER = 10.0							    -- damage bonus when planes are in naval combat where their carrier is present (and can thus sortie faster and more effectively)

NDefines.NAir.NAVAL_STRIKE_DAMAGE_TO_STR = 1.0										-- Balancing value to convert damage ( naval_strike_attack * hits ) to Strength reduction.
NDefines.NAir.NAVAL_STRIKE_DAMAGE_TO_ORG = 0.5										-- Balancing value to convert damage ( naval_strike_attack * hits ) to Organisation reduction.

NDefines.NAir.INTERCEPTION_DISTANCE_SCALE = 10 										-- At this many pixels of path length, full interception efficiency is applied to air missions. Lerp from 0.
NDefines.NAir.INTERCEPTION_DAMAGE_SCALE = 1											-- Multiply the interception damage with this value. Works as a cap when interception distance is at maximum.

NDefines.NAir.NAVAL_COMBAT_EXTERNAL_PLANES_JOIN_RATIO = 0.040						-- Max planes that can join a combat comparing to the total strength of the ships
NDefines.NAir.NAVAL_COMBAT_EXTERNAL_PLANES_JOIN_RATIO_PER_DAY = 0.4
NDefines.NAir.DAY_NIGHT_COVERAGE_FACTOR = 0.02 										-- The max night coverage in a region that is still considered to be day-time when determining if day/night air missions shall run.
NDefines.NAir.NAVAL_COMBAT_EXTERNAL_PLANES_MIN_CAP = 25								-- minimum number of planes to join per naval battle

NDefines.NAir.PORT_STRIKE_DAMAGE_FACTOR = 0.1										-- How much damage is dealt to ports during a port strike (per plane damage [complex number] * num flying planes * define)

NDefines.NAir.THRUST_WEIGHT_AGILITY_FACTOR = 1										-- For plane designs, additive agility bonus per point of thrust exceeding weight
NDefines.NAir.MAX_QUICK_WING_SELECTION = 4											-- Max possible selection for airwing quick deploy
NDefines.NAir.USE_SINGLE_NAVAL_ARMAMENT_CATEGORY = false							-- If true, only the armament module category that inflicts the greatest damage to naval targets will contribute naval strike and port strike mission specific stats. Only modules with both naval_strike_attack and naval_strike_targetting are considered. This is used to prevent torpedo_mounting and bomb_locks stats from stacking.

NDefines.NAir.MIN_PLANE_COUNT_PARADROP = 500 --Aigle2 : Minimum number of planes required for a paradrop mission
NDefines.NAir.BASE_UNIT_WEIGHT_IN_TRANSPORT_PLANES = 500 --Aigle2 : Planes per division in transport planes
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- Navy
NDefines.NNavy.NAVAL_HEADQUARTER_ADJACENCY = 3										-- How many extra steps of strategic regions from the first the naval headquarter provides benefits.

-- Having Naval Dominance will provide the following benefits:
NDefines.NNavy.NAVAL_DOMINANCE_STRIKE_FORCE_FRACTION = 0.0004						-- How much dominance points goes into one percent of the multiplier from strike force missions. ( e.g. a taskforce of 1000 dominance generates a 40% multiplier )
NDefines.NNavy.NAVAL_DOMINANCE_STRIKE_FORCE_MULTIREGION_DECAY = 0.10				-- Percentage that the strike force mission's naval dominance multiplier decreases with for each additional assigned region

NDefines.NNavy.DOMINANCE_DAILY_GAIN_FACTOR = 0.02 									-- Daily dominance gain, as a fraction of target value
NDefines.NNavy.DOMINANCE_DAILY_LOSS_FACTOR = 0.01 									-- Daily dominance loss, as a fraction of previous target value  (was 0.04)

NDefines.NNavy.MIN_SHIPS_FOR_HIGHER_SHIP_RATIO_PENALTY = 61    						-- the minimum fleet size in ships that a fleet must be before having the large fleet penalty applied to them

NDefines.NNavy.NAVAL_COMBAT_AIR_SUB_DETECTION_MAX = 4
NDefines.NNavy.NAVAL_COMBAT_AIR_PLANE_COUNT_TO_SUB_DETECTION = 0.2					-- Factor applied to the number of active plane in a naval combat to deduce their contribution to sub detection

NDefines.NNavy.EXPERIENCE_LOSS_FACTOR = 0.5                 						-- percentage of experienced solders who die when manpower is removed

NDefines.NNavy.SUB_DETECTION_CHANCE_BASE = 1										-- to start spotting a submarine, a dice is rolled and checked if it succeeds this percentage. if not, that enemy sub force won't be spotted on this tick
NDefines.NNavy.SUB_DETECTION_CHANCE_BASE_SPOTTING_EFFECT = 0.5						-- effect of base spotting for initial spotting of pure submarine forces. this along with next value is added together and rolled against a random to start spotting
NDefines.NNavy.SUB_DETECTION_CHANCE_SPOTTING_SPEED_EFFECT = 1.0						-- effect of spotting speed for initial spotting of pure submarine forces. this along with prev value is added together and rolled against a random to start spotting
NDefines.NNavy.SUB_DETECTION_CHANCE_BASE_SPOTTING_POW_EFFECT = 1.5					-- effect of spotting speed will be powered by this for initial spotting of pure submarine forces. this along with prev value is added together and rolled against a random to start spotting

NDefines.NNavy.CONVOY_RAID_MAX_REGION_TO_TASKFORCE_RATIO = 0.75						-- each taskforce in convoy raid mission can at most cover this many regions without losing efficiency
--NDefines.NNavy.NAVAL_COMBAT_AIR_SUB_DETECTION_EXTERNAL_FACTOR = 0.5				-- Factor applied to the stats of external air planes

NDefines.NNavy.DEPTH_CHARGE_STAT_FOR_SHIP_TO_BE_SUB_HUNTER = 6						-- amount of depth charge required for a ship to be considred a sub hunter and so good for convoy escort

NDefines.NNavy.DEPTH_CHARGES_HIT_PROFILE = 50 										-- hit profile for depth charges
NDefines.NNavy.DEPTH_CHARGES_DAMAGE_MULT = 1.0										-- multiplies damage of depth charges

NDefines.NNavy.NAVAL_INVASION_PREPARE_DAYS = 60										-- base days needed to prepare a naval invasion
NDefines.NNavy.NAVAL_INVASION_PLAN_CAP = 1											-- base cap of naval invasions can be planned at the same time
NDefines.NNavy.BASE_NAVAL_INVASION_DIVISION_CAP = 3									-- base cap of divisions that can be assigned in a naval invasion

NDefines.NNavy.SHIP_TO_FLEET_ANTI_AIR_RATIO	= 0.4									-- total sum of fleet's anti air will be multiplied with this ratio and added to calculations anti-air of individual ships while air damage reduction
NDefines.NNavy.ANTI_AIR_ATTACK_TO_AMOUNT = 0.001 									-- Balancing value to convert equipment stat anti_air_attack to the random % value of airplanes being hit. Was 0.004

NDefines.NNavy.ANTI_AIR_TARGETTING_TO_CHANCE = 0.06									-- Balancing value to convert averaged equipment stats (anti_air_targetting and naval_strike_agility) to probability chances of airplane being hit by navies AA.
NDefines.NNavy.ANTI_AIR_POW_ON_INCOMING_AIR_DAMAGE = 0.2							-- received air damage is calculated using following: 1 - ( (ship_anti_air + fleet_anti_air * SHIP_TO_FLEET_ANTI_AIR_RATIO )^ANTI_AIR_POW_ON_INCOMING_AIR_DAMAGE ) * ANTI_AIR_MULT_ON_INCOMING_AIR_DAMAGE
NDefines.NNavy.ANTI_AIR_MULT_ON_INCOMING_AIR_DAMAGE	= 0.2
NDefines.NNavy.ANTI_AIR_TARGETING = 1.0               		                        -- how good ships are at hitting aircraft

NDefines.NNavy.REPAIR_AND_RETURN_PRIO_LOW = 0.2										-- % of total Strength. When below, navy will go to home base to repair.
NDefines.NNavy.REPAIR_AND_RETURN_PRIO_MEDIUM = 0.5									-- % of total Strength. When below, navy will go to home base to repair.
NDefines.NNavy.REPAIR_AND_RETURN_PRIO_HIGH = 0.8									-- % of total Strength. When below, navy will go to home base to repair.

NDefines.NNavy.REPAIR_AND_RETURN_PRIO_LOW_COMBAT = 0.2								-- % of total Strength. When below, navy will go to home base to repair (in combat).
NDefines.NNavy.REPAIR_AND_RETURN_PRIO_MEDIUM_COMBAT = 0.3							-- % of total Strength. When below, navy will go to home base to repair (in combat).
NDefines.NNavy.REPAIR_AND_RETURN_PRIO_HIGH_COMBAT = 0.6								-- % of total Strength. When below, navy will go to home base to repair (in combat).

NDefines.NNavy.REPAIR_AND_RETURN_AMOUNT_SHIPS_LOW = 0.2								-- % of total damaged ships, that will be sent for repair-and-return in one call.
NDefines.NNavy.REPAIR_AND_RETURN_AMOUNT_SHIPS_MEDIUM = 0.4							-- % of total damaged ships, that will be sent for repair-and-return in one call.
NDefines.NNavy.REPAIR_AND_RETURN_AMOUNT_SHIPS_HIGH = 0.7							-- % of total damaged ships, that will be sent for repair-and-return in one call.

NDefines.NNavy.REPAIR_AND_RETURN_UNIT_DYING_STR = 0.15								-- Str below this point is considering a single ship "dying", and a high priority to send to repair.

NDefines.NNavy.MIN_HIT_PROFILE_MULT = 0.25											-- largest hit profile penalty to hitting

NDefines.NNavy.COMBAT_EVASION_TO_HIT_CHANCE_TORPEDO_MULT = 1.0						-- the above evasion hit chance is multiplied by 400% if shooting with torpedoes. Torpedoes are slow, so evasion matters more.
NDefines.NNavy.COMBAT_TORPEDO_CRITICAL_CHANCE = 0.9									-- chance for critical hit from torpedo.
NDefines.NNavy.COMBAT_TORPEDO_CRITICAL_DAMAGE_MULT = 6.0							-- multiplier to damage when got critical hit from torpedo. (Critical hits are devastating as usualy torpedo_attack are pretty high base values).
NDefines.NNavy.HIT_PROFILE_SPEED_FACTOR = 1.2										-- factors speed value when determining it profile (Vis * HIT_PROFILE_MULT * Ship Hit Profile Mult)

NDefines.NNavy.COMBAT_DAMAGE_TO_STR_FACTOR = 0.15									-- casting damage value to ship strength multiplier. Use it ot balance the game difficulty.
NDefines.NNavy.COMBAT_DAMAGE_TO_ORG_FACTOR = 1.0									-- casting damage value to ship organisation multiplier. Use it to balance the game difficulty.

NDefines.NNavy.BASE_SPOTTING_EFFECT_FOR_INITIAL_NAVAL_INVASION_SPOTTING = 10.0		-- same as BASE_SPOTTING_EFFECT_FOR_INITIAL_CONVOY_SPOTTING, but for naval invasion convoys
NDefines.NNavy.SPOTTING_SPEED_EFFECT_FOR_INITIAL_NAVAL_INVASION_SPOTTING = 0.5		-- same as SPOTTING_SPEED_EFFECT_FOR_INITIAL_CONVOY_SPOTTING, but for naval invasion convoys

NDefines.NNavy.MIN_SPOTTING_PROGRESS = 0.005										-- Minimum spotting progress (in percent) per hourly tick
NDefines.NNavy.NAVY_SPOTTER_DETECTION_FACTOR = 0.05									-- multiplier for task forces' detection value before logistic transform
NDefines.NNavy.DETECTION_CHANCE_MULT_BASE = 0.05									-- base multiplier value for detection chance. Later the chance is an average between our detection and enemy visibility, mult by surface/sub detection chance in the following defines.
NDefines.NNavy.DETECTION_CHANCE_MULT_RADAR_BONUS = 0.2								-- detection chance bonus from radars.

NDefines.NNavy.NAVY_VISIBILITY_BONUS_ON_RETURN_FOR_REPAIR = 0.15					-- Multiplier for the surface/sub visiblity when the heavily damaged fleet is returning to the home base for reparation. 1.0 = no bonus. 0.0 = invisible.

--NDefines.NNavy.SPOTTING_ENEMY_SPOTTING_MULTIPLIER_FOR_RUNNING_AWAY = 0.01			-- enemy spotting is multiplied by this value to simulate running away
--NDefines.NNavy.SPOTTING_SPEED_MULT_FOR_RUNNING_AWAY = 0.99                        -- task forces that does not want to engage will reduce enemy spotting rate every hour by speed diff mult this ratio
--NDefines.NNavy.SPOTTING_SPEED_MULT_FOR_CATCHING_UP = 0.01							-- speed diff bonus rate that is added to spotting every hour
--NDefines.NNavy.COMBAT_MIN_DURATION = 4											-- Min combat duration before we can retreat. It's a balancing variable so it's not possible to always run with our weak ships agains big flotillas.
--NDefines.NNavy.COMBAT_CHASE_RESIGNATION_HOURS = 48								--	Before we resign chasing enemy, give them some minimum time so the combat doesn't end instantly.

NDefines.NNavy.MIN_REPAIR_FOR_JOINING_COMBATS = { 									-- strikeforces/patrol forces will not join combats if they are not repaired enough
	0.0,	-- do not repair
	0.5,	-- low
	0.7,	-- medium
	0.8,	-- high
	0.0,	-- on order (AI-managed, engagement uses same threshold as "do not repair")
}

--NDefines.NNavy.ORG_COST_WHILE_MOVING_IN_MISSION_ZONE = { 							-- org cost while moving in mission zone
--	0.3, -- HOLD
--	0.3, -- PATROL
--	0, -- STRIKE FORCE
--	0.3, -- CONVOY RAIDING
--	0.3, -- CONVOY ESCORT
--	0.3, -- MINES PLANTING
--	0.3, -- MINES SWEEPING
--	0.3, -- TRAIN
--	0.4, -- RESERVE_FLEET
--	0.3, -- NAVAL_INVASION_SUPPORT
--}

NDefines.NNavy.NAVY_PIERCING_THRESHOLDS = {											-- Our piercing / their armor must be this value to deal damage fraction equal to the index in the array below [higher number = higher penetration]. If armor is 0, 1.00 will be returned.
	1.40,
	1.00,
	0.75,
	0.50,
	0.10,
	0.00 --there isn't much point setting this higher than 0
}

NDefines.NNavy.NAVY_PIERCING_THRESHOLD_CRITICAL_VALUES = {							-- 0 armor will always receive maximum damage (so add overmatching at your own peril). the system expects at least 2 values, with no upper limit.
	2.00,
	1.00,
	0.60,
	0.40,
	0.10,
	0.00 -- For criticals, you could reduce crit chance unlike damage in army combat, but we do not for now.
}

NDefines.NNavy.BASE_SPOTTING = 1													-- base spotting percentage for navy
NDefines.NNavy.BASE_SPOTTING_FROM_RADAR = 10										-- base spotting percentage that comes from full radar coverage
NDefines.NNavy.BASE_SPOTTING_FROM_AIR = 5								-- base spotting percentage that comes from air superiority
-- NDefines.NNavy.BASE_SPOTTING_FROM_ACTIVE_NAVY removed: the engine's key is BASE_SPOTTING_FROM_NAVY, vanilla 10. The 20 written here never applied; user ruling 2026-08-18 is to keep vanilla rather than port it.
-- NDefines.NNavy.BASE_SPOTTING_ACTIVE_NAVY_MULT removed: absent from 1.19.2, no successor.
NDefines.NNavy.BASE_SPOTTING_FROM_DECRYPTION = 20									-- base spotting percentage that comes from decryption, can go negative (enemy decryption is subtracted)

NDefines.NNavy.BASE_GUN_COOLDOWNS = { 												-- number of hours for a gun to be ready after shooting
	1.0,	-- big guns
	3.0,	-- torpedoes
	1.0,	-- small guns
}

NDefines.NNavy.BASE_POSITIONING = 0.75												-- base value for positioning

NDefines.NNavy.RELATIVE_SURFACE_DETECTION_TO_POSITIONING_FACTOR	= 0.01				-- multiples the surface detection difference between two sides. the side with higher detection will get a bonus of this value
NDefines.NNavy.MAX_POSITIONING_BONUS_FROM_SURFACE_DETECTION	= 0.0 					-- will clamp the bonus that you get from detection

NDefines.NNavy.HIGHER_SHIP_RATIO_POSITIONING_PENALTY_FACTOR	= 1.0 					-- if one side has more ships than the other, that side will get this penalty for each +100% ship ratio it has
NDefines.NNavy.MAX_POSITIONING_PENALTY_FROM_HIGHER_SHIP_RATIO = 3.0  				-- maximum penalty to get from larger fleets

NDefines.NNavy.HIGHER_CARRIER_RATIO_POSITIONING_PENALTY_FACTOR = 0.2  				-- penalty if other side has stronger carrier air force
NDefines.NNavy.MAX_CARRIER_RATIO_POSITIONING_PENALTY_FACTOR = 0.2  					-- max penalty from stronger carrier air force

NDefines.NNavy.POSITIONING_PENALTY_FOR_SHIPS_JOINED_COMBAT_AFTER_IT_STARTS = 0.001 	-- each ship that joins the combat will have this penalty to be added into positioning
NDefines.NNavy.MAX_POSITIONING_PENALTY_FOR_NEWLY_JOINED_SHIPS = 0.025  				-- the accumulated penalty from new ships will be clamped to this value
NDefines.NNavy.POSITIONING_PENALTY_HOURLY_DECAY_FOR_NEWLY_JOINED_SHIPS = 0.05		-- the accumulated penalty from new ships will decay hourly by this value

NDefines.NNavy.DAMAGE_PENALTY_ON_MINIMUM_POSITIONING = 0.9							-- damage penalty at 0% positioning
NDefines.NNavy.SCREENING_EFFICIENCY_PENALTY_ON_MINIMUM_POSITIONING = 0.5  			-- screening efficiency (screen to capital ratio) at 0% positioning
NDefines.NNavy.AA_EFFICIENCY_PENALTY_ON_MINIMUM_POSITIONING = 0  					-- AA penalty at 0% positioning
NDefines.NNavy.SUBMARINE_REVEAL_ON_MINIMUM_POSITIONING = 0.5  						-- submarine reveal change on 0% positioning

NDefines.NNavy.SHORE_BOMBARDMENT_CAP = 0.30
NDefines.NNavy.HEAVY_GUN_ATTACK_TO_SHORE_BOMBARDMENT = 0.025  						-- heavy gun attack value is divided by this value * 100 and added to shore bombardment modifier
NDefines.NNavy.LIGHT_GUN_ATTACK_TO_SHORE_BOMBARDMENT = 0.0005						-- light gun attack value is divided by this value * 100 and added to shore bombardment modifier


NDefines.NNavy.AGGRESSION_HEAVY_GUN_EFFICIENCY_ON_LIGHT_SHIPS = 0.4					-- ratio for scoring for different gun types against light ships
NDefines.NNavy.AGGRESSION_LIGHT_GUN_EFFICIENCY_ON_HEAVY_SHIPS = 0.05				-- ratio for scoring for different gun types against light ships
--NDefines.NNavy.COMBAT_ARMOR_PIERCING_DAMAGE_REDUCTION = -0.25						-- All damage reduction % when target armor is >= then shooter armor piercing.

NDefines.NNavy.AGGRESSION_TORPEDO_EFFICIENCY_ON_LIGHT_SHIPS = 0.05   				-- ratio for scoring for different gun types against light ships
NDefines.NNavy.AGGRESSION_TORPEDO_EFFICIENCY_ON_HEAVY_SHIPS = 10.0   				-- ratio for scoring for different gun types against heavy ships

NDefines.NNavy.TRAINING_EXPERIENCE_FACTOR = 0.25									-- Amount of exp each ship gain every 24h while training (before modifiers)
NDefines.NNavy.FIELD_EXPERIENCE_SCALE = 0.3

NDefines.NNavy.UNIT_EXPERIENCE_PER_COMBAT_HOUR = 4
NDefines.NNavy.UNIT_EXPERIENCE_SCALE = 1
NDefines.NNavy.EXPERIENCE_FACTOR_CONVOY_ATTACK = 0.12
NDefines.NNavy.EXPERIENCE_FACTOR_NON_CARRIER_GAIN = 0.24							-- Xp gain by non-carrier ships in the combat
NDefines.NNavy.EXPERIENCE_FACTOR_CARRIER_GAIN = 0.06								-- Xp gain by carrier ships in the combat

NDefines.NNavy.AGGRESSION_SETTINGS_VALUES = { 										-- ships will use this values while deciding to attack enemies
		0,		-- do not engage
		0.95,	-- low
		1.0,	-- medium
		2.0,	-- high
		10000,	-- I am death incarnate!
}

NDefines.NNavy.MISSION_DOMINANCE_RATIOS = { 										-- dominance multipliers for different mission types
        0.0, -- HOLD
        1.0, -- PATROL
        1.0, -- STRIKE FORCE
        0.5, -- CONVOY RAIDING
        0.5, -- CONVOY ESCORT
        0.3, -- MINES PLANTING
        0.3, -- MINES SWEEPING
        1.0, -- TRAIN
        0.0, -- RESERVE_FLEET
        1.0, -- NAVAL_INVASION_SUPPORT
}

NDefines.NNavy.DOMINANCE_PER_SHIP_PER_RANGE_NEUTRAL = 3500							-- ship range where there is no penalty nor bonus to naval dominance, below or above this will be scaled accordingly with penalty or bonus, min value is 0
NDefines.NNavy.DOMINANCE_PER_SHIP_PER_SPEED_NEUTRAL = 20							-- ship speed where there is no penalty nor bonus to naval dominance, below or above this will be scaled accordingly with penalty or bonus, min value is 0
NDefines.NNavy.DOMINANCE_PER_SHIP_PER_CARRIER_SIZE = 0.05							-- bonus to dominance based on the carrier size - e.g. regular carrier hangar has carrier_size of 2, so it would be a bonus of 2 * DOMINANCE_PER_SHIP_PER_CARRIER_SIZE, min value is 0
NDefines.NNavy.DOMINANCE_PER_SHIP_PER_HEAVY_GUN_ATTACK = 0.008						-- bonus to dominance based on the heavy attack, min value is 0

NDefines.NNavy.CONVOY_EFFICIENCY_LOSS_MODIFIER = 1.1								-- How much efficiency drops when losing convoys. If modifier is 0.5, then losing 100% of convoys in short period, the efficiency will drop by 50%.
NDefines.NNavy.CONVOY_EFFICIENCY_REGAIN_AFTER_DAYS = 1								-- Convoy starts regaining it's efficiency after X days without any convoys being sink.
NDefines.NNavy.CONVOY_EFFICIENCY_REGAIN_BASE_SPEED = 0.04							-- How much efficiency regains every day.
NDefines.NNavy.CONVOY_EFFICIENCY_MIN_VALUE = 0.05									-- To avoid complete 0% efficiency, set the lower limit.

NDefines.NNavy.NAVAL_TRANSFER_DAMAGE_REDUCTION = 0.0625								-- its hard to specifically balance 1-tick naval strikes vs unit transports so here is a factor for it

NDefines.NNavy.ESCAPE_SPEED_SUB_BASE = 0.4											-- subs get faster escape speed. gets replaced by hidden version below if hidden
NDefines.NNavy.ESCAPE_SPEED_HIDDEN_SUB = 1.0										-- hidden subs get faster escape speed
NDefines.NNavy.SPEED_TO_ESCAPE_SPEED = 1.3											-- ratio to converstion from ship speed to escape speed (divided by hundred)
NDefines.NNavy.BASE_ESCAPE_SPEED = 1.0												-- daily base escape speed (gained as percentagE)

NDefines.NNavy.SUBMARINE_BASE_TORPEDO_REVEAL_CHANCE = 0.05							-- Chance of a submarine being revealed when it fires. 1.0 is 100%. this chance is then multiplied with modifier created by comparing firer's visibiility and target's detection

NDefines.NNavy.OUT_OF_FUEL_SPEED_FACTOR = -0.75
NDefines.NNavy.OUT_OF_FUEL_RANGE_FACTOR = -0.75
NDefines.NNavy.OUT_OF_FUEL_ATTACK_FACTOR = -0.9
NDefines.NNavy.OUT_OF_FUEL_TORPEDO_FACTOR = -0.9

NDefines.NNavy.SCREEN_RATIO_FOR_FULL_SCREENING_FOR_CAPITALS = 4.0					-- this screen ratio to num capital/carriers is needed for full screening beyond screen line
NDefines.NNavy.SCREEN_RATIO_FOR_FULL_SCREENING_FOR_CONVOYS = 3.0					-- this screen ratio to num convoys is needed for full screening beyond screen line
NDefines.NNavy.CAPITAL_RATIO_FOR_FULL_SCREENING_FOR_CARRIERS = 1.0					-- this capital ratio to num carriers is needed for full screening beyond screen line
NDefines.NNavy.CAPITAL_RATIO_FOR_FULL_SCREENING_FOR_CONVOYS = 1.0  					-- this capital ratio to num convoys is needed for full screening beyond screen line
NDefines.NNavy.BASE_CARRIER_SORTIE_EFFICIENCY = 0.5 								-- factor of planes that can sortie by default from a carrier

NDefines.NNavy.NAVAL_SPEED_MODIFIER = 0.032	                    					-- basic speed control
NDefines.NNavy.NAVAL_TRANSFER_BASE_SPEED = 27                                  		-- base speed of units on water being transported
NDefines.NNavy.AMPHIBIOUS_INVADE_SPEED_BASE = 0.5 									-- every hour movement progress on amphibious invasion

NDefines.NNavy.TRAINING_DAILY_COUNTRY_EXP_FACTOR = 0.0003							-- Factor used to scale the Daily Country Navy XP gain
NDefines.NNavy.TRAINING_MAX_DAILY_COUNTRY_EXP = 0.15								-- Maximum navy XP daily gain

NDefines.NNavy.DEPTH_CHARGES_HIT_CHANCE_MULT = 2
NDefines.NNavy.NAVAL_COMBAT_AIR_LOW_AA_TARGET_SCORE = 1
NDefines.NNavy.SUPPLY_NEED_FACTOR = 0.75										   		-- multiplies supply usage

NDefines.NNavy.MISSION_FUEL_COSTS = {  -- fuel cost for each mission
	0.5, -- HOLD (consumes fuel HOLD_MISSION_MOVEMENT_COST fuel while moving)
	0.8, -- PATROL
	1.0, -- STRIKE FORCE (does not cost fuel at base, and uses IN_COMBAT_FUEL_COST in combat. this is just for the movement in between)
	0.6, -- CONVOY RAIDING
	0.6, -- CONVOY ESCORT
	1.0, -- MINES PLANTING
	1.0, -- MINES SWEEPING
	0.4, -- TRAIN
	0.0, -- RESERVE_FLEET (consumes fuel HOLD_MISSION_MOVEMENT_COST fuel while moving)
	1.0, -- NAVAL_INVASION_SUPPORT (does not cost fuel at base, only costs while doing bombardment and escorting units)
}

NDefines.NNavy.NAVAL_MINES_ACCIDENT_CRITICAL_HIT_CHANCES = 0.08						-- If an accident happens, how likely it is to be a critical hit (caused by naval mines)
NDefines.NNavy.NAVAL_MINES_ACCIDENT_CRITICAL_HIT_DAMAGE_SCALE = 12.0				-- Scale the value below in case of critical hit (caused by naval mines)
NDefines.NNavy.NAVAL_MINES_ACCIDENT_STRENGTH_LOSS = 20.0							-- Amount of strength loss when hit by naval mine

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- SUPPLY

NDefines.NSupply.NUM_RAILWAYS_TRAIN_FACTOR = 0.50									-- the train usage is scaled by railway distance between the supply node and the capital multiplied by this factor
NDefines.NSupply.MIN_TRAIN_SUPPLY_FACTOR = 0 										-- Having 0 trains in stockpile only applies this penalty factor, scaling up to 1.0 when need is met

NDefines.NSupply.SUPPLY_HUB_FULL_MOTORIZATION_TRUCK_COST = 500

NDefines.NSupply.CAPITAL_SUPPLY_BASE = 5.0 											-- base supply for capital
NDefines.NSupply.CAPITAL_SUPPLY_CIVILIAN_FACTORIES = 0.1	 						-- supply from one civilian factory
NDefines.NSupply.CAPITAL_SUPPLY_MILITARY_FACTORIES = 0.2 							-- supply from one military factory
NDefines.NSupply.CAPITAL_SUPPLY_DOCKYARDS = 0.2 									-- supply from one naval factory

--NDefines.NSupply.CAPITAL_INITIAL_SUPPLY_FLOW = 100.0 								-- starting supply from
--NDefines.NSupply.CAPITAL_STARTING_PENALTY_PER_PROVINCE = 0 						-- starting penalty that will be added as supply moves away from its origin (modified by stuff like terrain)
--NDefines.NSupply.CAPITAL_ADDED_PENALTY_PER_PROVINCE = 0 							-- added penalty as we move away from origin

NDefines.NSupply.AVAILABLE_MANPOWER_STATE_SUPPLY = 1.0								--Factor for state supply from max manpower (population)
NDefines.NSupply.NON_CORE_MANPOWER_STATE_SUPPLY = 0.025								--Factor for population sttate supply when controlled by an occupier (NO TAKE FOOD)

NDefines.NSupply.NAVAL_BASE_FLOW = 0.0 												-- max output/input of a naval node is limited by this base value + additional ratio for each level
NDefines.NSupply.NAVAL_FLOW_PER_LEVEL = 5.0 										-- max output/input of a naval node is limited by previous base value + this define per its level

NDefines.NSupply.RIVER_RAILWAY_LEVEL = 1											-- rivers will transfer in between nodes as if they were this level

NDefines.NSupply.FLOATING_HARBOR_BASE_SUPPLY = 50.0 								-- supply given by a floating harbor
NDefines.NSupply.FLOATING_HARBOR_BASE_DURATION = 180 								-- duration of a full hp floating harbor

NDefines.NSupply.NODE_INITIAL_SUPPLY_FLOW = 5.0										-- Base range of supply hubs
NDefines.NSupply.SUPPLY_HUB_FULL_MOTORIZATION_BONUS = 10.0							-- The range bonus added to a fully motorized hub. This supply is added on top of the XXX_INITIAL_SUPPLY_FLOW defined above.
NDefines.NSupply.SUPPLY_HUB_MOTORIZATION_MARGINAL_EFFECT_DECAY = 0					-- For each additional level of motorization on a hub (i.e. contry with set motoriazation) reduce max bonus for next level by this amount
NDefines.NSupply.NODE_STARTING_PENALTY_PER_PROVINCE = 0.75

NDefines.NSupply.RAILWAY_BASE_FLOW = 4.0											-- how much base flow railway gives when a node connected to its capital/a naval node by a railway
NDefines.NSupply.RAILWAY_FLOW_PER_LEVEL = 8.0 										-- how much additional flow a railway level gives
NDefines.NSupply.RAILWAY_FLOW_PENALTY_PER_DAMAGED = 8.0 							-- penalty to flow per damaged railway
NDefines.NSupply.DAYS_TO_START_GIVING_SUPPLY_AFTER_MOVING_SUPPLY_CAPITAL = 1  		-- the country will start gaining supply after this many days moving its capital
NDefines.NSupply.DAYS_TO_START_GIVING_FULL_SUPPLY_AFTER_MOVING_SUPPLY_CAPITAL =  2 	-- the country will reach max supply after this many days moving its capital
NDefines.NSupply.COOLDOWN_DAYS_AFTER_MOVING_SUPPLY_CAPITAL = 14 					-- cooldown for moving supply again after last move

---

NDefines.NSupply.SUPPLY_PATH_MAX_DISTANCE = 15										-- max time it can take for manpower and equipment to take
NDefines.NSupply.RAILWAY_DISTANCE_FACTOR_FOR_REINFORCEMENT_SPEED = 0.3 				-- time factor for total railway distance
NDefines.NSupply.TRUCK_DISTANCE_FACTOR_FOR_REINFORCEMENT_SPEED = 0.01 				-- time factor for total truck distance
NDefines.NSupply.NAVAL_DISTANCE_FACTOR_FOR_REINFORCEMENT_SPEED = 0.08 				-- time factor for total naval distance


NDefines.NSupply.RAILWAY_CONVERSION_COOLDOWN = 14 									-- railways will be put on cooldown when they are captured by enemy and will not be usable during the cooldown
NDefines.NSupply.RAILWAY_CONVERSION_COOLDOWN_CORE = 10
NDefines.NSupply.RAILWAY_CONVERSION_COOLDOWN_CIVILWAR = 0

NDefines.NSupply.SUPPLY_THRESHOLD_FOR_ARMY_ATTRITION = 0.4 							-- armies will only get attrition below this supply
NDefines.NSupply.STORED_SUPPLY_CONSUMPTION_RATE_FACTOR = 1						    -- Multiplies consumption rate of stored supply (more/less easement)

-- armies slowly gains and buffers supply above >100% up to their supply grace if they have efficent supply flow
-- otherwuse they will lose up to 100% supply every day depending on how bad supply flow is
NDefines.NSupply.ARMY_SUPPLY_RATIO_STARTING_GAIN = 0.0
NDefines.NSupply.ARMY_SUPPLY_RATIO_SPEED_GAIN_PER_HOUR = 0.01
NDefines.NSupply.ARMY_MAX_SUPPLY_RATIO_GAIN_PER_HOUR = 0.33

NDefines.NSupply.INFRA_TO_SUPPLY = 1.5
NDefines.NSupply.VP_TO_SUPPLY_BASE = 0.3

---- INTEL

NDefines.NIntel.DYNAMIC_INTEL_SOURCE_CAPTURED_OPERATIVE_FLAT_DECAY = 0.0
NDefines.NIntel.DYNAMIC_INTEL_SOURCE_CAPTURED_OPERATIVE_MULT_DECAY = 0.95
NDefines.NIntel.DYNAMIC_INTEL_SOURCE_CAPTURED_OPERATIVE_AGGREGAT_LOG_FACTOR = 1
NDefines.NIntel.DYNAMIC_INTEL_SOURCE_CAPTURED_OPERATIVE_AGGREGAT_DIVISOR = 2
NDefines.NIntel.DYNAMIC_INTEL_SOURCE_CAPTURED_OPERATIVE_MAXIMUMS = { 10, 10, 10, 5 }
NDefines.NIntel.DYNAMIC_INTEL_SOURCE_CAPTURED_OPERATIVE_ABSOLUTE_MAXIMUMS = { 10, 10, 10, 5 }

NDefines.NIntel.NAVY_MAPICON_SHOW_ALL_NAVAL_PORTS = 1.0  							-- min intel to show all naval ports (otherwise you will only see nearby ones)


----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- AI

----------- Which settings will AI use for area defense by default

NDefines.NAI.AREA_DEFENSE_SETTING_VP = false
NDefines.NAI.AREA_DEFENSE_SETTING_PORTS = true
NDefines.NAI.AREA_DEFENSE_SETTING_AIRBASES = false
NDefines.NAI.AREA_DEFENSE_SETTING_FORTS = true
NDefines.NAI.AREA_DEFENSE_SETTING_COASTLINES = true
NDefines.NAI.AREA_DEFENSE_SETTING_RAILWAYS = true -- [sov-hub-defense] Score supply hubs and rail junctions for all AI countries.

----------- COHESION/FRONTS


--NDefines.NAI.MIN_AI_UNITS_PER_TILE_FOR_STANDARD_COHESION = 20.0					-- How many units should we have for each tile along a front in order to switch to standard cohesion (less moving around)
--NDefines.NAI.MIN_FRONT_SIZE_TO_CONSIDER_STANDARD_COHESION = 1000					-- How long should fronts be before we consider switching to standard cohesion (under this, standard cohesion fronts will switch back to relaxed)

NDefines.NAI.RESERVE_TO_COMMITTED_BALANCE = 1.0										-- How many reserve divisions in combat compared to number of committed divisions in a combat (1.0 = as many as reserves as committed), if ratio is not fulfilled ai will support attack.

NDefines.NAI.MAX_MICRO_ATTACKS_PER_ORDER = 5										-- AI goes through its orders and checks if there are situations to take advantage of
NDefines.NAI.HOURS_BETWEEN_ENCIRCLEMENT_DISCOVERY = 24								-- [anti-snaking-micro] vanilla 72; refreshes per-army _EncirclementPoints 3x faster so front distribution weights corridor shoulders sooner (1.20.2.0 1415766f0.c:343, 141579c20.c:440); verify CPU day-tick cost in campaign
NDefines.NAI.MIN_PLAN_VALUE_TO_MICRO_INACTIVE = 0.0									-- [anti-snaking-micro] vanilla 0.25; enables cutoff detection (140f74090) in HandleAIMicroAttacks on inactive fronts once balanced (>= 0.0) (1.20.2.0 141116370.c:244,874); watch thin-front advance (141119700.c:147, bypasses manual_attack = no) and fort/river hold in campaign

NDefines.NAI.PLAN_ATTACK_DEPTH_FACTOR = 1.0											-- Factor applied to size or enemy being attacked, makes AI draw attack orders deeper into enemy territory.

NDefines.NAI.CANCEL_COMBAT_DISADVANTAGE_RATIO = 1.5             					-- If the enemy's advantage ratio over us during (normal) combat is more than <value>, allow canceling the attack
NDefines.NAI.CANCEL_COMBAT_MIN_DURATION_HOURS = 24              					-- Only allow cancelling (normal) combat if at least <value> hours have passed

NDefines.NAI.ARMY_LEADER_ASSIGN_FIELD_MARSHAL_TO_ARMY = -100000            			-- Score for assigning a field marshal to a normal army (want to use them for army groups)
NDefines.NAI.ARMY_LEADER_ASSIGN_EMPTYNESS_MALUS = 0.0                  				-- Factor for avoiding assigning leaders that can lead large armies to small armies (a value of 0.2 reduces the score by max 20 %)
NDefines.NAI.ARMY_LEADER_ASSIGN_OVERCAPACITY = 0                     				-- Score for assigning leader to a too large army
NDefines.NAI.ARMY_LEADER_ASSIGN_OVERALL_SKILL_FACTOR = 1000               			-- This times general's overall skill is added to score
NDefines.NAI.ARMY_LEADER_ASSIGN_ATTACK_SKILL_FACTOR = 250               			-- This times general's attack skill is added to score
NDefines.NAI.ARMY_LEADER_ASSIGN_DEFENSE_SKILL_FACTOR = 250              			-- This times general's defense skill is added to score
NDefines.NAI.ARMY_LEADER_ASSIGN_NR_TRAITS = 100                          		 	-- This times general's nr of active traits is added to score

----------- SUPPLY

--NDefines.NAI.SUPPLY_CRISIS_LIMIT = 1.0											-- If a unit is standing in an area with
NDefines.NAI.MIN_INVASION_AREA_SIZE_FOR_FLOATING_HARBORS = 5  				    	-- AI will consider using floating harbors for naval invasion if invasion area is larger than this many provinces
NDefines.NAI.DEFAULT_SUPPLY_TRUCK_BUFFER_RATIO = 1.2								-- This modifies the amount of trucks taken from the stockpile by the set factor for the AI, if set to for example 1.2 the need is multiplied by 1.2, that way the AI can be made to produce a buffer of trucks. can be modified by wanted_supply_trucks min_wanted_supply_trucks ai strats
NDefines.NAI.DEFAULT_SUPPLY_TRAIN_NEED_FACTOR = 1.2     							-- AI multiplies current train usage by this to determine desired nr of wanted trains. Can be modified by wanted_supply_train min_wanted_supply_trains ai strats.
NDefines.NAI.DIVISION_SUPPLY_RATIO_TO_MOTORIZE = 0.95								-- If supply ratio is less than this, consider motorizing any applicable nearby supply hub
NDefines.NAI.UPDATE_SUPPLY_MOTORIZATION_FREQUENCY_HOURS = 48    		 			-- Check if activating motorization would improve supply situation this often.
NDefines.NAI.FIX_SUPPLY_BOTTLENECK_SATURATION_THRESHOLD = 1.1						-- Try to fix supply bottlenecks if supply node saturation exceeds this value.

----------- Army leader assignment

NDefines.NAI.ARMY_LEADER_MIN_DIVISIONS_FOR_HQ = 6									-- Army must contain at least this many divisions before the AI will deploy an HQ unit for it
NDefines.NAI.MAX_DEPLOYED_ARMY_HQS = 20												-- AI will not deploy more than this many army HQs at once

----------- LEND LEASE

NDefines.NAI.BASE_RELUCTANCE = 10 													-- Base reluctance applied to all diplomatic offers

NDefines.NAI.DIPLOMACY_LEND_LEASE_MONTHS_TO_CANCEL = 6								-- AI will not cancel a lend lease offer until this time has passed
NDefines.NAI.LENDLEASE_FRACTION_OF_PRODUCTION = 0.5									-- Base fraction AI would send as lendlease
NDefines.NAI.LENDLEASE_FRACTION_OF_STOCKPILE = 0.75									-- Base fraction AI would send as lendlease

NDefines.NAI.MINIMUM_EQUIPMENT_TO_ASK_LEND_LEASE = -100								-- AI will accept to lend lease this equipment only if our stockpile is less than that.
NDefines.NAI.MINIMUM_CONVOY_TO_ASK_LEND_LEASE = 200									-- AI will accept to lend lease convoys only if our stockpile is less than that (special case because convoy stockpile can't be negative).
NDefines.NAI.MINIMUM_FUEL_DAYS_TO_ASK_LEND_LEASE = 60								-- AI will accept to lend lease fuel only if the player have less fuel than this number multiply by his max daily consumption.
NDefines.NAI.MINIMUM_FUEL_DAYS_TO_ACCEPT_LEND_LEASE = 60					 		-- AI will accept to lend lease fuel only if they have more fuel than this number multiply by their max daily consumption. Note that for a GiE asking to its host, we divide this number by 2.

----------- INVASIONS

NDefines.NAI.MAX_DISTANCE_NAVAL_INVASION = 200.0									-- AI is extremely unwilling to plan naval invasions above this naval distance limit.
NDefines.NAI.MAX_UNIT_RATIO_FOR_INVASIONS = 0.35									-- countries won't use armies more than this ratio of total units for invasions
NDefines.NAI.MAX_INVASION_FRONT_SCORE = 2400										-- max score for naval invasion front scores
NDefines.NAI.MIN_FRONT_SCORE_FOR_AFTER_INVASION_AREAS = 1800						-- min score for army fronts that are created on recently invaded regions
NDefines.NAI.INVASION_COASTAL_PROVS_PER_ORDER = 28									-- AI will consider one extra invasion per number of provinces stated here (num orders = total coast / this)
NDefines.NAI.NAVAL_INVADED_AREA_PRIO_DURATION = 270									-- after successful invasion, AI will prio the enemy area for this number of days
NDefines.NAI.NAVAL_INVADED_AREA_PRIO_MULT = 2.0										-- fronts that belongs to recent invasions gets more prio
NDefines.NAI.MIN_NUM_CONQUERED_PROVINCES_TO_DEPRIO_NAVAL_INVADED_FRONTS = 60		-- if you conquer this amount of provinces after a naval invasion, it will lose its prio status and will act as a regular front
NDefines.NAI.MAX_INVASION_SIZE = 24													-- max invasion group size
NDefines.NAI.MAX_UNITS_FACTOR_INVASION_ORDER = 1.4									-- Factor for max number of units to assign to naval invasion orders
NDefines.NAI.DESIRED_UNITS_FACTOR_INVASION_ORDER = 1.4								-- Factor for desired number of units to assign to naval invasion orders
NDefines.NAI.MIN_UNITS_FACTOR_INVASION_ORDER = 1.2									-- Factor for min number of units to assign to naval invasion orders
NDefines.NAI.ENEMY_NAVY_STRENGTH_DONT_BOTHER = 5.0

NDefines.NAI.CANCEL_INVASION_COMBAT_DISADVANTAGE_RATIO = 3.5    					-- If the enemy's advantage ratio over us during invasion combat is more than <value>, allow canceling the attack
NDefines.NAI.CANCEL_INVASION_COMBAT_MIN_DURATION_HOURS = 720    					-- Only allow cancelling invasion combat if at least <value> hours have passed

----------- NAVY

NDefines.NAI.MISSING_CONVOYS_BOOST_FACTOR = 0.0										-- The more convoys a country is missing, the more resources it diverts to cover this.						-- If the enemy has a navy at least these many times stronger that the own, don't bother invading

NDefines.NAI.AI_TASKFORCE_REQUIRED_RESERVE_RATIO = 0.05	-- Fraction of required TF optimal composition held in reserve for reinforcement (rounded up per type)
-- Fix 53b (2026-08-13, checklist R36): the four escort SCORE terms below were all
-- zeroed, so a convoy-escort mission could score points from nothing except transient
-- region convoy danger, while patrol kept its full vanilla score (WA does not override
-- NAVAL_MISSION_PATROL_NEAR_OWNED = 500 / _NEAR_CONTROLLED = 140 - the overrides are
-- commented out at the bottom of this section, so vanilla's values apply). Escort must
-- still clear a mission threshold of 100, so with every score term at 0 it fired only
-- where U-boats had just made a massacre, and lapsed again as that threat decayed -
-- which is exactly R36's observed shape: escort share that tracks nothing but recent
-- sinkings, swings 20-140 hulls month to month, and regresses late-war as raiding falls
-- off while the navy grows. Restored to the vanilla 1.18 values so escort scores
-- structurally (proportional to convoys present) instead of reactively.
NDefines.NAI.CONVOY_ESCORT_MUL_FROM_NO_CONVOYS = 0.02								-- score multiplier when no convoys are around  [Fix 53b: was 0, vanilla 0.02]
NDefines.NAI.CONVOY_ESCORT_SCORE_FROM_CONVOYS = 15          				    	-- score for each convoy you have in area  [Fix 53b: was 0, vanilla 15]
-- Fix 86 (2026-08-15, checklist R36, campaign af003548). Fix 53b's note on the next line
-- said "escort no longer depends on this term"; the save says otherwise. At 1944.6 the USN
-- ran 63 convoy-demand regions (72-215 convoys each on 44/55/243/247/54) with the 53b score
-- terms live, 22 pure-screen 20-hull task forces parked at Norfolk with mission 0, 14 idle
-- admirals, fuel 100% - and ZERO escort task forces. ENG in the same save escorted exactly
-- its per_region_danger set (7 of 8 regions with danger > 0, none without), and the USA's
-- own convoy_escort_presence_history shows it DID escort 48/69/243 for hundreds of ticks
-- and dropped each one as its danger decayed to 0. Escort objectives are therefore created
-- where a country's OWN convoys were recently sunk, and only there; the score terms rank
-- objectives that already exist. The Kriegsmarine sinks British convoys (ENG danger 22 825
-- on 43, 21 775 on 243) and almost no American ones (USA 385 on 43, 10-35 elsewhere), so the
-- USN has nothing to react to and parks - the R36 shape for six campaigns.
-- Two engine terms govern that reaction, both changed here to make escort respond to ANY
-- recent loss instead of only to sustained slaughter:
--   REGION_CONVOY_DANGER_DAILY_DECAY  5 -> 4  (vanilla 2; WA's 5 is uncommented and dates from
--     the initial commit). Danger memory now outlives the gap between sinkings a little
--     longer; the bigger lever is the per-sinking threat below.
--   REGION_THREAT_PER_SUNK_CONVOY   50 -> 100 (vanilla 2, WA 50 since 2020). Playtest note
--     2026-08-16: the mission assigner behaves inconsistently while a region's threat sits
--     around 50 - one sinking now lands at 100, clear of that band, and decays through it
--     in ~12 days instead of starting inside it.
--   CONVOY_DANGER_FOR_MAX_IMPORTANCE 400 -> 50 (below; vanilla 400, WA never overrode it).
--     Protection importance saturates at ONE sunk convoy (REGION_THREAT_PER_SUNK_CONVOY, now 300)
--     rather than eight - a navy that loses little still gets a full-strength objective on
--     the region where it lost it.
-- Blast radius: convoy-danger memory and escort-importance scaling, AND region avoidance:
-- REGION_THREAT_LEVEL_TO_AVOID/BLOCK_REGION (below) is a multiple of the per-sinking threat
-- and must move with it - see [convoy-region-block] there; the escort share stays capped by
-- MAX_SCREEN_TASKFORCES_FOR_CONVOY_DEFENSE_MIN/MAX (0.3-0.7); raiding, patrol and strike
-- scoring do not read either term. Symmetric: GER and JAP get the same responsiveness.
-- Pre-registered read (R36): USA per_region_danger non-zero on >= 4 Atlantic corridor
-- regions at the first wartime summer save, and >= 1 USA escort task force holding a
-- corridor region (43/44/55/243/247) at 3 consecutive 6-month anchors. If USA escort stays
-- at 0 with these two in place, the objective generator is not danger-driven either and the
-- next probe is the ai_strategy-invisible engine path, not another define.
NDefines.NAI.REGION_CONVOY_DANGER_DAILY_DECAY = 4 --5  [Fix 86: was 5, vanilla 2; 4 chosen (not 2) so memory lengthens without hoarding - see the 100-per-sinking note below]
NDefines.NAI.REGION_THREAT_PER_SUNK_CONVOY = 300 --25								-- When convoys are sunk it generates threat in the region which the AI uses to prio nalval missions. Coupled: REGION_THREAT_LEVEL_TO_AVOID/BLOCK_REGION below = 1000 x this value.  [Fix 86: was 50, vanilla 25. 100 so that ONE sinking already sits above the ~50 band where the mission assigner was observed to flip between assignments (playtest note 2026-08-16); pairs with CONVOY_DANGER_FOR_MAX_IMPORTANCE = 50 below, so a single loss saturates the protection importance outright]
NDefines.NAI.CONVOY_DANGER_FOR_MAX_IMPORTANCE = 50								-- convoy danger at which the protection importance saturates  [Fix 86: vanilla 400, not previously overridden]
NDefines.NAI.NAVAL_MISSION_ESCORT_NEAR_OWNED = 300									-- Extra escort mission score near owned provinces  [Fix 53b: was 0, vanilla 300]
NDefines.NAI.NAVAL_MISSION_ESCORT_NEAR_CONTROLLED = 200								-- Extra escort mission score near controlled provinces  [Fix 53b: was 0, vanilla 200]

NDefines.NAI.MAX_SCREEN_TASKFORCES_FOR_MINE_LAYING = 0.05							-- maximum ratio of screens forces to be used in mine laying
NDefines.NAI.MAX_SCREEN_TASKFORCES_FOR_MINE_SWEEPING = 0.05 						-- maximum ratio of screens forces to be used in mine sweeping
NDefines.NAI.MAX_SCREEN_TASKFORCES_FOR_CONVOY_DEFENSE_MIN = 0.3						-- minimum ratio of all screen-ships forces to be used in convoy defense (increases up to max as AI loses convoys).
NDefines.NAI.MAX_SCREEN_TASKFORCES_FOR_CONVOY_DEFENSE_MAX = 0.7 					-- maximum ratio of all screen-ships forces to be used in convoy defense (increases up to max as AI loses convoys).
NDefines.NAI.MAX_SCREEN_TASKFORCES_FOR_CONVOY_DEFENSE_MAX_CONVOY_THREAT = 1000		-- AI will increase screen assignment for escort missions as threat increases
NDefines.NAI.MAX_SCREEN_FORCES_FOR_INVASION_SUPPORT = 0.2 							-- max ratio of screens forces to be used in naval invasion missions
NDefines.NAI.MAX_CAPITAL_FORCES_FOR_INVASION_SUPPORT = 0.3 							-- max ratio of capital forces to be used in naval invasion missions

NDefines.NAI.CARRIER_TASKFORCE_MAX_CARRIER_COUNT = 10 								-- optimum carrier count for carrier taskforces
NDefines.NAI.CAPITAL_TASKFORCE_MAX_CAPITAL_COUNT = 10 								-- optimum capital count for capital taskforces
NDefines.NAI.SCREEN_TASKFORCE_MAX_SHIP_COUNT = 5									-- optimum screen count for screen taskforces !DONT INCREASE! (Affects patrol task forces and breaks stuff)
NDefines.NAI.SCREENS_TO_CAPITAL_RATIO = 3.0											-- screens to capital/carrier count in carrier & capital taskforces

NDefines.NAI.MAX_CARRIER_OVERFILL = 1.0												-- Carriers will be overfilled to this amount if there are doctrines to justify it
NDefines.NAI.MIN_CAPITALS_FOR_CARRIER_TASKFORCE = 10								-- carrier fleets will at least have this amount of capitals
NDefines.NAI.CAPITALS_TO_CARRIER_RATIO = 1.0										-- capital to carrier count in carrier taskfoces

NDefines.NAI.MIN_MAIN_SHIP_RATIO = 0.3                      						-- if main ship ratio is below this, steal other ships.
NDefines.NAI.MIN_SUPPORT_SHIP_RATIO = 0.7                   						-- if support ship ratio is below this, steal other ships.  [Fix 54: was 1.0, vanilla 0.7 - see the valve note on MIN_SUPPORT_SHIP_TO_SPARE below]
NDefines.NAI.MIN_MAIN_SHIP_RATIO_TO_REINFORCE = 0.5        	 						-- the main ships will be tried to reinforce this level.
NDefines.NAI.MIN_SUPPORT_SHIP_RATIO_TO_REINFORCE = 0.9    		 					-- the support ships will be tried to reinforce this level.
NDefines.NAI.MIN_MAIN_SHIP_TO_SPARE = 1.0                   						-- can only steal ships from a task force if their main ship ratio is above this.
-- Fix 54 (2026-08-13, checklist R36): was 3.0, vanilla 1.0. The pre-registered
-- condition written here by Fix 53b - "only lower this if escort share rises and then
-- plateaus below MAX_SCREEN_TASKFORCES_FOR_CONVOY_DEFENSE_MIN (0.3)" - was met on the
-- 1942.10 paired probe of campaign 02bd4445: escort doubled (40 -> 80 hulls at an
-- identical date, v4 vs v6 build) and settled at 13% of screens, against an engine
-- floor of 30%. Scoring is no longer the binding constraint; screen reallocation is.
--
-- This value and MIN_SUPPORT_SHIP_RATIO above are ONE mechanism and were set in the
-- same commit (8b736abd1, 2024-12-20). Together they are a ONE-WAY VALVE:
--   fill a task force's screens up to 1.0 of its desired complement (vanilla 0.7),
--   release screens from it only above 3.0 (vanilla 1.0).
-- Vanilla's band is 0.7 -> 1.0; WA's was 1.0 -> 3.0. Any screen that ever joins a
-- strike, patrol or parked task force is captured for good, which is what ENG's
-- 282-340-ship admiral-less holding fleet is made of, and why escort assignment
-- REGRESSES late war: rebuilt strike forces absorb the escorts and never give them
-- back. Both halves restored to vanilla; changing only one leaves the ratchet.
--
-- Blast radius is bounded to ship reallocation between a country's own task forces -
-- it does not touch mission scoring, thresholds, region assignment or production.
NDefines.NAI.MIN_SUPPORT_SHIP_TO_SPARE = 1.0               							-- can only steal ships from a task force if their support ship ratio is above this.  [Fix 54: was 3.0, vanilla 1.0]
NDefines.NAI.MIN_MAIN_SHIP_RATIO_TO_MERGE = 0.7            							-- try merge task force if main ship ratio is lower than this.
NDefines.NAI.MAX_MAIN_SHIP_RATIO_TO_MERGE = 1.001          							-- if resulting main ship ratio would be at most this, allow merging into this task force.
NDefines.NAI.MAIN_SHIP_RATIO_TO_SPLIT = 1.8                 						-- if main ship ratio in a task force is larger than this, split it. (If a carrier TF wants 4 carriers (see defines above), but it has more than [this * 4] carriers, then we try to split the TF.)

-- [convoy-region-block] the AI marks a sea region avoided/blocked for its convoys once the region's
-- convoy danger (REGION_THREAT_PER_SUNK_CONVOY per sinking, minus REGION_CONVOY_DANGER_DAILY_DECAY
-- per day) crosses these. Design: 1000 net sinkings, i.e. never in practice - a blocked home
-- approach costs a maritime AI its whole trade. Assumes both thresholds = 1000 x the per-sinking
-- threat above; gone when a save shows per_region_danger >= threshold on a live trade region.
NDefines.NAI.REGION_THREAT_LEVEL_TO_AVOID_REGION = 300 * 1000						-- How much threat must be generated in region ( by REGION_THREAT_PER_SUNK_CONVOY ) so the AI will decide to mark the region as avoid
NDefines.NAI.REGION_THREAT_LEVEL_TO_BLOCK_REGION = 300 * 1000						-- How much threat must be generated in region ( by REGION_THREAT_PER_SUNK_CONVOY ) so the AI will decide to mark the region as avoid

--NDefines.NAI.NAVAL_MISSION_AGGRESSIVE_PATROL_DIVISOR = 3							-- Divides patrol score when not defending
--NDefines.NAI.NAVAL_MISSION_PATROL_NEAR_OWNED = 0									-- Extra patrol mission score near owned provinces
--NDefines.NAI.NAVAL_MISSION_PATROL_NEAR_CONTROLLED = 0								-- Extra patrol mission score near controlled provinces

NDefines.NAI.NAVAL_DOCKYARDS_SHIP_FACTOR = 2										-- The extent to which number of dockyards play into amount of sips a nation wants
-- [can-transit-attrition] vanilla 25 kept: missions and strategic-region assignment are
-- FLEET-level properties (a task force flies a mission only if its fleet holds at least
-- one strategic_region), so the fleet-merge target is the region-holding-slot count -
-- a large target pools idle tonnage into giant region-less, admiral-less holding fleets
-- and starves escort/patrol coverage. Stale if idle screens stop pooling in region-less
-- fleets while this reads 25.
NDefines.NAI.NAVY_PREFERED_MAX_SIZE = 25											-- AI will generally attempt to merge fleets into this size, but as a soft limit.
NDefines.NAI.SUB_TASKFORCE_MAX_SHIP_COUNT = 5										-- optimum sub count for sub taskforces
NDefines.NAI.PRODUCTION_MAX_PROGRESS_TO_SWITCH_NAVAL = 0.09							-- AI will not replace ships being built by newer types if progress is above this
NDefines.NAI.PRODUCTION_WAIT_TO_FINISH_IF_EXPENSIVE = 0.09      					-- If produced item is expensive (producing less than one/week), wait to finish item if progress is above this
--NDefines.NAI.PRODUCTION_WAIT_TO_FINISH_IF_CHEAP = 0.0         			 		-- If produced item is cheap (producing more than one/week), wait to finish item if progress is above this


NDefines.NAI.NAVAL_MISSION_MINES_PLANTING_NEAR_OWNED = 100000
NDefines.NAI.NAVAL_MISSION_MINES_SWEEPING_NEAR_OWNED = 100000	 					-- How likely the AI will do the sweeping missions. The value is scaled by the amount of mines to sweep.

------------------------------------------------- AIR
NDefines.NAI.AI_AIR_MISSION_COVERAGE_TO_STAY_PUT = 0.1					-- AI will not rebase air wings on missions if their new mission target exceeds this percentage of region coverage
NDefines.NAI.RAIDS_MIN_SUCCESS_FOR_LAUNCH = 0.3                  	 				-- The AI will not launch a raid if the chance of success is lower than this. Can be overridden per raid type via `ai_min_success_chance`.
NDefines.NAI.RAIDS_AVOID_SAME_TARGET_DURATION_DAYS = 90           					-- After a raid is finished/canceled, AI is less likely to raid the same target for this time.

--NDefines.NAI.AIR_WING_REINFORCEMENT_LIMIT = 100									-- Doesnt exist anymore

NDefines.NAI.MINES_SWEEPING_PLANES_PER_MAX_MINES = 1 								-- Amount of air wings request for mines sweeping when there is max amount of mines planted by enemy in certain region
NDefines.NAI.MINES_PLANTING_PLANES_PER_MAX_DESIRE = 1								-- Amount of air wings request for mines planting when there is max desire for it.

NDefines.NAI.NAVAL_COMBAT_AIR_IMPORTANCE = 500.0
NDefines.NAI.NAVAL_AIR_SUPERIORITY_IMPORTANCE = 1.0                             	-- Strategic importance of air superiority ( amount of enemy planes in area )
NDefines.NAI.NAVAL_MIN_EXCORT_PLANES = 100										-- Min amount of planes requested to excort operations. PROTECTS: naval strikes flying unescorted. ASSUMES the engine counts PLANES - the dead NAVAL_MIN_EXCORT_WINGS = 5 this replaces counted wings, so 100 is a NEW floor (vanilla has none, 0), not a unit conversion; the number is ASSUMED, uncalibrated. WRONG IF: fighter wings sit parked on naval regions while a land front runs short - a need-blind floor keeps asking after demand is met.
NDefines.NAI.NAVAL_IMPORTANCE_SCALE = 10.0
NDefines.NAI.MAX_FUEL_CONSUMPTION_RATIO_FOR_AIR_TRAINING = 0.9						-- ai will use at most this ratio of affordable fuel for air training
NDefines.NAI.NAVAL_FIGHTERS_PER_PLANE = 1.0                                         -- Amounts of air superiority planes requested per enemy plane
NDefines.NAI.NAVAL_STRIKE_PLANES_PER_SHIP = 40										-- Amount of bombers requested per enemy ship
NDefines.NAI.NAVAL_STRIKE_PLANES_PER_ARMY = 20										-- Amount of planes requested per enemy army
NDefines.NAI.NAVAL_SHIP_IN_PORT_AIR_IMPORTANCE = 20.0                             	-- Naval ship in the port air importance
NDefines.NAI.PORT_STRIKE_PLANES_PER_SHIP = 20										-- Amount of bombers request per enemy ship in the port

----------- Experiment, should stop the AI from having staring contests with forts, if AI starts suiciding maginot issue is here

NDefines.NAI.FORT_LEVEL_TO_CONSIDER_HIGHLY_FORTIFIED = 9							-- Provinces above this level of fortification will be considered highly fortified by plan evaluation
NDefines.NAI.FORTIFIED_RATIO_TO_CONSIDER_A_FRONT_FORTIFIED = 0.25 					-- ai will consider a front fortified if this ratio of provinces has fort
--NDefines.NAI.HEAVILY_FORTIFIED_RATIO_TO_CONSIDER_A_FRONT_FORTIFIED = 0.8			-- ai will consider a front super fortified if this ratio of provinces has lots of forts
NDefines.NAI.FORTIFIED_MIN_ORG_FACTOR_TO_CONSIDER_A_FRONT_FORTIFIED = 0.1 		-- ai will treat fortified provinces as unfortified if no unit in that province has an organization factor at least this high

----------- End

NDefines.NAI.AGGRESSIVENESS_CHECK_PARTLY_FORTIFIED = 2.0							-- if front strength balance is at or above this value versus a party fortified enemy, we do a balanced attack
NDefines.NAI.AGGRESSIVENESS_CHECK_PARTLY_FORTIFIED_WEAK_POINTS = 1.1				-- if front strength balance is at or above this value versus a party fortified enemy, we rush attack weak points; below this value, we are careful
NDefines.NAI.AGGRESSIVENESS_CHECK_FULLY_FORTIFIED = 10								-- if front strength balance is at or above this value versus a fully fortified enemy with no weak points, we do a balanced attack instead being careful
NDefines.NAI.AGGRESSIVENESS_CHECK_FULLY_FORTIFIED_POCKET = 6						-- if front strength balance is at or above this value versus a fully fortified enemy in a pocket, we do a balanced attack instead being careful

NDefines.NAI.LAND_DEFENSE_AIR_SUPERIORITY_IMPORTANCE = 2.0							-- Strategic importance of air superiority ( amount of enemy planes in area )
NDefines.NAI.LAND_DEFENSE_CIVIL_FACTORY_IMPORTANCE = 150							-- Strategic importance of civil factories
NDefines.NAI.LAND_DEFENSE_MILITARY_FACTORY_IMPORTANCE = 200							-- Strategic importance of military factories
NDefines.NAI.LAND_DEFENSE_FIGHERS_PER_PLANE = 2.0									-- Amount of air superiority planes requested per enemy plane
NDefines.NAI.LAND_DEFENSE_SUPPLY_HUB_IMPORTANCE = 80								-- Strategic importance of supply hubs
NDefines.NAI.LAND_DEFENSE_AA_IMPORTANCE_FACTOR = 1.0								-- Factor of AA influence on strategic importance ( 0.0 - 1.0 )
NDefines.NAI.LAND_DEFENSE_INFRA_IMPORTANCE_FACTOR = 70								-- Factor of infrastructure influence on strategic importance ( 0.0 - 1.0 )

NDefines.NAI.LAND_DEFENSE_SAM_MISSILE_IMPORTANCE_FACTOR = 0							-- Importance factor of using sam missiles for regions strategic importance. Higher value will increase the usage

NDefines.NAI.GUN_EMPLACEMENT_MIN_ASSIGN_SCORE = 10000000							-- Minimum total score for region to be considered for gun emplacement air missions
NDefines.NAI.GUN_EMPLACEMENT_MIN_PRIO_ASSIGN_SCORE = 10000000						-- Minimum total score for region to be considered for critical gun emplacement air missions
NDefines.NAI.GUN_EMPLACEMENT_ASSIGN_SCORE_REDUCTION_PER_ASSIGNMENT = 0				-- each assigned gun emplacement reduces the score of a region by this amount

NDefines.NAI.LAND_COMBAT_AIR_SUPERIORITY_IMPORTANCE = 2.0 							-- Strategic importance of air superiority ( amount of enemy planes in area )
NDefines.NAI.LAND_COMBAT_OUR_ARMIES_AIR_IMPORTANCE = 25 							-- Strategic importance of our armies
NDefines.NAI.LAND_COMBAT_OUR_COMBATS_AIR_IMPORTANCE = 100							-- Strategic importance of our armies in the combats
NDefines.NAI.LAND_COMBAT_IMPORTANCE_SCALE = 5 										-- Lend combat total importance scale (every land combat score get's multiplied by it)
NDefines.NAI.LAND_COMBAT_FIGHTERS_PER_PLANE = 2.0									-- Amount of air superiority planes requested per enemy plane
NDefines.NAI.LAND_COMBAT_CAS_PER_ENEMY_ARMY = 100									-- Amount of CAS planes requested per enemy army
NDefines.NAI.AIR_SUPERIORITY_FOR_FRIENDLY_CAS_RATIO = 1.0							-- Demand at least this proportion of our cas planes as air superiority regardless of other needs
NDefines.NAI.LAND_COMBAT_CAS_PLANES_PER_ENEMY_ARMY_LIMIT = 1500						-- Limit of CAS planes requested by enemy armies
NDefines.NAI.LAND_COMBAT_ANTI_LOGISTICS_PER_ENEMY_ARMY = 0    						-- Amount of CAS planes requested per enemy army for anti-logistics
NDefines.NAI.LAND_COMBAT_CAS_PER_COMBAT = 300										-- Amount of CAS requested per combat, 90cw x 3 cas per cw
NDefines.NAI.LAND_COMBAT_BOMBERS_PER_LAND_FORT_LEVEL = 30							-- Amount of bomber planes requested per enemy land fort level
NDefines.NAI.LAND_COMBAT_MIN_EXCORT_PLANES = 200									-- Min amount of planes requested to excort operations. PROTECTS: CAS and bombers over a land combat flying unescorted. ASSUMES the engine counts PLANES - the dead LAND_COMBAT_MIN_EXCORT_WINGS = 3 this replaces counted wings; 80 -> 200 is 2.5x, below this block's own scale (WA runs CAS_PER_COMBAT 300 vs vanilla 60, BOMBERS_PER_LAND_FORT_LEVEL 30 vs 6), but still ASSUMED. WRONG IF: escort requests crowd out CAS on the same front.
NDefines.NAI.LAND_COMBAT_INTERCEPT_PER_PLANE = 0.5									-- Amount of interception planes requested per enemy plane

NDefines.NAI.NAVAL_COMBAT_TRANSFER_AIR_IMPORTANCE = 500.0							-- Naval combat involving enemy land units

NDefines.NAI.STR_BOMB_AIR_SUPERIORITY_IMPORTANCE = 0.10								-- Strategic importance of air superiority ( amount of enemy planes in area )

NDefines.NAI.STR_BOMB_MIN_ENEMY_FIGHTERS_IN_AREA = 3000							    -- If amount of enemy fighters is higher than this mission won't perform
NDefines.NAI.STR_BOMB_FIGHTERS_PER_PLANE = 1.5									    -- Amount of air superiority planes requested per enemy plane
NDefines.NAI.STR_BOMB_MIN_EXCORT_PLANES = 2000									    -- Min amount of planes requested to excort operations
NDefines.NAI.RECON_PLANES_NAVAL = 500                           					-- scale on recon for naval areas
NDefines.NAI.RECON_PLANES_LAND_COMBAT = 25                   	 					-- scale on recon for land combat areas
NDefines.NAI.RECON_PLANES_STRATEGIC = 50                     	 					-- scale on recon for strategic areas

NDefines.NAI.AI_FRACTION_OF_FIGHTERS_RESERVED_FOR_INTERCEPTION = 0.25				-- Percentage of fighters we reserve for interception vs AS
NDefines.NAI.LAND_DEFENSE_INTERCEPTORS_PER_PLANE = 0.5
NDefines.NAI.LAND_DEFENSE_INTERCEPTORS_PER_BOMBERS = 0.5						-- vanilla key is plural (INTERCEPTORS_PER_BOMBERS, vanilla 0.8); the old mod lines were spelt INTERSEPTORS and never applied

NDefines.NAI.DAYS_BETWEEN_AIR_PRIORITIES_UPDATE = 2							-- Amount of days between air ai updates priorities for air wings ( from 1 to N )
NDefines.NAI.MAX_AIR_REGIONS_TO_CARE_ABOUT = 15
------------------------------------------------- END

NDefines.NAI.UNLOCK_SPIRIT_AI_WILL_DO_FACTOR = 200              					-- Factor for scripted ai_will_do value
NDefines.NAI.UNLOCK_SPIRIT_MODIFIER_FACTOR = 0.0              						-- Factor for AI's evaluated value of the modifiers connected to the spirit
NDefines.NAI.UNLOCK_SPIRIT_USE_TRUNCATION_SELECT = true       						-- Whether to use truncation select or roulette-wheel select. Set threshold for truncation select below.
NDefines.NAI.UNLOCK_SPIRIT_TRUNCATION_SELECT_THRESHOLD = 1.0  						-- Valid between [0.0, 1.0]. When unlocking spirits, select randomly from all spirits with AI score >= VALUE * HighestSpiritScore. To always select the best, set this value to 1.0. To select fully randomly, set this value to 0.0.

-- Expeditionary forces (Fix 106, 2026-08-17). These three are NOT the lever, and a first pass at this
-- problem nearly retuned them on that mistaken premise - recorded here so the next author does not
-- repeat it. The lever is the `support` ai_strategy type: "Pursues AI to support a certain country
-- within wars, sending lend lease, volunteers, or expeditionary forces." It is in the engine's token
-- list, the mod already uses it 56 times, and `common/ai_strategy/documentation.info` gives no example
-- for it - which is exactly how it gets missed.
--
-- measured: 7c7803a8 (123 monthly saves) - the feature WORKS in this build (SIK->SOV, ITL->ITA,
-- BUL->ROM lend divisions) and no Allied minor ever lends. The reason is upstream of these latches:
-- the engine's own `ai/expeditionary_force_data` block, which exists only once it has formed an
-- intent toward a `tag=`, is ABSENT on AST/NZL/CAN/SAF/RAJ/HOL/FRA at every date - no target was
-- ever selected, so the casualty test was never reached. In the same campaign every `support` block
-- runs major -> someone (USA -> ENG/SOV 500, USA -> AST/CHI 100, ENG -> SOV 500); not one Allied
-- minor supports the major it fights under. Fix 106 adds those blocks; see
-- WA_AI_MILITARY_FACTION_ALLIES_DIPLOMACY.txt.
--
-- The pull-back / not-send casualty ratios are set once, in the diplomacy block further down
-- (0.9 / 0.9, anti-shuffle tuning next to NUM_DAYS_TO_PULL_EXPEDITIONARIES_BACK). The sender ratio
-- they test - cumulative casualties over deployed manpower - reads 0.5 to 4.3 for every Allied
-- contingent by 1943.11 and 0.51 / 0.78 for USA and ENG themselves, and casualties are MONOTONIC,
-- so even 0.9 can be a one-way latch that shuts for a long-war belligerent. That remains a live
-- suspicion, NOT a finding: it is unobservable until a country actually reaches the test, and none
-- has. Revisit only once R70 shows `expeditionary_force_data` present on an Allied minor with
-- `do_not_send_forces=yes` - that reading, and only that reading, makes these numbers the binding
-- constraint.
NDefines.NAI.MAX_REQUEST_EXPEDITIONARIES_ARMY_RATIO = 0.5							-- AI will not accept expeditionary requests if its expeditions are above this ratio

NDefines.NAI.REFIT_SHIP_RELUCTANCE = 7												-- How often to consider refitting to new equipment variants for ships in the field
NDefines.NAI.REFIT_SHIP_PERCENTAGE_OF_FORCES = 1.0									-- How big part of the navy that should be considered for refitting

NDefines.NAI.MAX_FACTORY_TO_SPARE_FOR_MISSION_FUEL_TRADE_IN_PEACE = 0.1 			-- amount of factories to spend on oil trade in case of fuel need for missions in peace time
NDefines.NAI.MAX_FACTORY_TO_SPARE_FOR_CRITICAL_MISSION_FUEL_TRADE_IN_PEACE = 0.2 	-- amount of factories to spend on oil trade in case of fuel need for prio missions in peace time
NDefines.NAI.MAX_FACTORY_TO_TRADE_FOR_FUEL_IN_PEACE = 0.5
NDefines.NAI.FUEL_CONSUMPTION_MULT_FOR_FUEL_SAVING_MODE = 4.0						-- fuel consumptions will be limited by this ratio in fuel saving mode
NDefines.NAI.FUEL_CONSUMPTION_MULT_REGULAR_FUEL_MODE = 4.0							-- fuel consumptions will be limited by this ratio in regular fuel mode
NDefines.NAI.FUEL_CONSUMPTION_MULT_AGRESSIVE_FUEL_MODE = 10.0						-- fuel consumptions will be limited by this ratio in aggressive fuel usage mode
NDefines.NAI.WANTED_MAX_FUEL_BUFFER_IN_DAYS_FOR_ARMY_MAX_CONSUMPTION = 60	  		-- AI will try to buffer at least this amount of days on max consumption, will trade if necesarry and will go into fuel saving mode/aggresive mode using this buffer
NDefines.NAI.WANTED_MAX_FUEL_BUFFER_IN_DAYS_FOR_AIR_MAX_CONSUMPTION = 60  			-- AI will try to buffer at least this amount of days on max consumption, will trade if necesarry and will go into fuel saving mode/aggresive mode using this buffer
NDefines.NAI.WANTED_MAX_FUEL_BUFFER_IN_DAYS_FOR_NAVY_MAX_CONSUMPTION = 60 	 		-- AI will try to buffer at least this amount of days on max consumption, will trade if necesarry and will go into fuel saving mode/aggresive mode using this buffer
NDefines.NAI.MIN_WANTED_MAX_FUEL = 5									   			-- minimum value for wanted fuel buffers for AI (in thousands)

-- [division-target-scaling] WA's overall balance makes vanilla division targets unattainable; stale if AI countries stop reaching their sustainable deployment ceiling.
NDefines.NAI.WANTED_UNITS_WEIGHT_FRONTS_WANT = 0.08									-- Weight of front needs when computing final nr wanted units
NDefines.NAI.WANTED_UNITS_WEIGHT_FACTORIES = 0.09									-- Weight of military factories when computing final nr wanted units
NDefines.NAI.WANTED_UNITS_WEIGHT_MANPOWER = 0.07									-- Weight of manpower availability when computing final nr wanted units
NDefines.NAI.WANTED_UNITS_MANPOWER_DIVISOR  = 17250 								-- Normalizing divisor for AI manpower. (for each x max available manpower, they want one division). This has been adjusted to WA division manpower.
-- NDefines.NAI.WANTED_UNITS_MIN_DEFENCE_FACTOR = 0.5                        			-- Factor on units required for min defence

--NDefines.NAI.NUM_SILOS_PER_CIVILIAN_FACTORIES = 0.0025							-- ai will try to build a silo per this ratio of civ factories
--NDefines.NAI.NUM_SILOS_PER_MILITARY_FACTORIES = 0.024								-- ai will try to build a silo per this ratio of mil factories
--NDefines.NAI.NUM_SILOS_PER_DOCKYARDS = 0.02										-- ai will try to build a silo per this ratio of dockyards

NDefines.NAI.MAX_FUEL_CONSUMPTION_RATIO_FOR_NAVY_TRAINING = 0.2						-- ai will use at most this ratio of affordable fuel for naval training
NDefines.NAI.MAX_FULLY_TRAINED_SHIP_RATIO_FOR_TRAINING = 0.99						-- ai will not train a taskforce if fully trained ships are above this ratio ([naval-invasion-discipline] N6, owner ruling: train to veteran crews like KR; a training ship counts x0 in dominance, so this relies on the invasion-support goal outranking training)

NDefines.NAI.MAX_UNITS_FACTOR_FRONT_ORDER = 1.0										-- Factor for max number of units to assign to area front orders (economy E8: vanilla restored, was 3.0 - inflated every front's demand 3x and kept the theatre distributor in permanent triage)
NDefines.NAI.DESIRED_UNITS_FACTOR_FRONT_ORDER = 1.1									-- Factor for desired number of units to assign to area front orders (economy E8: vanilla restored, was 3.0)
NDefines.NAI.MIN_UNITS_FACTOR_FRONT_ORDER = 1.0										-- Factor for min number of units to assign to area front orders (economy E8: vanilla restored, was 2.0)

NDefines.NAI.PLAN_ACTIVATION_SUPERIORITY_AGGRO = 10.0         					    -- How aggressive a country is in activating a plan based on how superiour their force is.

--NDefines.NAI.PLAN_VALUE_BONUS_FOR_MOVING_UNITS = 0.5								-- AI plans gets a bonus when units are not moving and ready to fight
NDefines.NAI.MIN_INVASION_PLAN_VALUE_TO_EXECUTE = 0.05								-- ai will only activate invasions if it is above this

NDefines.NAI.ENTRENCHMENT_WEIGHT = 2.0												-- AI should favour units with less entrenchment when assigning units around. (economy E8: vanilla restored, was 10.0 - 5x vanilla caused churn of dug-in units)

----------- AI Battleplan Execution
----------- AI Executes plan if PLAN_FACTION_STRONG_TO_EXECUTE and PLAN_FACTION_STRONG_TO_EXECUTE are both met, will cancel the plan if PLAN_FACTION_WEAK_TO_ABORT is met, wont reenable plan until first two are met again

NDefines.NAI.PLAN_FACTION_STRONG_TO_EXECUTE = 0.8									-- % or more of units in an order at high strength to consider executing the plan, these are ANDs so both (Org and strength) have to be true
NDefines.NAI.ORG_UNIT_STRONG = 0.5													-- Organization % for unit to be considered strong
NDefines.NAI.STR_UNIT_STRONG = 0.95													-- Strength (equipment) % for unit to be considered strong

NDefines.NAI.PLAN_FACTION_NORMAL_TO_EXECUTE = 0.8									-- % or more of units in an order at normal strength to consider executing the plan, these are ANDs so both (Org and strength) have to be true
NDefines.NAI.ORG_UNIT_NORMAL = 0.5													-- Organization % for unit to be considered normal
NDefines.NAI.STR_UNIT_NORMAL = 0.85													-- Strength (equipment) % for unit to be considered normal

NDefines.NAI.PLAN_FACTION_WEAK_TO_ABORT = 0.3										-- % or more of units in an order at weak strength to consider aborting the plan, these are ORs so only one (Org or strength) has to be true
NDefines.NAI.ORG_UNIT_WEAK = 0.05													-- Organization % for unit to be considered weak
NDefines.NAI.STR_UNIT_WEAK = 0.8													-- Strength (equipment) % for unit to be considered weak

NDefines.NAI.PLAN_ATTACK_MIN_ORG_FACTOR_LOW = 0.75									-- [anti-snaking-micro] was 0.85 (vanilla 0.85); lowered to 0.75 (matching MED = 0.75 so LOW >= MED > HIGH) so careful divisions at 75-85% org are not skipped before HandleAIMicroAttacks checks empty corridor necks (1.20.2.0 141116370.c:838-845)
NDefines.NAI.PLAN_ATTACK_MIN_STRENGTH_FACTOR_LOW = 0.85								-- Minimum strength for a unit to actively attack an enemy unit when executing a plan

NDefines.NAI.PLAN_ATTACK_MIN_ORG_FACTOR_MED = 0.75									-- (LOW,MED,HIGH) corresponds to the plan execution agressiveness level.
NDefines.NAI.PLAN_ATTACK_MIN_STRENGTH_FACTOR_MED = 0.8

NDefines.NAI.PLAN_ATTACK_MIN_ORG_FACTOR_HIGH = 0.5
NDefines.NAI.PLAN_ATTACK_MIN_STRENGTH_FACTOR_HIGH = 0.75

NDefines.NAI.PLAN_AVG_PREPARATION_TO_EXECUTE = 0.5									-- % or more average plan preparation before executing
NDefines.NAI.AI_FRONT_MOVEMENT_FACTOR_FOR_READY = 0.5			               		-- If less than this fraction of units on a front is moving  AI sees it as ready for action

NDefines.NAI.REVISITED_PROV_BOOST_FACTOR = 10                            			-- When the AI picks units for a front, it prioritises units already nearby.

NDefines.NAI.PLAN_FRONTUNIT_DISTANCE_FACTOR = 10.0									-- Factor for candidate units distance to front positions.
NDefines.NAI.ORDER_ASSIGNMENT_DISTANCE_FACTOR = 100.0								-- When the AI assigns units to orders, how much should distance be taken into account?
--NDefines.NAI.RELUCTANCE_TO_CHANGE_FRONT_FACTOR = 0.9								-- Factor for how reluctant the AI is to change a units order group.
--NDefines.NAI.REVISITED_PROV_PENALTY_FACTOR = 1.8									-- When the AI picks units for a front, it tries to spread out a bit which units it grabs.

-- [allied-division-stability] theatre-distributor damping: how often a division already holding a
-- front gets pulled to another one. The engine's own comment on MAX_PERCENT_UNMET names it the
-- shuffle control (0 = a front never poaches). 0 stays forbidden here so new fronts can still
-- recruit; assumes vanilla 1.19.2 defaults 0.5 / 0.25 / 0.5.
NDefines.NAITheatre.AI_THEATRE_DISTRIBUTION_MAX_PERCENT_UNMET_DEMAND_PER_FRONT = 0.2	-- vanilla 0.5: share of its unmet demand a front may take from lower-priority fronts
NDefines.NAITheatre.AI_THEATRE_DISTRIBUTION_SAME_THEATRE_SCORE_MODIFIER = 0.5			-- vanilla 0.25: higher = units more likely to stay within their current theatre
NDefines.NAI.REASSIGN_TO_ANOTHER_FRONT_FACTOR = 0.3									-- vanilla 0.5: <1 = reluctant to reassign a unit to another front

NDefines.NAI.FRONT_EVAL_UNIT_ACCURACY = 0.95										-- scale how stupid ai will act on fronts. 0 is potato
NDefines.NAI.EXTRA_NAVY_INTEL_FOR_CONVOY_RAIDING = 1.0                   			-- this amount of intel is added to navy intel while ai is assigning convoy raiding mission
NDefines.NAI.GARRISON_FRACTION = 0.0												-- How large part of a front should always be holding the line rather than advancing at the enemy (economy E8: vanilla restored, was 0.05)

NDefines.NAI.FRONT_TERRAIN_DEFENSE_FACTOR = 1.0										-- Multiplier applied to unit defense modifier for terrain on front province multiplied by terrain importance
NDefines.NAI.FRONT_TERRAIN_ATTACK_FACTOR = 2.0										-- Multiplier applied to unit attack modifier for terrain on enemy front province multiplied by terrain importance
NDefines.NAI.FALLBACK_LOSING_FACTOR = 0.0 					              		   	-- The lower this number  the longer the AI will hold the line before sending them to the fallback line
NDefines.NAI.PLAN_MIN_SIZE_FOR_FALLBACK = 50000										-- A country with less provinces than this will not draw fallback plans  but rather station their troops along the front
NDefines.NAI.UNIT_ASSIGNMENT_TERRAIN_IMPORTANCE = 10.0								-- Terrain score for units are multiplied by this when the AI is deciding which front they should be assigned to (economy E8: vanilla restored, was 0.05 - terrain matching was effectively disabled)

NDefines.NAI.MICRO_POCKET_SIZE = 6													-- Pockets with a size equal to or lower than this will be mocroed by the AI, for efficiency.
NDefines.NAI.POCKET_DISTANCE_MAX = 10000											-- shortest square distance we bother about chasing pockets

-- NDefines.NAI.VP_LEVEL_IMPORTANCE_HIGH removed: the engine keeps only VP_LEVEL_IMPORTANCE_MEDIUM, overridden below. Intent it carried (f7c81106a, initial commit): a three-rung VP importance ladder 1 / 5 / 20. The engine has one rung now, so the HIGH and LOW tiers are NOT recoverable - if that ladder is wanted back it needs a scripted mechanism, not a define.
NDefines.NAI.VP_LEVEL_IMPORTANCE_MEDIUM = 5											-- Victory points with values higher than or equal to this are considered to be of medium importance.
-- NDefines.NAI.VP_LEVEL_IMPORTANCE_LOW removed: same, the LOW rung (1) has no engine key either.

NDefines.NAI.START_TRAINING_EQUIPMENT_LEVEL = 0.9									-- ai will not start to train if equipment drops below this level
NDefines.NAI.STOP_TRAINING_EQUIPMENT_LEVEL = 0.85            						-- ai will not train if equipment drops below this level
NDefines.NAI.STOP_TRAINING_ACTIVE_COMBAT_RATIO = 0.05            					-- ai halts all training when more than this share of its divisions are in active combat (reinforce instead)
NDefines.NAI.DEPLOY_MIN_TRAINING_SURRENDER_FACTOR = 1.0								-- Required percentage of training (1.0 = 100%) for AI to deploy unit in wartime while surrender progress is higher than 0
NDefines.NAI.DEPLOY_MIN_EQUIPMENT_SURRENDER_FACTOR = 0.85							-- Required percentage of equipment (1.0 = 100%) for AI to deploy unit in wartime while surrender progress is higher than 0
NDefines.NAI.DEPLOY_MIN_TRAINING_PEACE_FACTOR = 1.0									-- Required percentage of training (1.0 = 100%) for AI to deploy unit in peacetime
NDefines.NAI.DEPLOY_MIN_EQUIPMENT_PEACE_FACTOR = 0.95								-- Required percentage of equipment (1.0 = 100%) for AI to deploy unit in peacetime
NDefines.NAI.DEPLOY_MIN_TRAINING_WAR_FACTOR = 1.0									-- Required percentage of training (1.0 = 100%) for AI to deploy unit in wartime
NDefines.NAI.DEPLOY_MIN_EQUIPMENT_WAR_FACTOR = 0.9									-- Required percentage of equipment (1.0 = 100%) for AI to deploy unit in wartime

NDefines.NAI.UPGRADE_DIVISION_RELUCTANCE = 14										-- How often to consider upgrading to new templates for units in the field
-- [armor-class-handoff] The two field-upgrade valves for era conversions (light->medium,
-- medium->modern via replace_with transitions). Too tight and a training queue that consumes tank
-- production blocks every field conversion; too loose and the AI converts half its armour at once
-- into a deficit of thousands of tanks that pulls factories for a year. 0.2 = share of the army
-- eligible per pass; 90 = longest re-equip time the AI accepts. Sign of too tight: fielded
-- divisions frozen on a transition template in imgui ai_templates with the match threshold met.
-- [modern-switch-amorce] Owner ruling 2026-09-20 took the limit from 120 to 90, the third step of
-- the same tightening (365 -> 120 -> 90). KNOWN TENSION, recorded so nobody quietly reverts it:
-- wa-lessons-learned (2026-08-29) names 90 as the value at which an AI whose tank production is
-- consumed by training never converts its fielded ones - and the modern switch now feeds exactly
-- such a queue through its priming and catch-up factory floors. Owner accepts that; the
-- WA_TEST_armor_budget convert: row is what would show it biting.
NDefines.NAI.UPGRADE_PERCENTAGE_OF_FORCES = 0.2										-- How big part of the army that should be considered for upgrading

NDefines.NAI.UPGRADES_DEFICIT_LIMIT_DAYS = 90 	                    				-- Ai will avoid upgrading units in the field to new templates if it takes longer than this to fullfill their equipment need

-- [ger-armor-training] Wartime deployed-army manpower buffer (vanilla 0.20) paired with
-- MIN_MANPOWER_TO_BUILD_UNITS (vanilla 0.70), engine 1.20.2.1 FUN_14139a1d0 -> training 1413aba30
-- & field upgrades 1413af780 (naval refit 1413a9020 also reads it with inverted war polarity, so
-- peacetime) and FUN_141397080:544-638 (average manpower fill across deployed + training lines).
-- Owner experiment 2026-12-20: set deployed buffer to 0.0 so brief free-manpower dips (e.g.
-- annexation garrisons before a Reichskommissariat spawns) never cross the hardcoded -2*avg_div
-- cancellation threshold in 1413aba30, and rely on MIN_MANPOWER_TO_BUILD_UNITS = 0.9 to halt new
-- training (and drop <25%-filled lines while sparing manpower-full lines) once army fill drops
-- below 90%. Registered as advisory against constant:wa_ai_law.pool.army_share = 0.10 in
-- constants_registry.json; MAX_AVAILABLE_MANPOWER_RATIO_TO_BUFFER_WARTIME = 0.40 and
-- MIN_FIELD_TO_TRAINING_MANPOWER_RATIO = 0.15 stay active.
-- How to tell it bit: (1) premature all_adults_serve (-50% IC) / scraping_the_barrel (-75% IC)
-- escalation and economic fatigue; (2) front-line manpower troughs during 1-2 mo mobilization ramp
-- or under law locks (queue >= 250k, scraping_the_barrel cap, date/focus locks); (3) recruitment
-- freeze / <25% line cancellation on 85-89% combat fill or small armies opening >10% new lines;
-- (4) WA_TEST_armor_budget convert: stalls under UPGRADES_DEFICIT_LIMIT_DAYS = 90.
NDefines.NAI.DEPLOYED_UNIT_MANPOWER_RATIO_TO_BUFFER_WARTIME = 0.0					-- deployment will try to buffer a ratio of deployed manpower (for reinforcements) during war time
NDefines.NAI.MIN_MANPOWER_TO_BUILD_UNITS = 0.9										-- Cancel unit production if below this to get resources out to units in the field
NDefines.NAI.MAX_AVAILABLE_MANPOWER_RATIO_TO_BUFFER_WARTIME = 0.4					-- deployment will try to buffer a ratio of manpower (for reinforcements) during war time
NDefines.NAI.MAX_AVAILABLE_MANPOWER_RATIO_TO_BUFFER_PEACETIME = 0.01				-- deployment will try to buffer a ratio of manpower (for reinforcements) during peace time

NDefines.NAI.DESPERATE_AI_MIN_UNIT_ASSIGN_TO_ESCAPE = 1								-- AI will assign at least this amount of units to break from desperate situations

NDefines.NAI.DESPERATE_AI_WEAK_UNIT_STR_LIMIT = 0.99								-- ai will increase number of units assigned to break from desperate situations when units are start falling lower than this str limit
--NDefines.NAI.DESPERATE_AI_MIN_ORG_BEFORE_ATTACK = 0.9								-- ai will wait for this much org to attack an enemy prov in desperate situations
--NDefines.NAI.DESPERATE_AI_MIN_ORG_BEFORE_MOVE = 0.25								-- ai will wait for this much org to move in desperate situations
--NDefines.NAI.DESPERATE_ATTACK_WITHOUT_ORG_WHEN_NO_ORG_GAIN = 1000					-- if ai can't regain enough org to attack in this many hours, it will go truly desperate and attack anyway (still has to wait for move org)

NDefines.NAI.TRADEABLE_FACTORIES_FRACTION = 1.0	 									-- Will at most trade away this fraction of factories.

NDefines.NAI.SEA_PATH_LENGTH_SCORE_BASE = -0           								-- scoring reduction from naval paths for AI when picking trade partners

NDefines.NAI.PRODUCTION_EQUIPMENT_SURPLUS_FACTOR = 0.3								-- Base value for how much of currently used equipment the AI will at least strive to have in stock
NDefines.NAI.PRODUCTION_LINE_SWITCH_SURPLUS_NEEDED_MODIFIER = 0
NDefines.NAI.PRODUCTION_CARRIER_PLANE_BUFFER_RATIO = 1.5							-- in additional to total deck size of carriers, we want at least this ratio to buffer it
NDefines.NAI.PRODUCTION_CARRIER_PLANE_PRODUCTION_BOOST_TO_BUFFER = 2.0 				-- production of carrier planes will go up by this ratio if we lack buffers

NDefines.NAI.MAX_SUPPLY_DIVISOR = 0.75												-- To make sure the AI does not overdeploy divisions. Higher number means more supply per unit.
NDefines.NAI.FRONT_UNITS_CAP_FACTOR = 15.0											-- A factor applied to total front size and supply use. Primarily effects small fronts

NDefines.NAI.RESEARCH_BONUS_FACTOR = 4.0
NDefines.NAI.MAX_AHEAD_RESEARCH_PENALTY = 2	            							-- max ahead of tiem penalty ai will pick ever
NDefines.NAI.RESEARCH_AHEAD_OF_TIME_FACTOR = 10.0									-- To which extent AI should care about ahead of time penalties to research

NDefines.NAI.MINIMUM_GOOD_TRADE_RATIO_PER_CIV = 0.5   								-- for each civ factory we have mul with this we are allowed to trade under % of resource on a trade
--NDefines.NAI.EXPORT_RESOURCE_TRADE_NEED_IMPORTANCE = 1.0							-- how important is each lost resource to overexport for trade law selection
NDefines.NAI.RESOURCE_WANT_PER_MISSING_BALANCE = 15.0								-- negative balance increases the desire on a resource
NDefines.NAI.RESOURCE_WANT_PER_CONSUMED = 1.0										-- if resource is being used in production, increase the desire

NDefines.NAI.DIPLOMACY_SEND_MAX_FACTION = 0.75										-- Country should not send away more units than this as expeditionaries
NDefines.NAI.NUM_DAYS_TO_PULL_EXPEDITIONARIES_BACK = 3000 --We don't want AI to shuffle
NDefines.NAI.CASUALTY_RATIO_TO_PULL_EXPEDITIONARIES_BACK = 0.9  --We don't want AI to shuffle
NDefines.NAI.CASUALTY_RATIO_TO_NOT_SEND_EXPEDITIONARIES = 0.9	--We don't want AI to shuffle
NDefines.NAI.DIPLOMACY_IMPROVE_RELATION_COST_FACTOR = 1000.0						-- Desire to boost relations subtracts the cost multiplied by this

NDefines.NAI.GIVE_STATE_CONTROL_MIN_CONTROLLED = 0									-- AI needs to control more than this number of states before considering giving any away
NDefines.NAI.GIVE_STATE_CONTROL_MIN_CONTROL_DIFF = 1								-- The difference in number of controlled states compared to war participation needs to be bigger than this for the AI to consider giving a state to a country

--------------------------------------------------------------------------------------------------------------
-- DESIGNS
--------------------------------------------------------------------------------------------------------------

NDefines.NAI.DEFAULT_MODULE_VARIANT_CREATION_XP_CUTOFF_LAND = 50 --50	-- Army XP needed before attempting to create a variant of a type that uses the tank designer (the tank designer DLC feature must be active).
NDefines.NAI.DEFAULT_MODULE_VARIANT_CREATION_XP_CUTOFF_NAVY = 25 --50	-- Same as above but for the ship designer.
NDefines.NAI.DEFAULT_MODULE_VARIANT_CREATION_XP_CUTOFF_AIR = 25 --25	-- Same as above but for the ship designer.

-- NDefines.NAI.DEFAULT_LEGACY_VARIANT_CREATION_XP_CUTOFF_LAND = 400 --10	-- Army XP needed before attempting to create a variant of a type that uses the legacy upgrades system. ai_strategy supports land_xp_spend_priority upgrade_xp_cutoff. If none is set this define is used instead.
-- NDefines.NAI.DEFAULT_LEGACY_VARIANT_CREATION_XP_CUTOFF_NAVY = 400 --25	-- Same as above but for navy XP and navy_xp_spend_priority.
-- NDefines.NAI.DEFAULT_LEGACY_VARIANT_CREATION_XP_CUTOFF_AIR  = 400 --25	-- Same as above but for air XP and air_xp_spend_priority.

NDefines.NAI.VARIANT_CREATION_XP_RESERVE_LAND = 25 --50					-- If the AI lacks army XP to create a variant it will reserve this much XP for variant creation so that it will eventually be able to create a variant.
NDefines.NAI.VARIANT_CREATION_XP_RESERVE_NAVY = 50 --50					-- Same as above but for navy XP.
NDefines.NAI.VARIANT_CREATION_XP_RESERVE_AIR = 50 --50					-- Same as above but for air XP.

-- The AI uses the below values when selecting which design to make among the types that use the tank designer
-- (the tank designer DLC feature must be active). For each role, the highest priority AI design that can be
-- created, if any, is assigned a weight. Any design with a weight of zero or a weight that falls below the
-- cutoff is dropped. A random design is then picked from the remaining.
-- Weight is calculated as AlternativeFactor * DemandFactor.
-- An "alternative" is a producible design of the same archetype (each specialized type is its own archetype).

NDefines.NAI.LAND_DESIGN_ALTERNATIVE_ABSENT = 10 --30000
NDefines.NAI.LAND_DESIGN_ALTERNATIVE_OF_LESSER_TECH = 1 --10000
NDefines.NAI.LAND_DESIGN_ALTERNATIVE_OF_EQUAL_TECH = 1 --100
NDefines.NAI.LAND_DESIGN_ALTERNATIVE_OF_GREATER_TECH = 1 --1

-- If a template may be reinforced with the archetype it's considered to be "demanded". If multiple conditions
-- are met, e.g. it's both in the field and in training, the largest value is used.

NDefines.NAI.LAND_DESIGN_DEMAND_FIELD_DIVISION = 5000
NDefines.NAI.LAND_DESIGN_DEMAND_TRAINING_DIVISION = 50
NDefines.NAI.LAND_DESIGN_DEMAND_GARRISON_DIVISION = 10
NDefines.NAI.LAND_DESIGN_DEMAND_UNUSED_TEMPLATE = 10 --1
NDefines.NAI.LAND_DESIGN_DEMAND_ABSENT = 10 --0

-- If a design with a weight when divided by the largest weight falls below this value it's excluded from the
-- selection. Valid values are in the range [0, 1] inclusive.

NDefines.NAI.LAND_DESIGN_CUTOFF_AS_PERCENTAGE_OF_MAX = 0.01 --0.25

-- The AI "desires" to spend XP on doctrines, templates, and equipment.
-- The desire is built up over time and when XP is available it spends it on the action that has the highest accumulated desire. After spending XP the desire is reset, in effect balancing the desires.
-- Below is the daily desire gain for each action.

NDefines.NAI.DESIRE_USE_XP_TO_UNLOCK_LAND_DOCTRINE = 0.1    -- How quickly is desire to unlock land doctrines accumulated?
NDefines.NAI.DESIRE_USE_XP_TO_UNLOCK_NAVAL_DOCTRINE = 0.1   -- How quickly is desire to unlock naval doctrines accumulated?
NDefines.NAI.DESIRE_USE_XP_TO_UNLOCK_AIR_DOCTRINE = 0.1     -- How quickly is desire to unlock air doctrines accumulated?

--EAI: make sure land template desire is always at the top, if the doctrine desire is high but the mod blocks it, AI wont create templates
NDefines.NAI.DESIRE_USE_XP_TO_UPDATE_LAND_TEMPLATE = 100.0 --2.0    -- How quickly is desire to update/create templates accumulated?
NDefines.NAI.DESIRE_USE_XP_TO_UPGRADE_LAND_EQUIPMENT = 0.1  -- How quickly is desire to update/create land equipment variants accumulated?

NDefines.NAI.DESIRE_USE_XP_TO_UPGRADE_NAVAL_EQUIPMENT = 100.0 -- How quickly is desire to update/create naval equipment variants accumulated?
NDefines.NAI.DESIRE_USE_XP_TO_UPGRADE_AIR_EQUIPMENT = 100.0   -- How quickly is desire to update/create air equipment variants accumulated?

NDefines.NAI.DESIRE_USE_XP_TO_UNLOCK_ARMY_SPIRIT = 10    -- How quickly is desire to unlock army spirits accumulated?
NDefines.NAI.DESIRE_USE_XP_TO_UNLOCK_NAVY_SPIRIT = 10   -- How quickly is desire to unlock naval spirits accumulated?
NDefines.NAI.DESIRE_USE_XP_TO_UNLOCK_AIR_SPIRIT = 10     -- How quickly is desire to unlock air spirits accumulated?

NDefines.NAI.DAYS_BETWEEN_CHECK_BEST_DOCTRINE = 7       -- Recalculate desired best doctrine to unlock with this many days inbetween.
-- [modern-switch-amorce] Owner ruling 2026-09-20: 14, not the vanilla 7. Halves how often the AI
-- re-picks the best template for a role, so a template about to change (an era conversion, the
-- modern chassis switch) is re-decided twice a month instead of four times. Mod-wide, not
-- armour-only. UPGRADE_DIVISION_RELUCTANCE above is already 14, so the two cadences now agree.
NDefines.NAI.DAYS_BETWEEN_CHECK_BEST_TEMPLATE = 14      -- Recalculate desired best template to upgrade with this many days inbetween.
-- Keep the 1-slot editor active so AI_BATTALION_BUILD_ORDER stays read: in 1.20.2.0, DIRECT_MATCH = true
-- bypasses AI_BATTALION_BUILD_ORDER, stacks 5-deep columns (MIN_DIVISION_BRIGADE_HEIGHT = 5) and never opens
-- a new column in its rebalancer, leaving infantry templates short of regimental-support columns.
NDefines.NAI.DIVISION_TEMPLATE_DIRECT_MATCH = false     -- If true, AI builds the scripted target template in one step. If false, AI changes one subunit at a time (old system).
NDefines.NAI.DAYS_BETWEEN_CHECK_BEST_EQUIPMENT = 7      -- Recalculate desired best equipment to upgrade with this many days inbetween.

NDefines.NAI.GARRISON_TEMPLATE_SCORE_IC_FACTOR = 1.0 -- ai uses these defines while calculating garrison template score of a template.
NDefines.NAI.GARRISON_TEMPLATE_SCORE_MANPOWER_FACTOR = 0.05 -- formula is (template_ic * ic_factor + template_manpower * manpower_factor ) / template_supression (lower is better)

NDefines.NAI.XP_RATIO_REQUIRED_TO_RESEARCH_WITH_XP = 1.0							-- AI will at least need this amount of xp compared to cost of a tech to reserch it with XP

NDefines.NAI.MAX_THREAT_FOR_FIRST_YEAR_CIVILIAN_MODE = 40							-- above this threshold, ai will leave first year civilian factory mode which bumps it civilian factory scores while building

NDefines.NAI.CONSTRUCTION_PRIO_INFRASTRUCTURE = 1.00                                -- base prio for infrastructure in the construction queue
NDefines.NAI.CONSTRUCTION_PRIO_CIV_FACTORY = 1.00                                  	-- base prio for civilian factories in the construction queue
NDefines.NAI.CONSTRUCTION_PRIO_MIL_FACTORY = 1.00                                   -- base prio for military factories in the construction queue
NDefines.NAI.CONSTRUCTION_PRIO_RAILWAY = 1.00                                       -- base prio for railways in the construction queue
NDefines.NAI.CONSTRUCTION_PRIO_RAILWAY_GUN_REPAIR = 15.00                           -- base prio for railway gun repairs in the construction queue
NDefines.NAI.CONSTRUCTION_PRIO_UNSPECIFIED = 1.00                                   -- base prio for unspecified buildings (none of the categories above) in the construction queue
NDefines.NAI.CONSTRUCTION_PRIO_FACTOR_OCCUPIED_TERRITORY = 0.50                     -- factor prio with this if occupied territory
NDefines.NAI.CONSTRUCTION_PRIO_FACTOR_OWNED_NONCORE = 0.50                          -- factor prio with this if owned non-core territory
NDefines.NAI.CONSTRUCTION_PRIO_FACTOR_OWNED_CORE = 2.00                             -- factor prio with this if owned core territory
NDefines.NAI.CONSTRUCTION_PRIO_FACTOR_REPAIRING = 0.30                              -- factor prio with this if building is being repaired

NDefines.NAI.MIN_FACTORIES_TO_WANT_TO_IMPORT = {  -- minimum number of civilian factories the AI must have to consider importing a resource - per strategic resource. Default 0, array -should- be updated with new resources, or if the order changes.
	0, -- oil
	0, -- aluminium
	0, -- rubber
	0, -- tungsten
	0, -- steel
	0, -- chromium
	0, -- coal
	0, -- bauxite
	0, -- iron
}


--	NDefines_Graphics.NGraphics.

NDefines_Graphics.NGraphics.DRAW_FOW_CUTOFF = 0
NDefines_Graphics.NGraphics.DRAW_FOW_FADE_LENGTH = 0

--	NIndustrialOrganisation -----

NDefines.NIndustrialOrganisation.ASSIGN_DESIGN_TEAM_PP_COST_PER_DAY = 0.04				-- Cost in Political Power daily generation when one MIO is assigned to a research slot
NDefines.NIndustrialOrganisation.ASSIGN_INDUSTRIAL_MANUFACTURER_PP_COST_PER_DAY = 0.0 	-- Cost in Political Power daily generation when one MIO is assigned to a production line
NDefines.NIndustrialOrganisation.FUNDS_FOR_SIZE_UP = 200								-- Funds needed for a MIO to increment its size and get points to unlock traits
NDefines.NIndustrialOrganisation.FUNDS_FOR_SIZE_UP_LEVEL_FACTOR = 50 					-- How much each level mutliplies the funds for size up
NDefines.NIndustrialOrganisation.FUNDS_FOR_SIZE_UP_LEVEL_POW = 2.0 						-- the power we apply to the mio size when calculating funds to level up.
NDefines.NIndustrialOrganisation.DESIGN_TEAM_CHANGE_XP_COST = 2							-- Flat cost added to the XP cost of a new equipment design
NDefines.NIndustrialOrganisation.FUNDS_FOR_RESEARCH_COMPLETION_PER_RESEARCH_COST = 50  	-- Funds added to MIO when the Design Team has completed a research, multiplied by research_cost in technology template
NDefines.NIndustrialOrganisation.FUNDS_FOR_CREATING_EQUIPMENT_VARIANT = 1				-- Funds added to MIO when a new variant is created with the Design Team assigned to it
NDefines.NIndustrialOrganisation.MAX_FUNDS_FROM_MANUFACTURER_PER_DAY = 12000			-- Max funds generated per manufacturer per day. Set to 0 for no Maximum.
NDefines.NIndustrialOrganisation.FUNDS_FROM_MANUFACTURER_PER_IC_PER_DAY = 0.2			-- Funds added to MIO when a manufacturer is attached to a production line. Added every day proportional to IC produced.
-- NDefines.NIndustrialOrganisation.ENABLE_TASK_CAPACITY = true							-- Enable limited task capacity for MIOs
-- NDefines.NIndustrialOrganisation.DEFAULT_INITIAL_TASK_CAPACITY = 2					-- Default start task capacity for each MIO (may be overriden in DB)
NDefines.NIndustrialOrganisation.DEFAULT_INITIAL_POLICY_ATTACH_COST = 50				-- Default start attach cost in PP for policies
NDefines.NIndustrialOrganisation.DEFAULT_INITIAL_ATTACH_POLICY_COOLDOWN = 182			-- Default start cooldown in days after attaching a policy

--- NRaids ---
NDefines.NRaids.BASE_DAYS_TO_PREPARE = 90
NDefines.NRaids.RAID_LOW_RISK_SETTING_DISASTER_MODIFIER = 0.05							-- How much the disaster risk is modified when the dial is set to "low"
NDefines.NRaids.RAID_DEFAULT_TARGET_COOLDOWN_DAYS = 180									-- The default cooldown (in days) for raiding the same target, can be overriden for specific raid types through script
NDefines.NRaids.RAID_OUTCOME_REPORT_DAYS_TO_LIVE = 60									-- How many days after a raid has ended will the raid outcome report be visible on the map before being automatically dismissed
NDefines.NRaids.MAX_TARGETS_TO_UPDATE_PER_FRAME = 50									-- PERFORMANCE (FRAME) : max raid targets to evaluate per frame (affects raid map icon refresh rate)
NDefines.NRaids.NUCLEAR_BOMB_PRODUCTION_SCALE = 124										-- +1 nuclear_production gives 1 atomic bomb per 121 days (4 reactors = 1 bomb per month)
NDefines.NRaids.THERMONUCLEAR_BOMB_PRODUCTION_SCALE = 124								-- +1 nuclear_production gives 1 atomic bomb per 121 days (4 reactors = 1 bomb per month)

--- NFactions ---
NDefines.NFactions.AI_MIN_POWER_PROJECTION_SCORE = 0									-- Min AI score for Power Projection
NDefines.NFactions.AI_MAX_POWER_PROJECTION_SCORE = 0									-- Max AI score for Power Projection

--- NDoctrines ---
NDefines.NDoctrines.BASE_MASTERY_GAIN_TARGET_MANPOWER = 500000.0           				-- Beyond this amount of manpower contributing to mastery, mastery gain will start having diminishing returns (see doctrines documentation)
NDefines.NDoctrines.TRAINING_MASTERY_GAIN_FACTOR = 0.03									-- How much training contributes to doctrine mastery relative to combat/missions
NDefines.NDoctrines.MASTERY_BANK_MAX = 0                               					-- The maximum amount of mastery that can be banked
NDefines.NDoctrines.MILITARY_ATTACHE_MASTERY_TRANSFER_FACTOR = 0.1         				-- For each mastery track, military attaches will add this fraction of their visiting country's mastery gain (from units only) in that track
NDefines.NDoctrines.NAVAL_MISSION_MASTERY_GAIN_FACTORS = {  -- Mastery gain from naval missions is reduced, just like training
	0.0, -- HOLD
	0.04, -- PATROL
	0.04, -- STRIKE FORCE
	0.04, -- CONVOY RAIDING
	0.04, -- CONVOY ESCORT
	0.02, -- MINES PLANTING
	0.02, -- MINES SWEEPING
	0.0, -- TRAIN # NOT USED - handled by TRAINING_MASTERY_GAIN_FACTOR
	0.0, -- RESERVE_FLEET
	0.0, -- NAVAL_INVASION_SUPPORT
}
