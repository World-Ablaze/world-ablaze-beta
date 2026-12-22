# WA AI Division Templates

## Scope

This guide documents how to add or change AI division designs in World Ablaze while keeping research, production, and army-composition behavior aligned.

The division template system is not only the files under `common/ai_templates/`. A complete template change usually touches four layers:

- Country classification and doctrine intent in `common/scripted_triggers/WA_AI_CONFIG.txt`.
- Template selection and unlock checks in `common/scripted_triggers/WA_AI_TEMPLATES_triggers.txt` and `common/scripted_effects/WA_AI_TEMPLATES_effects.txt`.
- AI division designs in `common/ai_templates/WA_AI_TEMPLATES_*.txt`.
- Research, production, and army composition triggers in `common/scripted_triggers/WA_AI_RESEARCH_*.txt`, `common/scripted_triggers/WA_AI_PRODUCTION_*.txt`, and matching `common/ai_strategy/WA_AI_PRODUCTION_DEFAULT_*.txt` files.

## System Flow

The current flow is:

1. `common/on_actions/WA_AI_startup_on_actions.txt` calls `WA_AI_TEMPLATES_calculate_templates` for every AI country on startup.
2. `common/on_actions/WA_AI_misc_on_actions.txt` calls `WA_AI_TEMPLATES_calculate_templates` monthly for every AI country.
3. `WA_AI_TEMPLATES_calculate_templates` gates default template use through `WA_AI_CONFIG_DIVISIONS_use_default_templates`.
4. `WA_AI_TEMPLATES_calculate_all_templates` calls one calculator per template family.
5. Each calculator sets `_template_type_code` and `_template_value`, then calls `WA_AI_TEMPLATES_update_target_template`.
6. `WA_AI_TEMPLATES_update_target_template` writes country flags such as `WA_INFANTRY_TEMPLATE`, `WA_MEDIUM_ARMOR_TEMPLATE`, or `WA_SUPPRESSION_TEMPLATE` with a numeric value.
7. `common/ai_templates/WA_AI_TEMPLATES_*.txt` enables the matching design through `has_country_flag = { flag = WA_<TYPE>_TEMPLATE value = <VALUE> }`.
8. Research triggers decide which technologies the AI wants before unlocks exist.
9. Template triggers decide whether a template can be selected after unlocks exist.
10. Production triggers and `role_ratio` strategies decide whether the AI builds enough equipment and enough divisions for the selected roles.

### Italian infantry design admission

`[italian-infantry-focuses]` requires AI Italy to complete both Infantry Modernization
and Artillery Modernization before its infantry target is selected, including after the
normal wartime or 1941 admission deadline. Marines and suppression retain their existing
admission. This strict focus requirement also applies if Italy changes focus trees; an
unavailable focus leaves infantry designs blocked. Existing saves are not migrated.

### Italian light infantry retirement

`[italian-light-infantry-retirement]` is an Italy-AI-only monthly cleanup from the first
1940 pulse (`date > 1939.12.31`). It removes `Divisione Coloniale` and all 26
`Light Infantry template A`–`Z` designs together with their divisions, using
`disband = yes` to return manpower and equipment. It runs after the monthly
infantry-template calculation and repeats so a later lettered design is removed.
The mixed `Divisione Ascari Libica` is outside this named set. The decision is
`WA_AI_TEMPLATES_should_retire_italian_light_infantry`; the effect is in
`WA_AI_TEMPLATES_italian_light_infantry.txt`. `has_template` cannot guard the
deletions: it misses decommissioned designs that still have fielded divisions.
The `wa_test_tmpl.5` console harness checks the gate, light-infantry division
count and repeat call; campaign saves must confirm the named division IDs are gone.

Do not skip the research or production layers. A template that selects equipment the AI does not research or produce will appear valid in script but fail in-game.

## Source Of Truth

| Concern | File | Rule |
| --- | --- | --- |
| Country archetypes and tag lists | `common/scripted_triggers/WA_AI_CONFIG.txt` | Put generic country classification here, not in template, research, or production files. ITS THE ONLY PLACE WHERE COUNTRY TAGS ARE ALLOWED !!! |
| Template selection conditions | `common/scripted_triggers/WA_AI_TEMPLATES_triggers.txt` | Use `WA_AI_TEMPLATES_use_*` for desired roles and `WA_AI_TEMPLATES_has_*_unlocked` for researched equipment checks. |
| Template value calculation | `common/scripted_effects/WA_AI_TEMPLATES_effects.txt` | Map country state to one active numeric template value per template family. |
| Template definitions | `common/ai_templates/WA_AI_TEMPLATES_*.txt` | Add the actual AI design under the correct role file. |
| Research demand | `common/scripted_triggers/WA_AI_RESEARCH_*.txt` | Use `WA_AI_RESEARCH_needs_*` triggers based on strategic desire, not unlock state. |
| Technology `ai_will_do` | `common/technologies/*.txt` and `tools/migrations/ai_will_do/ai_will_do_replacer_all.py` | Preserve generated `ai_will_do` conventions and use dry-run tooling before applying generated changes. |
| Equipment production demand | `common/scripted_triggers/WA_AI_PRODUCTION_ground.txt` and `common/scripted_triggers/WA_AI_PRODUCTION_tanks.txt` | Use production triggers as one-line gates for `ai_strategy` files. |
| Army composition | `common/scripted_triggers/WA_AI_PRODUCTION_army_composition.txt` and `common/ai_strategy/WA_AI_PRODUCTION_DEFAULT_army_composition.txt` | Keep `role_ratio` changes additive and balanced against infantry. |

## Template Value Ranges

Keep numeric values inside the existing family ranges. The value is stored on the country flag and matched by `enable` blocks in `common/ai_templates/`.

The three armour ranges above are GENERATED, not chosen here: they are `families.<f>.code_range` in
`tools/armor_templates_registry.json`, and `python tools/check_constants.py` holds this table equal
to it (group `templates_armor_code_ranges`). Two facts the old table got wrong and that a reader
re-pointing a harness must not inherit: **modern armour has no flag of its own** - it writes into
`WA_MEDIUM_ARMOR_TEMPLATE` under type code 5, because it is the same ROLE with a different hull, and
`WA_MODERN_ARMOR_TEMPLATE` occurs in no file in this mod - and a value inside a range is only
meaningful against the manifest (`tools/generated/armor_templates_manifest.json`), never by
arithmetic on the range, because the code is a mixed-radix digit string that changes shape whenever
an axis is added.

| Family | Value Range | Flag | Type Code |
| --- | ---: | --- | ---: |
| Infantry | `1000-1999` | `WA_INFANTRY_TEMPLATE` | `1` |
| Mountaineers | `2000-2999` | `WA_MOUNTAINEERS_TEMPLATE` | `11` |
| Motorized | `3000-3999` | `WA_MOTORIZED_TEMPLATE` | `2` |
| Mechanized | `4000-4999` | `WA_MECHANIZED_TEMPLATE` | `3` |
| Light Armor | `5000-5999` | `WA_LIGHT_ARMOR_TEMPLATE` | `4` |
| Medium Armor | `20000-23999` | `WA_MEDIUM_ARMOR_TEMPLATE` | `5` |
| Modern Armor | `24000-27999` | `WA_MEDIUM_ARMOR_TEMPLATE` | `5` |
| Heavy Armor | `28000-28999` | `WA_HEAVY_ARMOR_TEMPLATE` | `6` |
| Light Support Armor | `15000-15999` | `WA_LIGHT_SUPPORT_ARMOR_TEMPLATE` | `14` |
| Marines | `10000-10999` | `WA_MARINES_TEMPLATE` | `9` |
| Airborne | `11000-11999` | `WA_AIRBORNE_TEMPLATE` | `10` |
| Rangers | `13000-13999` | `WA_RANGERS_TEMPLATE` | `12` |
| Suppression | `14000-14999` | `WA_SUPPRESSION_TEMPLATE` | `13` |

### Heavy AA in the anti-tank role [heavy-aa-at-company]

**MEASURED** In `tools/armor_templates_registry.json`, medium codes 22352–22783
select 324 distinct `HAAT` designs. Some factory bands share a design. Each retains
the three medium infantry support battalions and its AA company. Only the divisional
infantry support tank company changes. The new company needs 24 heavy AA guns and
24 trucks in place of six infantry support tanks (`land_anti-air.txt`,
`armor_infantry_support.txt`).

**MEASURED** `WA_AI_CONFIG_TEMPLATES_use_heavy_aa_at_on_german_tree` controls the
policy. `WA_AI_TEMPLATES_can_use_heavy_aa_at` checks German armour tree membership
(including adoption), motorization and heavy AA. The generated calculator requires
mechanized infantry, the medium infantry support variant, and towed anti-tank,
mechanized anti-tank or light tank destroyer support. The ordinary medium designs
remain available when any requirement fails.

**DERIVED** From the separate medium and modern branches in
`WA_AI_TEMPLATES_ARMOR_generated.txt`, the modern switch bypasses this choice.
When the modern design calls for the infantry support tank company again, check
that its six vehicles are available. Use `event wa_test_tmpl.1 GER` to check
eligibility, then compare the saved target code and deployed divisions separately.

`WA_AI_CONFIG_DIVISIONS_use_infantry_without_at` selects line infantry target `1007`
(11 heavy infantry, four artillery, three regimental pack artillery and the divisional support
of `1004`). The config currently applies to Japan from startup through 1939, including during
army spirit setup. On expiry the calculator resumes normal infantry selection. If ordinary
infantry design is still closed, it clears the expired target.

Japan's SNLF target (`10006`) takes priority over every other marine design when
`WA_AI_CONFIG_should_use_snlf` and normal marine eligibility both hold. It uses the division
creator's nine heavy infantry, three pack artillery and two anti-tank line battalions, with one
SNLF battalion in divisional support. Japan starts with Pre-Assault Bombardment, which reduces
each line pack artillery battalion from three width to two, bringing the design from 33 to 30.

The garrison family (`9000-9999`, type code `8`) was removed on 2026-08-19 together with the
`role = garrison` entry, its `role_ratio` share and its flag. Both range and code are free.
See the header of `common/ai_templates/WA_AI_TEMPLATES_garrison.txt` before reusing either.

Light-armor conversion values ([armor-class-handoff]): inside the `51xx` band, `5109-5116` and
`5121-5122` are the light→medium transition rungs; `5117-5120` ([light-td-coverage]) and
`5123-5124` ([light-spaa-coverage]) are PURE-LIGHT reduced-variant rungs that carry no
conversion and own no MIS twin. `5213-5222` (= `51xx + 100`) are the transition MIS twins, selected by the light
calculator when `WA_AI_TEMPLATES_is_medium_mis_family` holds — i.e. the medium role targets the
6/3/6 inf-support family (`6105-6110`). A twin's `replace_with` points at
`..._LIGHT_MEDIUM_ARMOR_30_MEC_FINAL_MIS` (composition = medium `6105`) instead of the pure 9+6
FINAL, and the pure MEC FINAL carries an era-chain hop onto the MIS FINAL for divisions already
parked on it, so the conversion ends on the composition the medium role actually targets.
Because the light calculator reads `WA_MEDIUM_ARMOR_TEMPLATE`, the medium calculator runs
BEFORE the light one in `WA_AI_TEMPLATES_calculate_all_templates` — keep that ordering.

Suppression ([suppression-templates], 2026-08-27): `WA_AI_TEMPLATES_use_suppression_templates` is no
longer `always = yes` - it needs a war or controlled non-core ground, so neutral minors stop
spending army XP designing an occupation-garrison template. The role's XP draw weight dropped
1000 -> 50 (it drew as often as all of infantry for a role no `role_ratio` requests - the dead
`build_army_cavalry` pair was deleted the same day), and all three suppression templates carry
`reinforce_prio = 0` like vanilla `suppression_generic`, so they are not reinforced as line
infantry. State-garrison template CHOICE remains the engine's cost/suppression scoring
(`GARRISON_TEMPLATE_SCORE_*` defines), unchanged.

[regimental-scout-cars] The small target (14000) has four cavalry. Above 300 army XP or with
the named war-start template, the AI targets 25 cavalry and horse military police (14001).
With military police technology, a researched scout car and no treaty or scout car production ban,
the AI targets 14002 even with no spare cars,
adding one scout car company per regiment. Full targets survive XP loss and 14002 survives
stock depletion. The war-start creator still supplies the base cavalry template.

Airborne and rangers currently have reserved type codes in `common/scripted_localisation/WA_AI_templates_scripted_loc.txt`, but no active calculator or `common/ai_templates/WA_AI_TEMPLATES_<family>.txt` file in the current system. Treat them as new families if implementing them.

When adding a new value, first search the matching `WA_AI_TEMPLATES_<family>.txt` file and the calculator in `WA_AI_TEMPLATES_effects.txt` to avoid collisions.

## Naming Conventions

Use the existing AI template naming pattern:

```txt
WA_AI_TEMPLATES_GENERIC_[TEMPLATE_TYPE]_[WIDTH]_[COMPOSITION]_[MOTORIZATION]
```

Common tokens:

- Width: `20`, `30`, or another combat width already used by the family.
- Composition: `INF`, `MIX`, `MOT`, `MEC`, `MAR`, or the closest existing family token.
- Motorization: `HRS` for horse-drawn or foot support, `MOT` for motorized support.

Preserve the top-level role naming convention in `common/ai_templates/`:

- `WA_infantry_role` uses `role = infantry`.
- `WA_medium_armor_role` uses `role = medium_armor`.
- Match `role` with the role used by `role_ratio` strategies in `WA_AI_PRODUCTION_DEFAULT_army_composition.txt`.

## Add A Variant To An Existing Family

Use this workflow when the role already exists, for example adding a new medium armor template value `6004`.

1. Add the AI design under the matching role file in `common/ai_templates/WA_AI_TEMPLATES_<family>.txt`.
2. Use an `enable` block that checks the family flag and new numeric value.
3. Add selection logic in the matching calculator in `common/scripted_effects/WA_AI_TEMPLATES_effects.txt`.
4. Add or reuse a `WA_AI_TEMPLATES_use_*` trigger if the selection condition is reusable.
5. Add or reuse a `WA_AI_TEMPLATES_has_*_unlocked` trigger for any equipment that must exist before selection.
6. Make sure the AI researches the required technologies through `WA_AI_RESEARCH_needs_*` triggers and technology `ai_will_do` blocks.
7. Make sure the AI produces the required equipment through `WA_AI_PRODUCTION_build_*` triggers and matching production strategies.
8. Make sure the AI builds divisions of that role through `WA_AI_PRODUCTION_build_army_*` and `role_ratio` strategies.

Minimal template block pattern:

```txt
WA_AI_TEMPLATES_GENERIC_MEDIUM_ARMOR_30_MEC_MOT = {
	enable = { has_country_flag = { flag = WA_MEDIUM_ARMOR_TEMPLATE value = 6004 } } upgrade_prio = { base = 10 }
	reinforce_prio = 1
	custom_icon = 140
	can_upgrade_in_field = { always = yes }
	upgrade_prio = { base = 10 }
	target_template = {
		regiments = {
			medium_armor = 8
			mechanized = 7
		}
		support = {
			engineer_med_tank_battalion_divisional = 1
			maintenance_med_tank_company_divisional = 1
			recon_light_tank_company_divisional = 1
			field_hospital_mot_company_divisional = 1
			signal_mot_company_divisional = 1
			logistics_mot_company_divisional = 1
			mot_heavy_artillery_divisional = 1
			mot_anti_tank = 1
			military_police_mot_company_divisional = 1
			mot_anti_air_divisional = 1
		}
	}
}
```

Minimal calculator pattern:

```txt
WA_AI_TEMPLATES_calculate_medium_armor_template = {
	set_temp_variable = { _template_type_code = 5 }
	set_temp_variable = { _template_value = 0 }
	if = {
		limit = {
			WA_AI_TEMPLATES_use_medium_armor_templates = yes
		}
		if = {
			limit = {
				WA_AI_TEMPLATES_has_new_required_equipment_unlocked = yes
			}
			set_temp_variable = { _template_value = 6004 }
		}
		else = {
			set_temp_variable = { _template_value = 6001 }
		}
	}
	WA_AI_TEMPLATES_update_target_template = yes
}
```

Only use one final `_template_value` per family. The current system clears and rewrites one country flag value per family; it does not select multiple active variants for the same role at the same time.

## Add A New Template Family

Adding a new family is larger and should be rare. Prefer extending an existing family unless the role needs a distinct `role_ratio` and country flag.

Required changes:

1. Reserve a numeric range in the header of `WA_AI_TEMPLATES_effects.txt` and this document.
2. Add a type-code mapping to `common/scripted_localisation/WA_AI_templates_scripted_loc.txt` if the meta-effect mapping does not already support the new `WA_[TYPE]_TEMPLATE` flag.
3. Add a `WA_AI_TEMPLATES_calculate_<family>_template` effect.
4. Call it from `WA_AI_TEMPLATES_calculate_all_templates`.
5. Add blocking behavior to `WA_AI_TEMPLATES_block_all_templates` if it should be suppressed during doctrine-spirit gating.
6. Add `WA_AI_TEMPLATES_use_<family>` and any `WA_AI_TEMPLATES_has_<equipment>_unlocked` triggers.
7. Add `common/ai_templates/WA_AI_TEMPLATES_<family>.txt` with the top-level role and enabled variants.
8. Add army composition trigger and `role_ratio` strategy for the new role.
9. Add research and production triggers for all new equipment dependencies.

Do not add country tag checks directly in the new family unless the behavior is truly country-specific and belongs in a country file. Generic country groupings belong in `WA_AI_CONFIG.txt`.

## Trigger Responsibilities

### Config Triggers

`WA_AI_CONFIG_DIVISIONS_*` triggers describe country identity or strategic intent.

Use them for:

- Country archetypes, such as armor users, mechanized users, or mountain-war countries.
- Doctrine or equipment focus, such as light, medium, or heavy armor focus.
- Broad support preferences, such as line support, anti-tank, anti-air, or rocket artillery.
- System switches, such as `WA_AI_CONFIG_DIVISIONS_use_default_templates`, `WA_AI_CONFIG_uses_default_ground_production`, `WA_AI_CONFIG_uses_default_tanks_production`, and `WA_AI_CONFIG_uses_default_army_composition`.

Current division config triggers:

- `WA_AI_CONFIG_DIVISIONS_use_armored_divisions`
- `WA_AI_CONFIG_DIVISIONS_use_motorized_divisions`
- `WA_AI_CONFIG_DIVISIONS_use_mechanized_divisions`
- `WA_AI_CONFIG_DIVISIONS_use_default_templates`
- `WA_AI_CONFIG_DIVISIONS_is_expected_marshes_or_mountains`
- `WA_AI_CONFIG_DIVISIONS_use_line_support`
- `WA_AI_CONFIG_DIVISIONS_has_access_to_oil`
- `WA_AI_CONFIG_DIVISIONS_can_motorize_support`
- `WA_AI_CONFIG_DIVISIONS_focus_on_heavy_armor`
- `WA_AI_CONFIG_DIVISIONS_focus_on_medium_armor`
- `WA_AI_CONFIG_DIVISIONS_focus_on_light_armor`
- `WA_AI_CONFIG_DIVISIONS_force_mountainneers_instead_of_marines`
- `WA_AI_CONFIG_DIVISIONS_use_armored_cars`
- `WA_AI_CONFIG_DIVISIONS_use_heavy_artillery`
- `WA_AI_CONFIG_DIVISIONS_use_anti_tank_brigades`
- `WA_AI_CONFIG_DIVISIONS_use_anti_air_brigades`
- `WA_AI_CONFIG_DIVISIONS_use_rocket_artillery`
- `WA_AI_CONFIG_DIVISIONS_use_medium_tank_destroyers`
- `WA_AI_CONFIG_DIVISIONS_use_medium_self_propelled_gun`
- `WA_AI_CONFIG_DIVISIONS_use_medium_self_propelled_aa`

The `WA_AI_CONFIG_DIVISIONS_focus_on_*_armor` triggers are read by the PRODUCTION and RESEARCH
layers only (`WA_AI_PRODUCTION_tanks.txt`, `WA_AI_RESEARCH_tanks.txt`): they say which chassis a
country's doctrine pushes. The TEMPLATE layer asks a different question and has its own pair:

- `WA_AI_CONFIG_TEMPLATES_admits_medium_armor` — is the medium class admitted yet. The tag/tech
  list is an ACCELERATOR for a tech leader; its last term is
  `WA_AI_CONFIG_switch_from_light_to_medium_armor`, so past the era boundary it admits everyone
  and the list can never act as a gate. `[armor-class-handoff]`
- `WA_AI_CONFIG_TEMPLATES_focus_on_heavy_armor` — same shape for the heavy class, with no
  fallback term. Heavy is optional (a country without it keeps medium), so it cannot open a gap.
- `WA_AI_CONFIG_switch_from_light_to_medium_armor` — THE era boundary between the light and the
  medium class, and the only date in the system that says the light era is over. Both sides of
  the handoff derive from it: `WA_AI_TEMPLATES_switch_from_light_to_medium_armor` closes light,
  `WA_AI_CONFIG_TEMPLATES_admits_medium_armor` opens medium. Do not add a second light-era or
  medium-era date anywhere.
- `WA_AI_CONFIG_TEMPLATES_light_to_medium_conversion_window` — the ONE sanctioned exception to the
  rule above (`[light-medium-conversion]`, owner order 2026-09-19). It is not an era boundary: its
  only reader, `WA_AI_TEMPLATES_should_convert_light_armor_division`, also requires
  `WA_AI_TEMPLATES_switch_from_light_to_medium_armor`, so the window is a DELAY after the boundary
  and can never re-open the 1940 gap. It decides when already-FIELDED light divisions are scrapped,
  not when the light class closes. Generic path 1942.1.1; GER opens on `GER_prepare_barbarossa`.
- `WA_AI_CONFIG_TEMPLATES_tank_brigade_swap_window` — second sanctioned exception
  (`[tank-brigade-swap]`, owner order 2026-11-20, from 1940). Not an era boundary either: it opens
  the monthly trade of the stranded 1936 "Tankovaya brigada" divisions (8 light-support + 1 mot;
  their only bridge `..._20_STARTER_MIX` is keyed on flag value 15001, which the Soviet park leaves
  in 1938). Each monthly pulse, `WA_AI_TEMPLATES_swap_tank_brigades` spawns up to
  `tank_brigade_swaps_per_month` (2) EMPTY divisions on the highest-lettered "Light Support Tank
  template Z..A" (else the medium selector) and destroys one brigade per landed spawn. Ends with
  `WA_AI_TEMPLATES_light_support_park_retired` (sov_armor.981, 1942.1.1). Soviet park path only
  (gate reads `WA_AI_TEMPLATES_sov_light_support_temporary_latched`): the brigade SHAPE is unique
  there, while the generic 30_MOT / TRANSITION targets share it. A spawn that is itself
  brigade-shaped sets `WA_AI_TEMPLATES_tank_brigade_swap_shape_clash` and stops the swap. Known limit: letters are
  reused, so the highest letter can name an obsolete template (MEASURED 2026-11-20 saves: "Light
  Support Tank template I" 1939.12, "Medium Tank template P" 1941.5) — owner-accepted.

There is no `WA_AI_CONFIG_TEMPLATES_focus_on_light_armor`: it was deleted with
`[armor-class-handoff]` because the switch closes the light class a year before that trigger's
own date could ever bind, and its tag list silently excluded every minor from light templates.

### Template Use Triggers

`WA_AI_TEMPLATES_use_*` triggers decide whether a role should be selected.

Current role-selection triggers:

- `WA_AI_TEMPLATES_use_heavy_infantry`
- `WA_AI_TEMPLATES_use_suppression_templates`
- `WA_AI_TEMPLATES_use_marines`
- `WA_AI_TEMPLATES_use_mountaineers`
- `WA_AI_TEMPLATES_use_motorized_templates`
- `WA_AI_TEMPLATES_use_mechanized_templates`
- `WA_AI_TEMPLATES_use_armor_templates`
- `WA_AI_TEMPLATES_use_heavy_armor_templates`
- `WA_AI_TEMPLATES_use_medium_armor_templates`
- `WA_AI_TEMPLATES_use_light_armor_templates`
- `WA_AI_TEMPLATES_use_modern_armor`
- `WA_AI_TEMPLATES_switch_from_light_to_medium_armor` — a HANDOFF, not a cliff: it also requires
  `WA_AI_TEMPLATES_has_medium_armor_unlocked`, so the light class is never closed before the
  medium class can open. `[armor-class-handoff]`
- `WA_AI_TEMPLATES_use_light_support_armor_templates`

These triggers may call config triggers and unlock triggers. Keep them positive and reusable: `WA_AI_TEMPLATES_use_medium_armor_templates` is better than `WA_AI_TEMPLATES_do_not_use_light_armor`.

### Template Unlock Triggers

`WA_AI_TEMPLATES_has_*_unlocked` triggers check actual researched equipment availability.

Current unlock trigger groups:

- Base chassis and equipment: `WA_AI_TEMPLATES_has_light_armor_unlocked`, `WA_AI_TEMPLATES_has_medium_armor_unlocked`, `WA_AI_TEMPLATES_has_heavy_armor_unlocked`, `WA_AI_TEMPLATES_has_modern_armor_unlocked`, `WA_AI_TEMPLATES_has_mechanized_unlocked`, `WA_AI_TEMPLATES_has_amphibious_mechanized_unlocked`.
- Ground support equipment: `WA_AI_TEMPLATES_has_heavy_at_unlocked`, `WA_AI_TEMPLATES_has_heavy_aa_unlocked`.
- Mechanized variants: `WA_AI_TEMPLATES_has_mechanized_at_unlocked`, `WA_AI_TEMPLATES_has_mechanized_spaa_unlocked`.
- Tank destroyers: `WA_AI_TEMPLATES_has_light_td_unlocked`, `WA_AI_TEMPLATES_has_medium_td_unlocked`, `WA_AI_TEMPLATES_has_heavy_td_unlocked`, `WA_AI_TEMPLATES_has_modern_td_unlocked`.
- Self-propelled artillery: `WA_AI_TEMPLATES_has_light_spg_unlocked`, `WA_AI_TEMPLATES_has_medium_spg_unlocked`, `WA_AI_TEMPLATES_has_heavy_spg_unlocked`, `WA_AI_TEMPLATES_has_modern_spg_unlocked`.
- Self-propelled anti-air: `WA_AI_TEMPLATES_has_light_spaa_unlocked`, `WA_AI_TEMPLATES_has_medium_spaa_unlocked`, `WA_AI_TEMPLATES_has_modern_spaa_unlocked`.
- Doctrine-spirit gating: `WA_AI_TEMPLATES_has_any_academy_spirit`, `WA_AI_TEMPLATES_has_required_spirits`.

When a template uses a new equipment archetype, add an unlock trigger here and include every country-specific tech that unlocks that equipment. Do not gate research demand on these unlock triggers, because that creates circular logic.

### Research Triggers

`WA_AI_RESEARCH_needs_*` triggers decide whether the AI should want a technology. They are used inside technology `ai_will_do` blocks.

Important rule: research triggers must be based on strategic desire or country config, not on whether the equipment is already researched. For example, `WA_AI_RESEARCH_needs_mechanized` can use `WA_AI_CONFIG_DIVISIONS_use_mechanized_divisions`, but should not require `WA_AI_TEMPLATES_has_mechanized_unlocked`.

Land-template-relevant research triggers:

- Infantry and artillery: `WA_AI_RESEARCH_needs_infantry_weapons`, `WA_AI_RESEARCH_needs_line_artillery`, `WA_AI_RESEARCH_needs_pack_artillery`, `WA_AI_RESEARCH_needs_heavy_artillery`, `WA_AI_RESEARCH_needs_anti_tank`, `WA_AI_RESEARCH_needs_anti_air`, `WA_AI_RESEARCH_needs_rocket_artillery`, `WA_AI_RESEARCH_needs_marines`, `WA_AI_RESEARCH_needs_mountaineers`, `WA_AI_RESEARCH_needs_paratroopers`.
- Support: `WA_AI_RESEARCH_needs_support`, `WA_AI_RESEARCH_needs_engineer_company`, `WA_AI_RESEARCH_needs_recon_company`, `WA_AI_RESEARCH_needs_military_police`, `WA_AI_RESEARCH_needs_maintenance_company`, `WA_AI_RESEARCH_needs_field_hospitals`, `WA_AI_RESEARCH_needs_logistics_company`, `WA_AI_RESEARCH_needs_signal_company`, `WA_AI_RESEARCH_needs_camo`.
- Tanks and mobile: `WA_AI_RESEARCH_needs_light_armor`, `WA_AI_RESEARCH_needs_medium_armor`, `WA_AI_RESEARCH_needs_heavy_armor`, `WA_AI_RESEARCH_needs_modern_armor`, `WA_AI_RESEARCH_needs_trucks`, `WA_AI_RESEARCH_needs_mechanized`, `WA_AI_RESEARCH_needs_light_tank_destroyers`, `WA_AI_RESEARCH_needs_light_assault`, `WA_AI_RESEARCH_needs_light_infantry_support`, `WA_AI_RESEARCH_needs_light_self_propelled_guns`, `WA_AI_RESEARCH_needs_light_self_propelled_aa`, `WA_AI_RESEARCH_needs_medium_tank_destroyers`, `WA_AI_RESEARCH_needs_medium_assault`, `WA_AI_RESEARCH_needs_medium_infantry_support`, `WA_AI_RESEARCH_needs_medium_self_propelled_guns`, `WA_AI_RESEARCH_needs_medium_self_propelled_aa`, `WA_AI_RESEARCH_needs_heavy_tank_destroyers`, `WA_AI_RESEARCH_needs_heavy_assault`, `WA_AI_RESEARCH_needs_heavy_infantry_support`, `WA_AI_RESEARCH_needs_heavy_self_propelled_guns`, `WA_AI_RESEARCH_needs_heavy_self_propelled_aa`, `WA_AI_RESEARCH_needs_modern_tank_destroyers`, `WA_AI_RESEARCH_needs_modern_assault`, `WA_AI_RESEARCH_needs_modern_infantry_support`, `WA_AI_RESEARCH_needs_modern_self_propelled_guns`, `WA_AI_RESEARCH_needs_modern_self_propelled_aa`, `WA_AI_RESEARCH_needs_armored_cars`.

The monthly on-action also calls `WA_AI_RESEARCH_check_for_empty_research_slots`, which sets `WA_AI_unused_research_slots` and `WA_AI_unused_research_slots_extended`. Existing generated `ai_will_do` blocks use those flags to relax date penalties when the AI has idle slots.

### Production Triggers

Production triggers are one-line gates for `ai_strategy` files. Keep country tags and complex country group logic out of `common/ai_strategy/WA_AI_PRODUCTION_DEFAULT_*.txt`; put that logic in triggers.

Ground production triggers:

- Master: `WA_AI_PRODUCTION_ground_is_enabled`.
- Infantry: `WA_AI_PRODUCTION_build_infantry_base`, `WA_AI_PRODUCTION_build_heavy_infantry`, `WA_AI_PRODUCTION_build_infantry_stockpile_low`.
- Artillery: `WA_AI_PRODUCTION_build_artillery`, `WA_AI_PRODUCTION_build_artillery_major`.
- Anti-tank: `WA_AI_PRODUCTION_build_anti_tank`, `WA_AI_PRODUCTION_build_heavy_anti_tank`.
- Anti-air: `WA_AI_PRODUCTION_build_anti_air`, `WA_AI_PRODUCTION_build_heavy_anti_air`.
- Trucks and trains: `WA_AI_PRODUCTION_build_trucks`, the six band gates `WA_AI_PRODUCTION_should_floor_trucks_<band>` and their `should_hold_floor_trucks_<band>` partners, the three `should_floor_trucks_deep_<band>` gates ([truck-floor-ladder]), `WA_AI_PRODUCTION_build_trains`, `WA_AI_PRODUCTION_build_trains_reduce_factor`, `WA_AI_PRODUCTION_should_build_cheap_trains`, `WA_AI_PRODUCTION_should_build_armored_trains` (variant choice; the latter is also the AI-only `can_be_produced` gate of the Armored Train in `common/units/equipment/trains.txt`).

Tank and mechanized production triggers:

- Master: `WA_AI_PRODUCTION_tanks_is_enabled`.
- Light armor: `WA_AI_PRODUCTION_build_light_armor`, `WA_AI_PRODUCTION_build_medium_armor_in_replacement_of_light_armor`, `WA_AI_PRODUCTION_build_light_armor_td`, `WA_AI_PRODUCTION_build_light_armor_spg`, `WA_AI_PRODUCTION_build_light_armor_spaa`.
- Medium armor: `WA_AI_PRODUCTION_build_medium_armor`, `WA_AI_PRODUCTION_build_medium_armor_td`, `WA_AI_PRODUCTION_build_medium_armor_spg`, `WA_AI_PRODUCTION_build_medium_armor_spaa`.
- Heavy armor: `WA_AI_PRODUCTION_build_heavy_armor`, `WA_AI_PRODUCTION_build_heavy_armor_td`, `WA_AI_PRODUCTION_build_heavy_armor_spg`.
- Modern armor: `WA_AI_PRODUCTION_build_modern_armor`, `WA_AI_PRODUCTION_build_modern_armor_td`, `WA_AI_PRODUCTION_build_modern_armor_spg`, `WA_AI_PRODUCTION_build_modern_armor_spaa`.
- Class permission: `WA_AI_TEMPLATES_can_field_<light|medium|heavy|modern>_armor` (`WA_AI_TEMPLATES_triggers.txt`) is the single place a class is barred. Templates, `WA_AI_RESEARCH_plans_<class>_armor`, `WA_AI_PRODUCTION_can_maintain_<class>_tank_chassis` and the line cancels all read it.
- Line cancels: `WA_AI_PRODUCTION_should_cancel_<chassis>_line`, one per tank chassis archetype, each read by one `WA_AI_PRODUCTION_tank_line_<chassis>_CANCEL` block (-1000). Never cancel on `id = armor`: scout and combat cars share that category.
- Mechanized: `WA_AI_PRODUCTION_build_mechanized`, `WA_AI_PRODUCTION_build_mechanized_td`, `WA_AI_PRODUCTION_build_mechanized_aa`.
- Armor focus: `WA_AI_PRODUCTION_focus_on_light_armor`, `WA_AI_PRODUCTION_focus_on_medium_armor`, `WA_AI_PRODUCTION_focus_on_heavy_armor`.

Army composition triggers:

- Master: `WA_AI_PRODUCTION_army_composition_is_enabled`.
- Armor: `WA_AI_PRODUCTION_build_army_light_armor`, `WA_AI_PRODUCTION_build_army_medium_armor`, `WA_AI_PRODUCTION_build_army_heavy_armor`, `WA_AI_PRODUCTION_build_army_modern_armor`.
- Mobile: `WA_AI_PRODUCTION_build_army_motorized`, `WA_AI_PRODUCTION_build_army_mechanized`, `WA_AI_PRODUCTION_build_army_expeditionary_mechanization` (extra -30 infantry / +30 mechanized shift for `WA_AI_CONFIG_DIVISIONS_is_expeditionary_mechanized_major` countries, currently only the USA — historical games, or post-1942 with no enemy on the border — capping infantry near 30% of the ratio total).
- Special forces: `WA_AI_PRODUCTION_build_army_marines`, `WA_AI_PRODUCTION_build_army_mountaineers`.
- Support: `WA_AI_PRODUCTION_build_army_cavalry` DELETED 2026-08-27 ([suppression-templates]) - it ended in `always = no` and its role_ratio pair never armed.

In `WA_AI_PRODUCTION_DEFAULT_army_composition.txt`, keep role-ratio strategies additive. The current base is infantry `100`; each role modifier subtracts from infantry and adds the same amount to the new role.

### Mountaineers (`mountaineer-line-support`)

**MEASURED** All countries using the role read
`WA_AI_TEMPLATES_calculate_mountaineer_template` in `WA_AI_TEMPLATES_effects.txt`.
The templates in `WA_AI_TEMPLATES_mountaineers.txt` keep their regimental companies,
hospital options and divisional support. The artillery battalions use pack artillery.

| Target width | Before pre_assault_bombardment | With pre_assault_bombardment |
|---|---|---|
| 20 | 6 mountaineer, 2 artillery, 1 anti-tank | 7 mountaineer, 2 artillery, 1 anti-tank |
| 30 | 11 mountaineer, 2 artillery, 1 anti-tank | 10 mountaineer, 3 artillery, 2 anti-tank |

**DERIVED** From the line widths in `land_special_forces.txt`, `land_artillery.txt`,
`land_anti_tank.txt` and the reduction in `artillery_subdoctrines.txt`, each artillery
battalion costs three width before the doctrine and two after it. The pre-doctrine
target code is four above its counterpart. The motorized hospital mirror adds 100.
Compare the requested target with the equipped division after each change.

### Land preparation (`sov-preparation-1941`)

**MEASURED** The preparation decision in `WA_AI_COUNTRY_preparation_triggers.txt`
requires an AI with the custom build, the 1940–41 window and a major land threat.
`WA_AI_PRODUCTION_army_composition.txt` selects +20 on the desired division factor
before July 1940 and +40 from July. Both exclude the existing early Axis increase.
From October the monthly armour budget is capped at 10 points before the role split.
The historical light tank floor still applies afterwards and can lift the total above 10.
The normal calendar ladder applies when the preparation condition ends.

**DERIVED** With light, medium and heavy open in 1941, the 2/2/1 weights in
`wa_ai_production.txt` split 20 into 8/8/4 or the capped 10 into 4/4/2. If the
historical floor of 15 applies, the two totals become 27 and 21 respectively.

**ASSUMED** These settings can bring infantry demand to 250 by June 1941.
Compare the `landprep` and `expect` rows of `event wa_abg.1 SOV` with the infantry
Wanted row in `imgui show ai_division_production`. Record deployed and queued counts
separately. Changing the role split does not set a numerical minimum on that row.

### Historical Soviet park after the mission

The mission's own AI cleanup (`common/decisions/SOV_factions.txt`, `complete_effect` /
`timeout_effect`) disbands the DIVISIONS on the two cavalry templates with `delete_units` (owner
decision: dead weight; the templates themselves stay). The 18-width "Tankovaya brigada" is left
alone since 2026-09-09: its brigades keep their units and template and bridge to the 30w MIX
through STARTER_MIX under 15009. So only the
corps and its field-upgraded copies carry over. Three script sites then carry the park to its
conversion:

1. **Target liveness** - `WA_AI_TEMPLATES_COUNTRY_SOV_LIGHT_SUPPORT_ARMOR_44_TEMPORARY` enables
   on flag value 15006 alone. The calculator moves the park to 15009 only at the monthly pulse
   after the mission ends; a mission term in that enable left the role with zero enabled targets
   until then, and the `light_armor` row vanished from the AI production panel with its
   divisions (MEASURED 1938.11, owner screenshots).
2. **Wanted count** - `WA_AI_PRODUCTION_DEFAULT_historical_tank_park_hold` applies
   `build_army id = light_armor value = 30` while
   `WA_AI_PRODUCTION_should_hold_historical_tank_park` holds: historical difficulty, park
   country, mission over, park latched and not retired, no major enemy, training allowed, and
   `WA_AI_CONFIG_switch_from_light_to_medium_armor` still closed (T-34 / KV-1 not researched,
   before 1942). DERIVED from the panel: the mission's `value = 100` read as wanted 100, so 30
   reads as wanted 30. No `force_build_armies`: wanted sits above current.
3. **Budget slot** - `WA_AI_PRODUCTION_build_army_light_armor` keeps the ordinary light share
   open for the historical park while `WA_LIGHT_SUPPORT_ARMOR_TEMPLATE` is carried, the park is
   not retired and `WA_AI_CONFIG_before_global_war_begins` holds. Complementary to 1 and 2: the
   FINAL (medium / heavy) targets still live in the `light_armor` role group, so a want above
   zero funds the converted divisions until the 1942 retirement. Mission completion, fielded
   caps, major war and the light-to-medium switch do not end this slot; the no-training brake
   still zeroes the whole budget.

Owner check: full game restart, post-mission pre-T-34 AI SOV save, `event wa_abg.3 SOV` without
tagging into SOV. Expect `continues=0`, `force-500=0`, `hold-30=1`, `light-role-open=1`,
`target-live=1`, a positive light book and four verdicts at 1. `hold-30` reads the shipped gate
(like `continues` / `force-500`), it is not an independent retype; `target-live` is set
membership over the declared values, not an enable evaluation. The killing measurement is the AI
production panel: the `light_armor` row must show wanted exactly 30 - the "value 100 = wanted
100" reading was taken with `force_build_armies 300` and the role_ratio slot both live, so
"30 + share" or a normalised percent refutes the wanted-count reading and the 30 is then
recomputed, not tuned. After the T-34 or KV-1: `hold-30=0`, `light-role-open=1`. At/after 1942:
both 0. Control: competitive SOV (`hold-30=0`). A save whose mission ended on a build predating
the temporary latch never arms the hold (the latch is written only while the mission is live).

## Technology `ai_will_do` Workflow

Technology `ai_will_do` blocks are tool-managed. Before changing them manually, check whether the relevant replacer already supports the file.

Use dry-run first from `tools/`:

```powershell
python ai_will_do_replacer_all.py
python ai_will_do_replacer_all.py --type infantry
python ai_will_do_replacer_all.py --type support
python ai_will_do_replacer_all.py --type armor
```

Apply only after reviewing the dry-run output:

```powershell
python ai_will_do_replacer_all.py --type armor --apply
```

When adding a new research trigger, update the appropriate parser mapping documented in `tools/migrations/ai_will_do/REFACTORING_SUMMARY.md`:

- `tools/migrations/ai_will_do/ai_will_do_replacer_infantry.py` for infantry and special forces.
- `tools/migrations/ai_will_do/ai_will_do_replacer_support.py` for support companies.
- `tools/migrations/ai_will_do/ai_will_do_replacer_armor.py` for armor and mechanized.

Update the parser methods that apply:

- `get_archetype_mappings()` for equipment archetypes.
- `get_category_mappings()` for technology categories.
- `get_name_patterns()` for fallback name matching.

## Complete Checklist

Use this checklist for every new AI template or major template change.

1. Pick the correct existing family and numeric range.
2. Add the `target_template` block in `common/ai_templates/WA_AI_TEMPLATES_<family>.txt`.
3. Add calculator selection in `WA_AI_TEMPLATES_effects.txt`.
4. Add or reuse a positive `WA_AI_TEMPLATES_use_*` trigger.
5. Add or reuse `WA_AI_TEMPLATES_has_*_unlocked` triggers for required researched equipment.
6. Add or reuse `WA_AI_CONFIG_DIVISIONS_*` triggers for country archetypes and tag lists.
7. Add or reuse `WA_AI_RESEARCH_needs_*` triggers for every required technology family.
8. Update technology `ai_will_do` tooling mappings if a new trigger must be emitted into tech files.
9. Add or reuse `WA_AI_PRODUCTION_build_*` triggers for every required equipment type.
10. Add or reuse `equipment_variant_production_factor` or `equipment_production_min_factories_archetype` strategies in the matching `WA_AI_PRODUCTION_DEFAULT_*.txt` file.
11. Add or reuse `WA_AI_PRODUCTION_build_army_*` and `role_ratio` strategies if the role should appear in army composition.
12. Check that early-game override behavior is respected through `WA_AI_CONFIG_early_game_army_expansion_override` where appropriate.
13. Check that doctrine-spirit gating still behaves correctly for countries with T1 land doctrine.
14. Run dry-run tooling for generated `ai_will_do` changes if technologies were touched.
15. Manually inspect brace balance, flag values, role names, and equipment archetype IDs.

## Common Failure Modes

- Adding a template value in `common/ai_templates/` without setting that value in `WA_AI_TEMPLATES_effects.txt`; the design never enables.
- Selecting a template before equipment unlocks exist; the AI tries to use equipment it cannot build.
- Gating research demand on unlock triggers; the AI never researches the unlock because it first needs the unlock.
- Adding country tag checks in production or template files instead of `WA_AI_CONFIG.txt`; behavior becomes duplicated and hard to audit.
- Adding a new role without a `role_ratio`; the template exists but the AI may not build divisions for it.
- Adding equipment to a template without production strategies; the AI builds divisions but lacks equipment stockpile.
- Reformatting generated or parser-managed `ai_will_do` blocks; this creates noisy diffs and can break future generator passes.
- Forgetting that `@` constants are file-scoped in HOI4 script; redeclare constants where needed or store shared values through initialization.

## Validation

There is no cheap parser validation that catches every HOI4 script issue. Use the strongest practical validation for the files touched.

For template-only changes:

- Search for duplicate numeric values in the family file.
- Check every `enable` flag has a matching calculator value.
- Check every calculator path ends with `WA_AI_TEMPLATES_update_target_template = yes`.
- Check the role name matches the `role_ratio` strategy ID.

For research changes:

- Run the relevant `ai_will_do` replacer in dry-run mode from `tools/`.
- Review generated diffs before applying.
- Preserve nested modifiers, date modifiers, and indentation.

For production changes:

- Check each `WA_AI_PRODUCTION_build_*` trigger has a matching enabled strategy.
- Check production trigger names use the `PRODUCTION` suffix and remain one-line in strategy files.
- Check army composition remains balanced: infantry loses the same value the new role gains.

For in-game validation:

- Launch with an AI country that should use the new template.
- Confirm the expected `WA_<TYPE>_TEMPLATE` flag value appears after startup or monthly recalculation.
- Confirm required technologies are prioritized before the template unlock point.
- Confirm equipment production lines appear before the AI starts fielding the design.
