# WA AI Military System

Authoritative spec for the layer model, domain split, per-type overlap policy, and naming convention used by every `ai_strategy` block in `common/ai_strategy/WA_AI_MILITARY_*.txt`.

Read this document **before** adding or changing any military `ai_strategy` block. The companion file `WA_AI_MILITARY_TYPES_REFERENCE.md` lists every `type =` currently in use, where it lives today, and its target layer.

This is the Phase 1 contract. It describes the target shape of the system. Existing files do not yet conform on every point; migration is staged across Phases 2-6 (see end of this document). Until each phase lands, the rules below apply to **new and modified** blocks.

---

## 1. Purpose

The WA AI military system steers AI strategic-level military behaviour: front allocation and unit requests, front control modes, invasion budgets and targets, garrison weighting, theatre distribution, naval region avoidance, strike-force basing, force concentration, and country-to-country diplomatic intent flags (`conquer`, `protect`, `ignore`, `contain`, etc.). It does **not** cover production, templates, equipment design, lend-lease, or research; those are owned by other WA_AI subsystems documented in `AGENTS.md`.

All system content lives in `common/ai_strategy/WA_AI_MILITARY_*.txt` and is gated by triggers in `common/scripted_triggers/WA_AI_MILITARY_triggers.txt` and `common/scripted_triggers/WA_AI_CONFIG.txt`.

---

## 2. Layer model (4 layers)

| Layer | Files | Gating | Country tags allowed? |
| --- | --- | --- | --- |
| **Default** | `WA_AI_MILITARY_DEFAULT_*.txt` | Archetype triggers only (`WA_AI_MILITARY_has_mass_army`, `WA_AI_MILITARY_has_ocean_going_fleet`, `WA_AI_COUNTRY_is_minor`, etc.) | No |
| **Region** | `WA_AI_MILITARY_REGION_<NAME>.txt` | Geography triggers (e.g. `WA_AI_CONFIG_MILITARY_is_south_america`) | No |
| **Faction** | `WA_AI_MILITARY_FACTION_<NAME>[_<DOMAIN>].txt` | Faction-membership triggers (`WA_AI_MILITARY_is_allies_member`, `_is_axis_member`, `_is_comintern_member`, `_is_co_prosperity_member`, `_is_china_front_member`, `_is_commonwealth_member`) plus optional `WA_AI_CONFIG_MILITARY_*` archetype refinement | No |
| **Country** | `WA_AI_MILITARY_COUNTRY_<TAG>[_<DOMAIN>].txt` | Country gating; `tag = <TAG>` and `original_tag = <TAG>` are allowed and expected | Yes |

### Layer responsibilities

- **Default** carries generic archetype-driven behaviour for any country matching an archetype trigger. Examples: minimum garrison floor for minors, default armor scoring for continental majors, default unit-request scaling for naval majors. Default rules must work for any country that hits the archetype trigger without further customisation.
- **Region** carries geography-driven shared rules that span multiple countries but are not faction-bound. Example: South American countries staying at home and not invading distant theatres regardless of faction membership.
- **Faction** carries coalition behaviour: where the bloc collectively defends, where it invades, who it ignores, intra-faction `force_defend_ally_borders` patterns, etc. Faction blocks may further refine by archetype (`WA_AI_CONFIG_MILITARY_is_axis_minor` inside an Axis faction file is fine), but they may not target individual countries by tag.
- **Country** carries country-specific behaviour. This is the only layer permitted to use `tag = <TAG>` and `original_tag = <TAG>`. If a rule depends on a single country's geography, doctrine, or historical role, it belongs here.

### When a behaviour spans layers

If the same intent can be expressed at multiple layers, prefer the **highest-shared layer** (Default > Region > Faction > Country). Push down to a lower layer only when the higher layer's archetype/region/faction trigger does not capture the actual scope of the rule. Do not duplicate the same block at multiple layers; that is exactly what Phase 4 will de-duplicate, and what the Phase 5 mutual-exclusion triggers exist to manage for the few Exclusive types.

---

## 3. Domain split convention

`[sov-finland-prewar-staging]` (2026-09-25, extended 2026-12-11): all Soviet pre-war Finland
preparation now keys on one Layer-2 observation trigger (`WA_AI_MILITARY_is_sov_preparing_finland_war`
in `WA_AI_MILITARY_triggers.txt`), which arms from `SOV_mol_rib_pact` (after Poland falls, under
`before_1941`, ~45-60d lead) or any live Finnish focus/wargoal at any date, stays live through the
6-day `karjala_demand` ultimatum (`@WA_AI_SOV_KARJALA_DEMAND_GRACE_DAYS = 30`), and exits on war,
Soviet ownership of 146, `SOV_winter_war_phyrric_victory`, or German/major threat. It simultaneously
releases the 27+ Stalin Line / interior buffers (`WA_AI_MILITARY_is_sov_free_of_leningrad_commitment`),
arms `prepare_for_war` (`id = "FIN"`, `value = 200`, `_DIPLOMACY`), adds SR `274`/`288` (`+200`) to
`_FRONT`, lifts `area_priority` on `finland`/`karelia`/`north_russia` plus theatre demand boost
(`_THEATRE`), and splits pre-war border staging into two buffers: south `order_id = 9630`
(`195/216`, `0.08`, non-yielding because `north_russia` includes Baltic region `37`) and north
`order_id = 9631` (`215/1047/213`, `0.08`, yielding on FIN-only `karelia`). For the pre-Barbarossa /
Continuation War window (disjoint from Winter War prep), `WA_AI_MILITARY_is_sov_facing_hostile_finland_prewar`
arms a light northern screen (`order_id = 9632`, `215/1047/213`, `0.03`, yielding on `karelia`, plus
`area_priority karelia = +200`) without pulling divisions away from the German front.

Every country and every faction with content in more than one domain is split into one file per domain. This is a uniform structure, applied even for small files, so that adding a new strategy block always has a predictable destination.

| Domain | File suffix | Strategy types it owns |
| --- | --- | --- |
| Front | `_FRONT` | `front_unit_request`, `front_control`, `front_armor_score`, `force_concentration_front_factor`, `force_concentration_target_weight`, `garrison` (small/normal cases). **`force_ratio` and `infantry` are NOT `ai_strategy` types** and were removed from this list 2026-08-18 - see the note under §4 |
| Invasion | `_INVASION` | `invasion_unit_request`, `invade`, `naval_invasion_focus` |
| Naval | `WA_AI_NAVAL_*` | `naval_avoid_region`, `naval_convoy_raid_region`, `naval_dominance`, `naval_invasion_dominance_weight`, `naval_invasion_support_priority`, `strategic_air_importance` (when the rule is sea-facing) |
| Air | `_AIR` | `strategic_air_importance` (when the rule is land-theatre-facing). **The type ranks regions for the planes the engine already requests; it does not create demand** — requests come from own combats/armies, enemy planes in a combat region, enemy factories, ships (verified `a232d96c`, checklist R15 RECUT 2026-08-16), so a pull decides where wanted planes go and cannot stage an air force ahead of the ground war. **The demand side is the `NDefines.NAI` air block of `common/defines/05_defines.lua`, and WA overrides it.** Since 2026-08-18 that includes two request FLOORS: `NAVAL_MIN_EXCORT_PLANES = 100` (vanilla **0** - a floor where the engine had none) and `LAND_COMBAT_MIN_EXCORT_PLANES = 200` (vanilla **80**), alongside the older `STR_BOMB_MIN_EXCORT_PLANES = 500` (vanilla 200), `LAND_COMBAT_CAS_PER_COMBAT = 300` (vanilla 60) and `LAND_COMBAT_BOMBERS_PER_LAND_FORT_LEVEL = 30` (vanilla 6). A define is **global**: unlike an `ai_strategy` type it reaches every country at engine cadence and cannot be gated, so it is the wrong instrument whenever a type would do. None of these numbers is campaign-calibrated - they are **ASSUMED**. Generic theatre pulls live in `WA_AI_MILITARY_DEFAULT_AIR_theatres.txt`; coalition policy in `WA_AI_MILITARY_FACTION_ALLIES_AIR.txt` — the Reich ladder (gated on deployed strategic-bomber count rather than dates) and, since Phase 7d, the whole former ENG.txt Allied family (Channel-coast push/avoidance, Sicily push, home-islands threat/lost, occupied-Europe and out-of-theatre avoidance) gated on `WA_AI_MILITARY_is_allies_member` plus state triggers (staging armies, footholds, human enemy on the far shore) instead of tag lists and dates — all switches in `WA_AI_MILITARY_triggers.txt`; Phase 7e did the same for the GER.txt family: Axis-wide avoidance (front not open, unfronted France, British Isles outside the Battle-of-Britain window) in `WA_AI_MILITARY_FACTION_AXIS_AIR.txt`, the Reich air-defence pull in `WA_AI_MILITARY_COUNTRY_GER_AIR.txt` (the +100k schwerpunkt push was not carried over: the +50k contested pull composed with the -40k unfronted-France suppression already yields the north/south differential); contest detection in `WA_AI_MILITARY_AIR_theatre_contested_*` (`WA_AI_MILITARY_triggers.txt`). The companion state-membership triggers `WA_AI_MILITARY_AIR_theatre_state_*` (same file, must-match the contested lists) feed `WA_AI_build_theatre_air_bases` in the construction system, which builds the air-base capacity the pulls need — a pull with no friendly basing in range is inert. **Membership is a geographic block, not a target list:** since **Fix 114** (2026-08-20) that builder walks its ladder twice, admitting only states on the contested edge (`WA_AI_PC_state_is_near_contested_edge`, two neighbour rings from enemy-held ground) before falling back to the whole theatre, because campaign `3d68a183` put three of four North African air-base projects in Morocco while front-line Constantine ran at 150 % of nominal capacity. Probe: `WA_TLM_r114_thair_near_n` / `_far_n`, checklist R78. |
| Diplomacy | `_DIPLOMACY` | `conquer`, `antagonize`, `prepare_for_war`, `protect`, `contain`, `ignore`, `ignore_claim`, `declare_war`, `diplo_action_desire`, `diplo_action_acceptance`, `dont_defend_ally_borders`, `force_defend_ally_borders` |
| Theatre | `_THEATRE` | `theatre_distribution_demand_increase`, `area_priority`, `put_unit_buffers`, `spare_unit_factor` |
| Garrison | `_GARRISON` | Only when garrison rules for one country are large enough to warrant their own file; otherwise garrison stays inside `_FRONT` |

Naval rules must remain adaptive. The layer owns the concern (`Country > Faction > Default`), but the `enable = {}` block should also call readiness/opportunity triggers when a rule depends on changing strategic conditions. For example, Axis deep-Atlantic avoidance is a Faction constraint while the United Kingdom is operational; it is disabled by `WA_AI_MILITARY_NAVAL_axis_has_atlantic_opening` after the fall/capitulation of the UK so Axis countries can use Country or future Faction plans in the Atlantic.

A given country only gets a file for the domains in which it actually has content. A Default or Faction file may be unsplit if it only carries one domain (e.g. `WA_AI_MILITARY_DEFAULT_INVASION.txt` is fine without a `_FRONT` sibling).

Names follow the pattern `WA_AI_MILITARY_<LAYER>_<DOMAIN>[_<TAG>].txt` for military domains. Naval files use the domain-first pattern `WA_AI_NAVAL_<LAYER>[_<TAG_OR_SCOPE>].txt`. Examples:

- `WA_AI_MILITARY_DEFAULT_FRONT_archetypes.txt`
- `WA_AI_MILITARY_DEFAULT_DIPLOMACY.txt` (`[frontline-exercise]` narrow-window training halt via `prepare_for_war`/`ignore` on `AIU` when a neutral home-area buffer is imminently threatened or newly attacked; paired with `WA_AI_MILITARY_DEFAULT_INVASION_block_ai_utility` in `WA_AI_MILITARY_DEFAULT_INVASION.txt`)
- `WA_AI_MILITARY_REGION_SOUTH_AMERICA.txt`
- `WA_AI_MILITARY_FACTION_ALLIES_INVASION.txt`
- `WA_AI_NAVAL_COUNTRY_USA.txt`

---

## 4. Per-type overlap policy

This is the master legend. For each `ai_strategy` `type` currently in use, it states how the engine combines values, whether the WA system treats the type as **Additive** (multiple layers may contribute) or **Exclusive** (only one layer should set it), and the precedence rule when Exclusive.

> **Value ranges:** the "Typical range" column below is descriptive (Phase 1 snapshot). The
> **normative** ranges and value-economy rules are in `WA_AI_MILITARY_ECONOMY.md` (Phase 7
> contract), linted by `tools/military_economy_audit.py`. Where the two disagree, the economy
> document wins for new and modified blocks.

> **The combination column is mostly inference.** `common/ai_strategy/documentation.info` states a
> cross-block combination rule for exactly ONE pair - `avoid_starting_wars` + `conquer`. Every other
> combination below is WA's reverse-engineering. Each cell is tagged **E** (the engine doc says it) or
> **I** (WA inference, never confirmed). Treat an **I** cell as ASSUMED.

| Type | Combination (**E**ngine / **I**nference) | Policy | Precedence (if Exclusive) | Typical range |
| --- | --- | --- | --- | --- |
| `front_unit_request` | **E** for the relation to the engine's own request: `value` "will be added as a factor over regular requests". **No base is stated** - the "base of 100" belief came from the unrelated `unit_ratio` section. Cross-block summing: **I** | Additive | n/a | -1500 to +200 |
| `area_priority` | **I** - token listed, no engine section, despite being the 3rd-heaviest type in the mod (321 uses) | Additive | n/a | -200 to +200 |
| `theatre_distribution_demand_increase` | **E** - `value` is an **absolute count of divisions** added to the demand of the theatre containing the `id` state (`documentation.info` section `theatre_distribution_demand_increase`) | Additive | n/a | 4 to 10 - every live value in the mod. NOT a percentage: `500` would order 500 extra divisions into one theatre |
| `force_concentration_factor` | **I** - Sums, added to define `AIFC_UNIT_RATIO_BASE` (0.15) | Additive | n/a | -100 (hard off) to +35, in percentage points; Layer 1 is one flat +35 (50 % for every country, `[aifc-flat-share]`) |
| `force_concentration_front_factor` | **I** - Sums | Additive | n/a | -100 to +100 (plain percent) |
| `force_concentration_target_weight` | **I** - Sums per target | Additive | n/a | -100 to +100 (plain percent) |
| `front_armor_score` | **I** - Sums | Additive | n/a | 0 to +50 |
| `strategic_air_importance` | **I** - Sums per strategic region, on top of engine terms (own combats x100, own armies x25; hot main front ~35,000). **Ranks only** — the plane request is engine-side (see §3 Air) | Additive | n/a | +50,000 standing theatre pull (DEFAULT_AIR); +100k / +200k emergency pushes (Faction); -2k to -40k retuned suppressions (Faction); the -500k black holes survive only in the FRA/JAP/SOV Country legacy blocks |
| `garrison` | **I** throughout - the engine doc has **no `garrison` section at all**, only the bare token. "Max wins" and the -5000 force-off are WA convention observed in play, not engine text | Convention: negative-override | n/a | -5000 (force off) or 0 to 200 |
| `spare_unit_factor` | **I** - token listed, no engine section | Additive | n/a | 0.0 to 1.0 |
| `front_control` | **Native integer precedence: `priority`, default 0, "higher prio strats will override lower"** (`common/ai_strategy/documentation.info` section `front_control`). Ties at equal priority are undocumented. | **Exclusive per area** | Two mechanisms, see §6 | mode enum |
| `protect` | **I** - Boolean per target | **Exclusive per target** | Country > Faction > Default | bool |
| `ignore` | **I** - Boolean per target | **Exclusive per target** | Country > Faction > Default | bool |
| `ignore_claim` | **I** - Boolean per target | **Exclusive per target** | Country > Faction > Default | bool |
| `contain` | **I** - Boolean per target | **Exclusive per target** | Country > Faction > Default | bool |
| `naval_invasion_focus` | **I** - Boolean | **Exclusive** | Country > Faction > Default | bool |
| `strike_force_home_base` | **Parsed, no engine reader in 1.20.2.0 (decompile 2026-12-18): inert, do not use.** Removed from WA 2026-12-18 | n/a | n/a | n/a |
| `dont_defend_ally_borders` | **E** per block: binary, ">0 activates, <=0 deactivates" (`documentation.info` section `dont_defend_ally_borders`). **Engine silent on multi-writer resolution** - "highest value wins" was an inference and is withdrawn; if the engine sums first, a -100 and a +100 cancel | **Exclusive per ally** | Country > Faction > Default | bool |
| `force_defend_ally_borders` | **I** - no engine section; assumed to mirror `dont_defend_ally_borders` | **Exclusive per ally** | Country > Faction > Default | bool |
| `invasion_unit_request` | **I** - Sums | Additive | n/a | 0 to 50 |
| `invade` | **I** - Sums per target | Additive per target | n/a | 0 to 200 |
| `conquer` | **I** - Sums per target | Additive per target | n/a | 0 to 200 |
| `antagonize` | **I** - Sums per target | Additive per target | n/a | 0 to 200 |
| `prepare_for_war` | **I** - token listed under Diplomacy (`documentation.info` section `List of available strategy tokens`), no engine section; combination unverified | Additive per target | n/a | 100 to 200 (vanilla / EAI scale) |
| `support` | **Unverified** — assumed to sum per target by analogy with its neighbours, never measured | Additive per target (assumed) | n/a | 100 (nudge) / 200 / 500 (strong) / -1000 to -5000 (suppress) |
| `naval_avoid_region` | **I** - no engine section; the signed convention below is grounded in a 402-entry measurement, not in engine text | Additive per region | n/a | -10000 to +2000 — see the convention note below |
| `naval_convoy_raid_region` | **I** - token listed, no engine section | Additive per region | n/a | -1000 to +1000 (negative = suppress raiding there) |
| `naval_dominance` | **E** - "used to **set** the naval dominance for an AI area", `value` a "Percentage between 0 and 100" (`documentation.info` section `naval_dominance`). The engine states no additive behaviour; "Additive" is an inference | Additive per region | n/a | 70 - 100 (Atlantic corridors 70 / 80, Mediterranean Fleet 100) |
| `naval_mission_threshold` | **Parsed, no engine reader in 1.20.2.0 (decompile 2026-12-18): inert, do not use.** Removed from WA 2026-12-18 | n/a | n/a | n/a |
| `naval_invasion_dominance_weight` | **I** - Sums | Additive | n/a | 0 to +100 |
| `naval_invasion_support_priority` | **Real type, undocumented.** Absent from both editions of `documentation.info`, but the literal string is present in `hoi4.exe` (1.19.2) and vanilla's own `ENG.txt` writes 7 entries of it. Combination and range: **I**, and untested - **WA has zero uses** | Additive per region | n/a | vanilla uses 200 / 25 / -100 keyed by `id = <strategic region>` |
| `put_unit_buffers` | **E** - `ratio` is a **fraction of the country's whole army**; blocks sharing an `order_id` **share** one ratio rather than summing; `states` places the garrison order, `area` chooses which orders may draw on the pool (`documentation.info` section `put_unit_buffers`). Combination across *different* order_ids: engine silent | Additive per **order** | n/a | 0.01 to 1.0. `1.0` is deliberate in the five "everything home" blocks (`ENG_germany_has_won`, `FRA_paris_commune_sit_tight`, `MAN_pacify_part_1`, `USA_oh_shit`, `ALLIES_commonwealth_stage_usa_east`) |
| `declare_war` | **I** - Sums per target | Country-only | n/a | 0 to 100 |
| `diplo_action_desire` | **I** - Sums per target/action | Country-only | n/a | 0 to 100 |
| `diplo_action_acceptance` | **I** - Sums per target/action | Country-only | n/a | 0 to 100 |

### Notes on the policy column

- **Additive** means the engine combines values from multiple `ai_strategy` blocks (typically by sum, sometimes by max). Layers may safely contribute to the same key. Tuning differences between layers are by design.
- **Exclusive** means the WA system enforces single-layer ownership for a given key (target, area, ally, region, mode). The engine may still technically allow multiple writers, but stacking writers produces unpredictable behaviour. The Phase 5 mutual-exclusion triggers that enforce this **shipped in `d149a204b`** and live in `common/scripted_triggers/WA_AI_MILITARY_ownership_triggers.txt`; §6 is their contract and inventory.
- `naval_avoid_region` **is signed, and a negative value is an attraction, not a weaker avoidance.** Reading only the region id will mislead you. Corrected 2026-08-14 (Fix 63): the range column previously read "0 to +500", which no file in the mod has ever respected. Measured across the 402 entries actually in `common/ai_strategy/`, the values in use are `2000` (326 entries), `1000` (29), `100` (23), `-1000` (18), `200` (3), `-2000` (2) and `-10000` (1). The working convention is therefore:

  | Value | Meaning |
  | --- | --- |
  | `100` – `200` | soft nudge; the AI still deploys there routinely |
  | `1000` | soft wall — the paired suppression half of a corridor plan |
  | `2000` | hard wall — "do not go here", the mod's default deterrent |
  | `-1000` | the pull half of a corridor plan (`WA_AI_NAVAL_FACTION_ALLIES` corridors) |
  | `-2000` / `-10000` | force a route open (USA Torch, `ENG_protect_home` on the Channel) |

  Because the type is Additive per region, **always sum every writer for a region before concluding what the AI will do** — a `-2000` "open this route" can be, and in the Bay of Biscay case is, silently outvoted by three `+2000` walls. `WA_AI_NAVAL_COUNTRY_USA_operation_torch_preparation` carries a worked example of that arithmetic in its header comment.
- `naval_dominance` values in use are 70–80 (6 entries), inside the documented 0–100. The engine says the type **sets** a percentage and says nothing about stacking, so "sums over 100 are legal" was an inference and is withdrawn - keep every writer inside 0–100 and call out any overlap at the site. (The 8 out-of-scale `value = 1000` entries this note used to miss were retired 2026-08-18 with the ENG `naval_dominance` probe.)
- `garrison` uses a **negative-override convention**: a single block of `value = -5000` is the way WA forces garrison off in a state. **This is convention, not engine text** - the engine doc has no `garrison` section, only the bare token, so both the override and "authoritative regardless of other writers" are ASSUMED. This is how `WA_AI_MILITARY_COUNTRY_SPR.txt:143-144` disables garrison in a specific configuration.
- `support` is the engine's “help this country win its wars” dial - **it carries lend-lease, volunteers AND expeditionary forces together**, and it is the ONLY script-side lever on the last of those (there is no expeditionary `type`, no scripted effect sends one, `diplomatic_relation` has no such relation, and `transfer_units_fraction` hands over ownership permanently rather than lending). **Faction layer is sanctioned for it**, and that does not extend the Country-only rule below: `declare_war` and the two `diplo_action_*` types are sovereign decisions a coalition must not take for a member, whereas lending weight inside a coalition you already belong to is coalition behaviour by definition. First Faction-layer writer: `WA_AI_MILITARY_ALLIES_back_the_coalition_major_{ENG,USA}_DIPLOMACY` (Fix 106). **Its combination rule is asserted, not measured** - assumed to sum by analogy with its neighbours in this table. The mod DOES already stack it: `USA.txt`'s `USA_stop_uk_from_falling` is one block under one `enable` and writes `support` toward LUX at :2321 and :2333, and toward GUA at :2388 and :2448 (both -1000). So a sum is what the author of that block assumed too - it has simply never been verified in a save. (A first pass at this note claimed nothing in the mod stacked, generalising from POR → SPA, which IS two mutually exclusive focus branches. Grouping by file rather than by enclosing block is what hid the USA case.) The Fix 106 blocks cannot stack with `USA.txt`'s `support id = ENG value = 500` regardless, because they exclude ENG and USA as writers. **Open question the campaign must settle:** whether the type CREATES an expeditionary intent or merely RANKS one the engine already forms - on campaign `7c7803a8` all three countries that actually lent divisions (SIK, ITL, BUL) carried **no** `support` block at all, so ranking-not-creating is live, and checklist R70 leg 1 is its falsifier.
- **`force_ratio` and `infantry` are not `ai_strategy` types.** Neither string appears in either edition of `documentation.info`; `force_ratio` is not even present in `hoi4.exe`. Every `type = infantry` in `common/ai_strategy/` - 82 of them - sits inside a `divisions_in_state = { type = infantry size > N state = M }` **trigger**, not an `ai_strategy` block; the earlier "34 instances" count was a grep artifact from matching `type =` without checking the enclosing block. Both were removed from the domain table, from this policy table and from the 35 `# Phase 6 split:` file headers on 2026-08-18.
- `put_unit_buffers` `order_id` is **pool identity, and the engine documents it**: "ratio of same orders ids will be share same ratio" (`documentation.info` section `put_unit_buffers`). Two blocks with the same `order_id` therefore **share** one ratio - they do not add. Give a buffer its own `order_id` whenever it must not be diluted by an existing one (WA already does: 9102, 9606, 9608). What the engine does NOT say is how *different* order_ids combine.
- `avoid_starting_wars` is the one type the engine gives an explicit stacking contract: it is targetless and "additive with the `conquer` strategy", so `avoid_starting_wars = -200` plus `conquer id = GER value = 200` yields conquer 0 for Germany and -200 for everyone else. That is the declarative form of "suppress everything, then re-enable one target", which WA writes by hand elsewhere. One use mod-wide.
- `declare_war`, `diplo_action_desire`, and `diplo_action_acceptance` are Country-only by convention: the Default and Faction layers should never push a country to declare war or accept diplomacy; that decision belongs in the country's own file.

---

## 5. Authoring rules

**Japan's Korea guard ([jap-korea-garrison]).** The Japan Country FRONT strategy applies an always-enabled
negative garrison weight with strategic region 186 (Korea). Regional targeting is **ASSUMED**. Verify that
the active strategy carries the Korea target and that a fresh AI Japan campaign assigns no standing
area-defence divisions there. A Korea front and guards assigned outside Korea are the controls.

1. **Every block must declare an `enable = { ... }` clause.** `always = yes` is forbidden except for an explicitly justified static defensive bias. Such blocks must include a comment beginning with `# always-on:` explaining why no dynamic gate is appropriate.
2. **No `tag = X` or `original_tag = X` outside Country layer files.** Faction, Region, and Default layers must use `WA_AI_CONFIG_MILITARY_*` archetype/region triggers or `WA_AI_MILITARY_is_<faction>_member` triggers.
   - **Grace clause:** until Phase 3 is complete, existing tag lists in faction files (e.g. `WA_AI_MILITARY_COUNTRY_CHINA_FRONT.txt`) may remain in place. They must not be **extended**, and any modification of an existing block in those files must replace the tag list with an archetype trigger or relocate the block to a Country file.
3. **Each strategy block must include a header comment** with at least: `purpose`, `range`, `policy` (Additive or Exclusive), and `domain`. Example:
   ```
   # purpose: discourage USN from sailing into the Black Sea
   # range:   0 to +500
   # policy:  Additive per region
   # domain:  NAVAL
   WA_AI_NAVAL_COUNTRY_USA_avoid_black_sea = { ... }
   ```
4. **Block names must follow** `WA_AI_MILITARY_<LAYER>_<DOMAIN>_<DESCRIPTOR>` for Default/Region/Faction military-domain blocks, `WA_AI_MILITARY_COUNTRY_<TAG>_<DOMAIN>_<DESCRIPTOR>` for Country military-domain blocks, and `WA_AI_NAVAL_<LAYER>[_<TAG_OR_SCOPE>]_<DESCRIPTOR>` for naval blocks. The descriptor is lowercase snake_case and should describe the *behaviour*, not the tag.
5. **Do not duplicate behaviour across layers.** If a Default rule and a Country rule cover the same intent, the Country rule should either differ meaningfully (Additive types) or take the Default rule's place through an ownership slug (Exclusive types - §6.2). If neither is possible, document the duplication in `WA_AI_MILITARY_TYPES_REFERENCE.md` rather than leaving it silent.
6. **Country-specific blocks living in faction files must be re-homed** to `WA_AI_MILITARY_COUNTRY_<TAG>_<DOMAIN>.txt` during Phase 2-4. Until then, keep them where they are but flag them in the types reference.

---

## 6. Mutual exclusion for Exclusive types - two mechanisms, and which one owns what

**Shipped, not planned.** The scripted ownership triggers this section used to defer to "Phase 5"
live in `common/scripted_triggers/WA_AI_MILITARY_ownership_triggers.txt` since `d149a204b`:
**49 slugs, all 49 read by at least one `ai_strategy` block, zero orphans** (measured 2026-08-19).

There are two mechanisms in play, and they are not interchangeable.

### 6.1 The engine's own precedence field - `front_control` only

`front_control` carries a native integer: `priority = 0  # Default 0, higher prio strats will
override lower` (`common/ai_strategy/documentation.info` section `front_control`). It is the only
Exclusive type in this mod's vocabulary that has one - `protect`, `ignore`, `ignore_claim`,
`contain`, `naval_invasion_focus`, `dont_defend_ally_borders` and
`force_defend_ally_borders` have no `priority` parameter in either documentation edition. That is
why the scripted gates cannot be replaced by the engine field: they carry 42 of their 49 slugs for
types the engine gives no precedence field at all.

**The mod already uses `priority`, and it spends it on a semantic ladder, not a layer ladder.**
56 of 215 `front_control` blocks set it; the other 159 sit at the default 0. The tiers in use:

| Tier | Layer | Blocks | Meaning |
| --- | --- | --- | --- |
| `10000` | Default | 1 | `EXEC_no_stockpiles_stop` - emergency stop, must beat everything |
| `500` | Default | 1 | `EXEC_low_equipment_hold` - equipment brake |
| `360` | Default | 1 | `DEFAULT_FRONT_beachhead_rush` - rush out of a fresh beachhead, beachhead states and their neighbours only (§27, `[naval-invasion-discipline]`); above the posture family so it owns the beach, below the 500/10000 brakes |
| `350` | Default | 1 | `DEFAULT_FRONT_posture_pursuit` - posture level 4 (§9, `[posture-v3]`) |
| `340` | Default | 2 | `DEFAULT_FRONT_posture_execute` / `_careful` - posture levels 1 / 2-3 (§9); the tier the deleted CHINA_FRONT pair held, so it still outranks the row below |
| `320` - `330` | Faction | 6 | CHINA_FRONT careful-exec blocks (vs JAP, vs collaborators) - not posture-gated |
| `100` | Country (18), Faction (20), Region (2) | 40 | ordinary targeted control |
| `0` (unset) | Country (133), Faction (26) | 159 | everything else |

Read the ladder top-down and it is deliberate: a brake outranks an offensive posture, a posture
outranks routine per-area tuning. `WA_AI_MILITARY_DEFAULT_FRONT_control.txt` states that intent at
the code site ("priority 500 outranks the posture exec/grind blocks (300) ... and yields to
`no_stockpiles_stop` above (10000)").

### 6.1.1 The collision, audited (2026-08-18) - and the audit's own errors

The ladder and the layer rule do disagree, but the surface is much smaller than a first pass
suggests, and a first pass got four of ten rows wrong. Both are recorded here because the wrong
version was written down before the reviewers took it apart.

Of 81 Country-layer `front_control` blocks below priority 300, only **10** can co-apply with one of
the 8 Faction posture blocks at 300-340 - the rest target a different enemy or belong to a country
in no such faction. After correction:

| Block | Prio | Verdict |
| --- | --- | --- |
| `GER_germany_protect_the_fatherland_FRONT` | 100 | **real collision.** `tag = SOV ratio = 0.75 careful execute_order = no`, outranked by `AXIS_exec_vs_sov` (300) |
| `CZE_sit_on_your_forts_FRONT` | 100 | **real collision.** `execute_order = no` (`CZE_FRONT.txt:38`) under `ALLIES_exec_vs_germany` (300) |
| `FRA_paris_commune_sit_tight_2` | 0 | **real collision**, and a blanket one - no `tag`, no `area`, `execute_order = no` + `manual_attack = no` |
| `CHI_war_with_JAP_FRONT`, `_AI_FRONT` | 0 | **conditional** - both are holds, but see the resolution question below |
| `CHI_war_with_JAP_2_FRONT`, `_3` | 0 | **NOT holds.** `_2_` sets no `execute_order` at all; `_3` is `balanced` + `manual_attack = yes` |
| `CZE_help_france_FRONT` | 100 | **NOT a hold** - `execute_order = yes` (`CZE_FRONT.txt:65`). Aligned with the executor, harmless |
| `SPR_dont_attack_at_startup_of_civil_war` | 0 | **cannot co-apply.** Gated on `has_global_flag = SPR_civil_war_startup`, a ~3-day 1936 window; `AXIS_exec_vs_sov` needs Axis membership |
| `SPA_nationalist_all_out_push` | 0 | aligned with the executor (`rush`, `execute_order = yes`), harmless |

**The question the whole audit rests on is unanswered.** `documentation.info` says only "higher prio
strats will override lower" and, per field, "if set will override". Whether resolution is
**per-field or whole-block is ASSUMED**. It matters: `CHINA_FRONT_careful_exec_vs_japan` (330) sets
no `execute_order`, so under per-field resolution it never overrode the CHI holds and two of the
rows above are not collisions at all. Settle that before acting on any of them.

**Do not fix this by raising the holds above the posture tier.** That was proposed on 2026-08-18 and
both reviewers returned CONFLICT, for reasons worth keeping:

- It is the re-tiering the paragraph above forbids, proposed by the same session that wrote the
  paragraph.
- `GER_germany_protect_the_fatherland_FRONT` enables on a `surrender_progress > 0.05` branch that is
  **monotonic for a losing Germany**. Above every executor it stops being a hold and becomes a
  permanent Eastern-Front veto - the shape that killed the Soviet offensive in campaign `911bed3c`.
- `FRA_paris_commune_sit_tight_2` releases when the civil war ends, which requires somebody to
  attack. Raised, it is self-latching.
- The sanctioned mechanism is 6.2: an ownership slug, with the exclusion written **inside the exec
  block's `country_trigger`** - not in its `enable`, which would disarm the executor against every
  enemy rather than the owned one.
- And the effect is currently unscoreable: nothing in a save distinguishes "the hold was overridden"
  from "the hold never enabled", so any change here needs a probe before it can be verified.

**Consequence you must hold when writing a `front_control` block:** the layer precedence in 6.2 is
NOT what the engine applies to this type. Wherever no ownership slug gates the pair, a Faction
posture block at 300 outranks a Country block at 100 or 0. Do not "fix" this by re-tiering by
layer - the single integer is already carrying the brake/posture/routine meaning, and a layer
scheme written into the same field would silently disarm the brakes.

### 6.2 The scripted ownership gates - all eight Exclusive types

For Exclusive-policy types, scripted triggers guard layers so that the Country layer takes
precedence over Faction, and Faction over Default, on a per-key basis (per target, per area, per
ally, per region, per mode):

- `WA_AI_MILITARY_country_owns_<exclusive_key> = yes` - Country layer asserts ownership of this key.
- Faction blocks add `NOT = { WA_AI_MILITARY_country_owns_<exclusive_key> = yes }` to their `enable`.
- Default blocks add both `NOT = { WA_AI_MILITARY_country_owns_<exclusive_key> = yes }` and `NOT = { WA_AI_MILITARY_faction_owns_<exclusive_key> = yes }`.

Additive types are never gated by these triggers. The slug inventory as shipped:

| Slug prefix | Type | Slugs | Engine `priority` available? |
| --- | --- | --- | --- |
| `ddab_<TAG>` | `dont_defend_ally_borders` | 36 | no |
| `fc_area_<area>` / `fc_state_<id>` | `front_control` | 7 | yes - see 6.1 |
| `fdab_<TAG>` / `fdab_target_<area>` | `force_defend_ally_borders` | 4 | no |
| `contain_<TAG>` | `contain` | 1 | no |

A slug encodes **ownership, not intention**: add a tag to a trigger only when a Country-layer block
actually writes that (type, key). The file's own header carries that rule.

Region-layer writers of an Exclusive key follow the Faction rule (they gate on `NOT = { WA_AI_MILITARY_country_owns_<key> = yes }`); precedence is Country > Faction = Region > Default, and a Faction and a Region block must not write the same key with different intent (Fix 96: `WA_AI_MILITARY_REGION_ITALY_homeland_invaded_exec_FRONT` writes `front_control area = italy / south_italy` for the Italian owner, `WA_AI_MILITARY_AXIS_hold_italy_after_defection_FRONT` writes a country-keyed `front_control` for the owner's enemies - disjoint audiences by construction; slug `WA_AI_MILITARY_country_owns_front_control_area_italy`).

---

## 7. Target file layout (post-refactor, for reference)

This is the post-Phase-2/3 target. It is reproduced here so that authors can choose the right destination today even though the rename is not yet done.

```
common/ai_strategy/
  WA_AI_MILITARY_DEFAULT_FRONT_archetypes.txt
  WA_AI_MILITARY_DEFAULT_FRONT_caps.txt
  WA_AI_MILITARY_DEFAULT_FRONT_core.txt
  WA_AI_MILITARY_DEFAULT_FRONT_control.txt          (was FRONT_execution)
  WA_AI_MILITARY_DEFAULT_INVASION.txt               (was INVASION_budget)
  WA_AI_MILITARY_REGION_SOUTH_AMERICA.txt           (was COUNTRY_SOUTH_AMERICA)
  WA_AI_MILITARY_FACTION_ALLIES_FRONT.txt
  WA_AI_MILITARY_FACTION_ALLIES_INVASION.txt
  WA_AI_MILITARY_FACTION_ALLIES_DIPLOMACY.txt
  WA_AI_MILITARY_FACTION_ALLIES_THEATRE.txt
  WA_AI_MILITARY_FACTION_ALLIES_AIR.txt
  WA_AI_MILITARY_FACTION_AXIS_FRONT.txt
  WA_AI_MILITARY_FACTION_AXIS_DIPLOMACY.txt
  WA_AI_MILITARY_FACTION_COMINTERN_FRONT.txt
  WA_AI_MILITARY_FACTION_CO_PROSPERITY_FRONT.txt
  WA_AI_MILITARY_FACTION_CHINA_FRONT_FRONT.txt
  WA_AI_MILITARY_FACTION_CHINA_FRONT_DIPLOMACY.txt
  WA_AI_MILITARY_COUNTRY_USA_FRONT.txt
  WA_AI_MILITARY_COUNTRY_USA_INVASION.txt
  WA_AI_NAVAL_COUNTRY_USA.txt
  WA_AI_MILITARY_COUNTRY_USA_DIPLOMACY.txt
  WA_AI_MILITARY_COUNTRY_USA_THEATRE.txt
  ...
  WA_AI_MILITARY_COUNTRY_<TAG>_<DOMAIN>.txt         (one file per (country, domain) pair with content)
```

The current set of source files is the input to this layout; see `WA_AI_MILITARY_TYPES_REFERENCE.md` for the per-file inventory.

---

## 8. Phase plan

Phase 1 (this document): documentation and contract only. No script edits.

| Phase | Scope | Behaviour change |
| --- | --- | --- |
| 2 | File renames and domain splits per the target layout. Move country-specific blocks out of faction files. | None intended (pure relocation). |
| 3 | Replace inline `tag = X` lists in faction/region/default files with `WA_AI_CONFIG_MILITARY_*` archetype triggers. Add new triggers as needed. | None intended for in-scope countries; behaviour for newly-covered countries possible. |
| 4 | De-duplicate content across layers using the policy table. Lift shared behaviour up; push country-specific behaviour down. | Possible, controlled by parity tests. |
| 5 | Introduce mutual-exclusion triggers (`WA_AI_MILITARY_country_owns_*`, `WA_AI_MILITARY_faction_owns_*`) for Exclusive types only. | Yes, by design: Country overrides Faction overrides Default for Exclusive keys. |
| 6 | Validation harness: parity tests under `tests/`, optional in-game logging effect that dumps active strategies per AI per tick. | None. |

Each phase is a separate PR. Do not pre-empt later phases inside earlier ones.

---

## 9. Offensive posture system (scripted support layer)

`front_control` execution vs a major enemy is not gated on raw `ai_strategy` triggers but on a weekly
scripted verdict, the **offensive posture** - the answer to "is executing battle plans useful right now,
and against whom?". Rationale: the engine's `alliance_strength_ratio` compares worldwide faction strength,
which permanently disabled the Allied `execute_order` blocks in any late war with a full-strength Axis,
regardless of local superiority (the 1944 France passivity bug).

| Piece | File |
| --- | --- |
| Thresholds and switches (control panel) | `common/scripted_triggers/WA_AI_MILITARY_posture_triggers.txt` |
| Weekly calculus and publication | `common/scripted_effects/WA_AI_MILITARY_posture_effects.txt` |
| Cadence | `on_weekly` in `common/on_actions/WA_AI_misc_on_actions.txt` |
| Consumers (Default layer, `[posture-v3]` 2026-09-04) | `WA_AI_MILITARY_DEFAULT_FRONT_posture_execute` (level 1, balanced), `_posture_careful` (levels 2 and 3, careful + manual pokes), `_posture_pursuit` (level 4, rush) in `WA_AI_MILITARY_DEFAULT_FRONT_posture.txt`, gated by `WA_AI_MILITARY_should_posture_*` (`WA_AI_MILITARY_FRONT_gate_triggers.txt`) on `WA_AI_MILITARY_posture_has_execute/careful/pursuit_target`. **One family for every AI country** - it replaced the three faction pairs (`ALLIES_exec/grind_vs_germany`, `AXIS_exec/grind_vs_sov`, `CHINA_FRONT_exec/grind_vs_japan`): the Comintern had no pair, so the Soviet verdict was computed for three years and consumed by nothing (campaign `5d2a391c`). The `too small for a verdict` branch (a non-major on <= 4 states) lives on the execute block, as before. `WA_AI_MILITARY_ALLIES_downfall_push_FRONT` (Faction) still names JAP: a theatre-specific invasion push, not a generic front executor. |
| Consumers (Country layer) | `WA_AI_MILITARY_SOV_counterattack` (SOV vs GER), `WA_AI_MILITARY_JAP_chinese_war_4` + the posture-0 fallback in `_chinese_war_3` (JAP vs CHI), `WA_AI_MILITARY_ITA_north_africa_offensive_exec_FRONT` (ITA vs the East-Egypt controller, via `WA_AI_MILITARY_north_africa_offensive_viable`) |
| Consumers (Default layer) | `WA_AI_MILITARY_EXEC_low_equipment_hold` |
| Consumers (AIFC) | `WA_AI_AIFC_posture_defensive` reads the `WA_AI_AIFC_hold_the_line` flag (the former `WA_AI_AIFC_posture_offensive` +8 bonus was retired under `[aifc-flat-share]`) |

Published state per AI country: `WA_AI_MILITARY_posture` (0 = hold, 1 = execute, 2 = attrition grind, 3 = careful execute, 4 = pursuit - `[posture-v3]`),
`WA_AI_MILITARY_posture_vs_<TAG>` per major enemy, and the `WA_AI_AIFC_hold_the_line` flag while the hard
brake is engaged (which also drops AIFC into linear defence). Level 1 keys on
`fighting_army_strength_ratio` (the engine's quality-weighted estimate) OR on the front-local branch:
the divisions our side actually has standing on the shared contact line outweigh the enemy divisions
across it by 1.5x to START executing and by 1.1x to KEEP executing once under way (Fix 83, campaign
`af003548`: the single 1.5 bar retracted every western execute order the month Germany reinforced
Normandy 26 → 95 divisions against 121 Allied — 1.27 — with the equipment ratio at 0.93+, and the
unordered beachhead was rolled back 6 → 2 states; the enter/hold pair mirrors Fix 55's equipment
gate) (banded `divisions_in_state` counting - since `[posture-v3]` uncapped, armoured and mechanised
divisions +50 %, and always scanned). The local branch is load-bearing - the pairwise ratio compares one
country against the enemy's whole fighting army, so without it no Allied member except the USA ever
passed vs Germany and the coalition never attacked together (July 1944 diagnosis: ENG at level 1 vs
every Axis minor, 0 vs GER/ITA/JAP). It is deliberately local rather than a global force sum: global
counts are quality-blind and mix separate wars (Burma divisions voting on France, Germany's
SOV-facing army inflating the denominator the western Allies face). Level 2 fires when the enemy is at maximum mobilization with a nearly dry manpower pool while our faction
holds a deep reserve - attrition is then profitable even at odds below the level-1 bar, executed
`careful`. The long-orphaned `WA_AI_defensive_front_strategy` low-equipment flag
(`WA_AI_misc_effects.txt`) is the primary hard-brake input and now has a Default-layer `front_control`
consumer.

**This system is the single writer of "we are collapsing" (Fix 43).** Every hard-brake branch pairs lost
ground with a capability term, so the brake releases when the country recovers: the `> 0.2` tier pairs
with equipment-or-manpower, and the near-capitulation `> 0.45` tier pairs with
`WA_AI_MILITARY_army_still_operational` (>40 divisions AND >20 controlled states AND the manpower floor
AND `WA_AI_fielded_eq_ratio` > 0.9 - a four-term conjunction, because equipment alone calls a
fully-equipped 3-division rump operational). Other systems consume the verdict rather than re-deriving
one; AIFC in particular reads the published `WA_AI_AIFC_hold_the_line` flag and the
`WA_AI_MILITARY_posture` aggregate. **Do not gate AI capability on `surrender_progress` anywhere.** It
measures VP loss, so a country with a script-raised capitulation limit occupies any threshold
indefinitely - the USSR held above 0.2 for four game-years in campaign `911bed3c` with 350-400
divisions at full equipment, and every bare threshold it crossed became a permanent lockout.

Two secondary inputs refine the verdicts (constants at the top of the effects file):

- **Casualty exchange rate** - weekly deltas of `casualties_k` (own, and per enemy against baselines
  stored on the observer: `WA_AI_MILITARY_cas_prev` / `_cas_prev_<TAG>`). A measured favourable
  exchange substitutes for the dry-pool test and unlocks level 2; an unfavourable one vetoes level 2.
  Quiet fronts, first observations, and stale baselines produce no signal. Baselines persist across
  peace deliberately (`casualties_k` is monotonic).
- **Air superiority** - per-enemy sizes from `WA_AI_calc_air_force_sizes` vs own planes + fighter
  stockpile. Clear superiority lowers the level-1 bar to the hollow bar; clear inferiority vetoes
  level 1. The grind is exempt from the air veto (infantry attrition works without the sky).

**`[posture-v3]` (2026-09-04, owner order, campaign `5d2a391c`).** Five changes to the calculus and its consumers:
(1) the front-local scan has no cap - each rung of `WA_AI_MILITARY_posture_count_state_divs` is a band midpoint up to
100+ divisions per state (it used to read 24 for anything above 20, which compressed every dense front to 1:1 and made the
1.5 entry bar unreachable against 21+ per state), the scanned front is 40 enemy states instead of 12, and armoured AND
mechanised divisions carry a fixed +50 % mobile-quality weight (the armour-only +1/+3/+6 read x2.5 for three tanks and
x1.25 for twenty-four, and left the 46 %-mechanised 1945 US army counted as infantry); (2) the local scan ALWAYS runs, its enemy-side pass now also walks the states a SUBJECT of the enemy controls
(the eastern line runs through puppet soil), and a pairwise pass against a MAJOR with the local count under
`local.inferior` (1.0, hold `inferior_hold` 1.2) x the enemy's publishes **level 3 - careful execute** instead of 1
(the USA executed balanced into 59 vs 106 in France 1944.9); (3) the dry-enemy test is RELATIVE -
enemy pool per fielded division under `manpower.grind_enemy_mp_per_div` (3 k men) at maximum mobilisation, and the
faction edge is per fielded division (`grind_mp_edge` 2) - because an absolute 500 k bar never fired against a major
living on occupied-territory manpower (GER plateaued at 1.86 M with 301 divisions); (4) the exchange rate is instrumented:
while a country carries `WA_TEST_posture_verbose` the effect writes its two weekly casualty deltas, the ratio, the local
counts and the flags per enemy, and the console harness `events/wa_test_posture.txt` (`wa_post.2` weekly / `wa_post.4`
off) prints them beside an independent coarse count - no level-1 veto on the exchange rate ships until those readings
exist; (5) **level 4 - pursuit** (`execution_type = rush`) when the enemy is past `brake.surrender_hard` AND its army is
broken (`WA_AI_MILITARY_posture_enemy_army_is_broken`: a MAJOR under `alive.min_div` divisions, or `alive.min_states`, or the
manpower floor), or for any enemy a pool under `grind_enemy_mp_per_div` per fielded division or a hollow line, and the
consumers moved to ONE Default-layer family (table above) that yields, through the §6.2 ownership trigger
`WA_AI_MILITARY_country_owns_front_control_scripted_opening`, to Japan's China choreography, Italy's Ethiopian war and
the Soviet Winter-War / Poland openings - the countries that had no faction pair before, so their openings keep
their own execution type. `xr.veto` moved with the pool edge to 0.5 (= 1/`grind_mp_edge`). ASSUMED:
a division's type for `divisions_in_state type = mechanized` is its template's majority battalion type.

Not every `execute_order = yes` is posture-gated, by design. Scripted historical war openings
(Barbarossa 1941-42, Japan's 1937-40 China pushes, the southern-expansion timetable), pushes against
minor enemies (posture publishes no verdict for them), home-territory defence
(`WA_AI_MILITARY_JAP_operation_downfall`), island-hopping onto lightly-held states, and the
flag-coordinated `WA_AI_MILITARY_SOV_coordinate_offensive` all stay unconditional - the posture
calculus would either stall them at war start (no engaged armies yet, so
`fighting_army_strength_ratio` reads near zero) or add nothing.

Authoring rule: a new `execute_order = yes` block against a major enemy should gate on
`check_variable = { WA_AI_MILITARY_posture_vs_<TAG> = <level> }` (plus `has_war_with` - per-enemy posture
variables linger after a peace) rather than re-deriving strength conditions inline. Pair level 1 with
`execution_type = balanced`, levels 2 and 3 with `execution_type = careful` + `manual_attack = yes`, and level 4 with
`execution_type = rush` + `manual_attack = yes`, as the Default-layer family does (`WA_AI_MILITARY_DEFAULT_FRONT_posture.txt`).

---

## 10. Scripted-landing invasion freeze (scripted support layer)

When a country **executes** a WA-scripted amphibious landing, AI-planned naval invasions are suppressed
across that country's whole faction for 90 days, so the scripted operation is not diluted by the engine
opening a competing beachhead at the same time.

| Piece | File |
| --- | --- |
| Switches, window length, macro-theatre definitions (control panel) | `common/scripted_triggers/WA_AI_LANDING_triggers.txt` |
| Marker (stamps the freeze faction-wide) | `common/scripted_effects/WA_AI_LANDING_effects.txt` |
| Call site | `common/scripted_effects/WA_AI_DIVISION_CREATOR_effects.txt`, inside `WA_AI_DIVISION_spawn_invasion` |
| Consumers (Default layer) | `common/ai_strategy/WA_AI_MILITARY_DEFAULT_INVASION_landing_freeze.txt` |
| Probe | checklist R44, `WA_TLM_r44_freeze_*` (telemetry doc §5) |

**The marker is generic, and that is the whole point.** All ~90 scripted operations in
`events/WA_AI_invasions.txt` - Weserübung, Beowulf, Mercury, the entire Japanese Pacific opening, Torch,
Husky, Avalanche, Shingle, Neptune/D-Day, Dragoon, Watchtower, Downfall - execute through the single
scripted effect `WA_AI_DIVISION_spawn_invasion`, so the freeze is stamped once, there, with no
per-operation wiring and no reference to a date or a country tag. A rule keyed on D-Day specifically would
be exactly the historical-path-only behaviour `AGENTS.md` design principle 1 forbids.

**Execution, not enablement.** An `ai_strategy` block cannot set a flag, and a landing's `enable` turning
true is not the same event as a landing happening - every operation re-fires itself every 7 days until its
preconditions hold, so "enabled" is true for months before anything lands. `spawn_invasion` is the only
place that knows divisions have actually been created on an enemy beach. The call sits inside that
effect's existing `has_relation_modifier` guard, which collapses a multi-wave operation into one stamp per
(invader, target, 14 days).

**The suppression lever is `invasion_unit_request`, and the choice is forced.** Of the three
INVASION-domain types, `naval_invasion_focus` is a boolean priority rather than a brake; `invade` is keyed
per target country, which cannot express "not in this theatre" (Germany and Japan each span several
theatres, so an `invade` freeze is either an enumeration that goes stale or a blanket); and
`invasion_unit_request` is the only one accepting a geographic scope (`documentation.info section front_unit_request / invasion_unit_request` -
`tag` / `state` / `strategic_region` / `area` / `country_trigger` / `state_trigger`, tested against the
invasion **target**) and the only one that throttles what an invasion order may request rather than which
country looks attractive. `state_trigger` acceptance on this type is established in-repo -
`WA_AI_MILITARY_DEFAULT_FRONT_aifc.txt:442`.

**Value is -200, deliberately.** The engine says only that the value "will be added as a factor over
regular requests" (`documentation.info` section `front_unit_request`) - **it states no base**, so "-200
floors the request at zero" is ASSUMED, not measured (the base-of-100 wording came from the unrelated
`unit_ratio` section). On that assumption -200 floors the
request at zero - the same magnitude `WA_AI_MILITARY_INV_freeze_when_home_threatened` uses for the same
job. Staying at -200 rather than -2000 is load-bearing: `WA_AI_MILITARY_ALLIES_dday_prep_INVASION` puts
+1000 on states 15 and 1016 while it assembles Normandy, and Anzio (1944.1.21, europe) lands inside that
prep window. At -200 the boosted beach still nets +800; a -2000 blanket would flatten a deliberate
Faction-layer plan. **A scripted operation that names its own beach must outrank a generic brake.**

**Theatre-scoped by default, blanket one switch away.** The freeze is split into two macro-theatres by the
landing state's continent (WEST = europe + africa + middle_east, EAST = asia + australia; the Americas
deliberately map to neither). `is_on_continent` rather than strategic regions, because WA replaces the
whole region table and region ids are a documented source of wrong claims. Setting
`WA_AI_LANDING_freeze_is_faction_wide` to `always = yes` gives the literal faction-wide form and switches
the two theatre blocks off, so the modes never stack.

The measurement behind that default: `WA_KDE_AI_effects.txt` schedules **17 USA scripted landings in 1944
alone** plus 9 in 1945, and the largest gap between two consecutive Allied landings in 1944 is **89 days**.
A 90-day blanket freeze would therefore hold the Allied faction frozen **continuously from 1944.1.21 into
1946** - a two-year lockout on AI invasion planning, not an occasional stall. Splitting by theatre is what
keeps D-Day from freezing the Pacific.

**Superseded on the same change:** `AI_naval_invasion_fix` in `common/decisions/z_WA_ai_fixes.txt` - a
USA/ENG-only, 1944.2.1-1944.3.15 hard-dated decision whose payload `naval_invasion_capacity = -50` its
author believed dead. It is not dead (the modifier is live in 1.18.0), which means it had been zeroing
both countries' invasion capacity - Pacific included - for ~40 days every campaign. Removed; the removal
comment in that file carries the full reasoning and the behaviour delta.

**Organic invasions after a landing** (§27): the freeze above brakes a SECOND beach; the beachhead
itself is rushed by a FRONT order (R4), which the freeze does not touch. Engine-planned landings get
their own per-country freeze (R2) and never stamp this scripted one.

---

## 11. Italian theatre - geography-gated home defence and ally guard (Fix 96, 2026-08-17)

Campaign `0edbc955` (Oct-Dec 1943): mainland Italy fell to 7-12 Allied divisions because 0-3 Italian and 0-2 German
divisions stood on it. Every rule of the theatre keyed on a tag, a date or an event - the ITA/ITL Libyan controller lists,
`date > 1937/1938`, `tag = RIT` always-on, `has_war_with = ITA`, `is_in_faction_with = ITA`, `country_exists = RIT`, and
Germany's `GER_fall_achse_prepared` flag (stamped 60 days after `ita_armor.893`, i.e. after the fall) - and none asked the only
question that generalises: **who owns this soil, and is an enemy standing on it?**

| Piece | File |
| --- | --- |
| Tag-free triggers (control panel) | `WA_AI_MILITARY_triggers.txt`: `WA_AI_MILITARY_is_italian_homeland_power` (owns AND cores any of the 15 mainland + Sicily states - Sicily/south included because the Fall Achse transfer can leave the co-belligerent ITA owning nothing north of Naples), `_italy_homeland_invaded`, `_italy_home_threatened` (invaded, or owned island / Adriatic-gate ground enemy-held - Sardinia, Corsica, Dodecanese, Istria, Primorska; not Albania/Zadar - or both shores of the Sicilian strait enemy-held: Tunisia 458+1061 AND Malta 116; never a lone pre-war holding), `_ally_italy_at_war` / `_theatre_threatened` / `_invaded` (walk `any_allied_country` AND `any_subject_country` - the RSI is a German subject, never a faction member), `_allied_with_` / `_at_war_with_italian_homeland_power`, `_libya_bridgehead_held` (own / subject port; an ally's port only while an enemy holds East Egypt or Tunisia - so ENG's Libya is not the co-belligerent's bridgehead), `_ethiopian_war_finished` (no Italy is in a colonial ETH war fought against no major; evaluated over `any_country` so allies read the same answer) - **Fix 108 (2026-08-19)** moved the three `war_against_ENG` blocks (FRONT `garrison = -5000`, DIPLOMACY `force_defend_ally_borders`, NAVAL air weights) onto it: they were gated on `NOT = { has_war_with = ETH }`, which a liberated co-belligerent Ethiopia holds false forever |
| Owner (Region layer, whichever tag is an Italy: ITA on either side of its flip, RIT, a civil-war Italy) | `WA_AI_MILITARY_REGION_ITALY_THEATRE.txt` (floor / threatened buffers + `area_priority`; **Fix 111 (2026-08-19)** added `order_id = 9615`, state 1 Corsica, ratio 0.03 to the floor tier - the belt island `_italy_home_threatened` reacts to losing while no buffer had ever placed a division on it, covered only by an engine area-defence order that Fix 108 removes), `WA_AI_MILITARY_REGION_ITALY_FRONT.txt` (`front_unit_request` +200 on 238/23/21 and careful `front_control` while invaded). Replaces `COUNTRY_RIT_FRONT` (deleted). Gates live in `enable`, never `allowed` - `allowed` is evaluated at country creation, before a released RIT owns anything |
| ITA periphery (Country layer) | `WA_AI_MILITARY_COUNTRY_ITA_THEATRE.txt`: independent rear-area buffers for Southern France and all seven Greek 1936 states plus Dodecanese (0.15). **Fix 110 (2026-08-19) split Southern France in two:** the Mediterranean shore {21 Provence, 22 Languedoc, 735 French Alpes} keeps `order_id = 9610` at 0.08 and no longer yields to a front (it is the anti-landing reserve), the six inland states move to `order_id = 9614` at 0.03 and keep the yielding semantics - the flat nine-state list put six divisions on five inland states and none in Provence on campaign 07270b64. **Fix 109 (2026-08-19)** added `order_id = 9613`, ratio 0.06, over the eastern Adriatic shore {736 Istria, 886 Primorska, 1022 Gorski Kotar, 163 Zadar, 908 Split} under the SAME Otranto gate as Albania, `subtract_fronts_from_need = no`; all five sit in strategic region 24, already inside `area = central_balkans`, so no ai_area was minted (the 72-definition budget is full). Albania has its own 0.10 buffer only while `WA_AI_MILITARY_otranto_closed_to_our_enemies` is false; that trigger tests Otranto's exact required provinces (11998 in Calabria / 11767 in Albania), rejects the `contested` case where their controllers fight each other, then requires for every Italian enemy that one controller is at war with it. This mirrors the adjacency rule: contested Otranto permits naval access, while an uncontested hostile side controller denies it. If a land front opens in one of these areas, its demand replaces rather than stacks with the rear reserve (`subtract_fronts_from_need = yes`). Cross-block `order_id` arbitration remains **ASSUMED**; the three sectors use distinct ids and are sized independently. |
| Owner's Africa effort (Country ITA) | `WA_AI_MILITARY_COUNTRY_ITA_THEATRE.txt`: one +200 while a Libyan port is held and home is safe, +50 when threatened, -200 when no port is held or the mainland is invaded (three stacked +200s and the "all four Libyan states lost" switch are gone); the R13 pair aborts on the geographic threat instead of `surrender_progress` |
| Ally guard (Faction AXIS) | `WA_AI_MILITARY_FACTION_AXIS_THEATRE.txt` `AXIS_italy_theatre_guard_THEATRE` / `_invaded_THEATRE` (0.06 / 0.12 buffers on the 15 states, own order_id, `subtract_fronts_from_need = no`), `WA_AI_MILITARY_FACTION_AXIS_FRONT.txt` `AXIS_italy_theatre_guard_FRONT` (+150) and `AXIS_hold_italy_after_defection_FRONT` (at war with an Italy). Replaces GER `fall_achse_a/b/c`, `protect_our_weak_underbelly`, `frontline_requests_6` (deleted); the Fall Achse political chain is untouched |
| Allied side | `avoid_italy_overstack(_after_flip)`, `italy_cobelligerent_support_FRONT`, `ENG_war_against_ITA_3_DIPLOMACY` (gated `ally_italy_at_war` - the commitment starts the day the co-belligerent fights, not at the first lost state), `USA_sicily_push`, `ALLIES_sicily_push_FRONT` re-gated on the same triggers; the date-boxed Husky family is out of scope |
| Probe | checklist R61, `WA_TLM_r96_italy_*` (telemetry doc 5) |

**Never gate an Italy rule on `tag = ITA/RIT`, `has_war_with = ITA` or `is_controlled_by = ITL`**:
the 1943 flip keeps the ITA tag, RIT is a released tag, and ITL is annexed the same tick.

**All triggers are PREV-relative from the state scope, not ROOT-relative**, because `_ally_italy_theatre_*` evaluate them inside `any_allied_country` / `any_subject_country` from another country's scope. The AXIS guard tiers exclude the `at_war_with_italian_homeland_power` case (the `hold_italy_after_defection` block owns it) so the two never stack. Post-code review 2026-08-17 (8 angles) found and fixed: 10-anchor set, ally-port bridgehead, subject RSI, flip window, peace-time floor, invasion-veto gates, Albania belt, Tunisia heuristic, ETH reader relativity. Every state list must match `WA_AI_MILITARY_AIR_theatre_contested_italy` (mainland 10 + Sicily 5). Ratios per state group: owner 0.10 / 0.20 (Sicily/south), 0.15 / 0.10 (mainland anchors), plus the ally's 0.06 or 0.12 - two armies, two pools. **They do not sum.** `put_unit_buffers` ratios are fractions of the country's whole army, and blocks sharing an `order_id` share one ratio (§4 note); the two Axis ally-guard blocks both carry `order_id = 9606` (`WA_AI_MILITARY_FACTION_AXIS_THEATRE.txt`). They are mutually exclusive by gate, so the live effect is unchanged - the arithmetic in the earlier wording was not the engine's.

---

### Greek reinforcements while Libya needs troops [ita-greece-africa]

| Question | Answer |
| --- | --- |
| Baseline | **DERIVED** From campaign `6a16d58d`, 4 of 33 Italian divisions in Libya and Egypt on 1940.10.1 appear on Greek orders in the next three monthly saves. Three reached Albania. The orders predate completion of the Greek focus. |
| Decision | **MEASURED** In `WA_AI_MILITARY_COUNTRY_ITA_FRONT.txt`, `WA_AI_MILITARY_COUNTRY_ITA_FRONT_greece_extra_units` keeps the focus and Greek existence checks. Italy forgoes the region 25 bonus of +75 while `WA_AI_MILITARY_should_ita_north_africa_offensive_units_front` requests +60. The same test covers any enemy holding the Egyptian anchors. Germany retains the old rule. |
| Release | **DERIVED** The bonus returns if the Libyan foothold is lost, the Egyptian enemy leaves, or home defence takes precedence, provided the Greek condition still holds. Plan execution and diplomacy retain their own original condition. |
| Limit | **ASSUMED** Normal demand can fill the Greek front from nearby divisions. Measure origins by division ID and verify that the Greek line is manned. The rule cannot specify where replacements come from. |

## 12. East Africa - a theatre, not a sink (Fix 97, 2026-08-17)

Campaign `0edbc955`: Italy lost the 1936 Ethiopian war, ITS never existed, and every East-Africa rule on both sides
keyed on `country_exists = ITS` / `tag = ITS` / a date - none fired. Region 17 (Eritrea/Ethiopia/Somalias) sat inside
`WA_AI_MILITARY_sink_africa_regions`, so ENG netted about -200 there against one +100 diluted over `central_africa`;
regions 380 (Sudan-South/Darfur) and 381 (Kenya/Uganda/Tanganyika) belonged to no ai_area at all. Italy parked 39/61
divisions in the AOI in 1940 (engine border-threat reflex against a neutral 40-division Ethiopia) and camped inside the
Sudan/Kenya out of supply for three years; the Allies never fielded more than one 4-6-division army per axis.

| Piece | File |
| --- | --- |
| Areas | `common/ai_areas/WA_AI_MILITARY_areas.txt`: `WA_AI_MILITARY_east_africa_regions` {17,217,380,381} (theatre pulls / brakes / contested area_priority), `_east_africa_corridor_regions` {380,381} (baseline-bearing subset - 17/217 already carry the central_africa baseline), sink alias without 17 (header sentence records why) |
| Triggers | `WA_AI_MILITARY_triggers.txt`: `WA_AI_MILITARY_AIR_theatre_contested_east_africa` (+ `_theatre_state_`), `_east_africa_theatre_contested`, `_east_africa_enemy_held` (AOI core), `_holds_east_africa_colony` (self / subject / ally-Italy owns-or-controls 550 or 559 - PREV-relative), `_east_africa_offensive_viable` (the north_africa pattern) |
| Allied side | `WA_AI_MILITARY_ALLIES_east_africa_contested_FRONT` (+150) / `_THEATRE` (+100, parity with the Commonwealth north_africa support) / `_exec_FRONT` (posture-gated; anchors = the colonial coast 550/559/268/269, minor bar > 4 states as in the posture calculus) - Faction, every Allies member; replaces the ITS/date `war_against_ITA_central_africa` family and the SAF/RAJ Country execs; RAJ keeps an "Asia first" -100 and an ITS-forced `conquer` block; ENG `africa_war_1` -50 (user decision), `africa_war_no_RAJ_*` deleted, `africa_war_2_*` DELETED (its `OR{...} AND NOT{...}` gate was X AND NOT X since the first authoring - never live; reviving it would triple-stack +200 north_africa) |
| Default | baseline +100 / non-African -90 on the corridor alias; the sinks that mean "stay out" (CAPS x3, COMINTERN x2, CO_PROSPERITY x2, AXIS minors) name the theatre alias explicitly; `naval_majors_global_balance`, `european_continental_majors_focus_landfronts`, `minors_home_first` and the `CORE_secondary_sink` caps do not (they also match ENG / SAF / RAJ - the countries the theatre is fought by); the `italy_ethiopian_war_active` exemption on the two CORE caps was removed with its reason |
| Axis side | `AXIS_abandon_east_africa_*` gated by `holds_east_africa_colony`, ITA `east_africa_garrison_THEATRE` (five states, region 17, see the static settings under `ita-aoi-front` below) and `ignore_neutral_ethiopia_DIPLOMACY/_FRONT` |
| Probe | none. Checklist R62 was retired early by owner decision (1 of 3) and its `WA_TLM_r97_ea_*` family was deleted with it on 2026-08-18. Re-instrument before scoring this theatre again. |

`NOT = { A B C }` is a **NOR** in PDXScript (see the lessons log) - the `africa_war_2` gate had been `OR{A B C} AND NOT{A B C ...}` since its first authoring. Post-code review (2 angles) fixed: minors/continental archetypes not re-adding the alias, the viable trigger's anchors and bar, THEATRE +100, RAJ conquer split, the buffer's `area`.

**Engine limit found by the owed boot test (2026-08-17, HOI4 1.19.2):** the effective global `ai_area` ceiling is 72 definitions. `default.txt` defines 67; the parent plus 4 WA aliases (71) booted, either new Fix 97 alias alone (72) booted, and both together (73) crashed with C0000005 in `ai_area.cpp` while strategy data loaded. Renaming the sixth alias, changing its regions, making them disjoint and disabling its readers did not change the result. Remediation: remove the unreferenced India alias; replace the custom Italy alias with the default `italy` area, which has the same {21,23} membership; replace the former Southeast-Asia sink area with `WA_AI_MILITARY_is_southeast_asia_sink_state` in its nine `front_unit_request` readers; spend that slot on the two-reader corridor baseline alias. Current `WA_AI_MILITARY_areas.txt` still has 5 definitions (72 total). This exact composition passed AI-strategy and on-action loading with no related `error.log` entry or crash report. It preserves the independently addressable four-region theatre, corridor baseline and colony buffer. `tests/wa_ai_military_strict_parity.txt` encodes the state-scope assertion for one state in each of regions 142/167/196/260/340 plus a Northern-France rejection; the bundle still needs an in-game test run, and campaign R62 owns the remaining area-vs-state-trigger aggregation risk. Re-test the 72/73 boundary after engine upgrades.

---

**Fix 132 (2026-08-21, campaign `8c0fea4c`, checklist R93) - occupying the AOI is not expelling the
colonial power.**

`WA_AI_MILITARY_east_africa_theatre_contested` was a one-line alias of
`WA_AI_MILITARY_AIR_theatre_contested_east_africa`, whose enemy limb is
`<state> = { CONTROLLER = { has_war_with = ROOT } }`. MEASURED on `8c0fea4c`: at **1941.4.28** every AOI
core state was held by ENG or ETH, so the verdict read FALSE and the whole Fix 97 Allied family fell on
`abort_when_not_enabled` that day - while ITS still existed, was still at war, and still **OWNED** 550
Eritrea and 559 Italian Somaliland. The Allies had 11 divisions in the theatre, five of them RAJ with no
order at all. **Four weeks later Italy held 12 divisions in 559, nine of them on a front order**, and the
state was Italian again; it took until September to undo.

The trigger now reads:

```
WA_AI_MILITARY_east_africa_theatre_contested = {
    OR = {
        WA_AI_MILITARY_AIR_theatre_contested_east_africa = yes
        AND = {
            WA_AI_MILITARY_east_africa_not_pacified = yes    # enemy HOLDS ... or still OWNS
            WA_AI_MILITARY_east_africa_side_present = yes    # and we stand there
        }
    }
}
```

`WA_AI_MILITARY_east_africa_not_pacified` is the existing enemy-holds test OR
`<550 559 268 269 271 909 910> = { OWNER = { has_war_with = ROOT } }`. `OWNER` is a state-scope target
documented in the 1.19.2 install (`documentation/effects_documentation.md`, "Supported Targets: THIS,
ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL") and already used elsewhere in the mod.

**Two triggers deliberately NOT widened.** `WA_AI_MILITARY_AIR_theatre_contested_east_africa` itself is
also read by `WA_AI_build_theatre_air_bases`, and widening it there would keep building East-African
airfields after the campaign is won. `WA_AI_MILITARY_ethiopian_war_finished` gates RAJ's Kuwait guard
and Italy's `protect_periphery` blocks and answers a different question - has the colonial WAR ended,
not has the colonial POWER been expelled.

**Consumers, all Allied-side** (grep, 2026-08-21; the `ENG_east_africa_delegated_FRONT` entry became
the exemption term inside the contested block on 2026-08-25):
`WA_AI_MILITARY_ALLIES_east_africa_contested_FRONT` / `_exec_FRONT`,
`WA_AI_MILITARY_ALLIES_east_africa_contested_THEATRE`, `WA_AI_MILITARY_RAJ_kill_ITS_DIPLOMACY`,
`WA_AI_MILITARY_RAJ_east_africa_available`, and `WA_TLM_core` (write-only). The widening therefore moves
exactly one side's behaviour, which is the intent. R93 has a mandatory RELEASE leg for the same reason:
a gate that never lets go is not a fix.

---

**[aoi-border-garrison] (2026-08-27, campaign `15176ce6`) - the abandon brake stops at the colony's own
region, and the garrison stands on the border, not the ports.**

MEASURED on the BHU run, 1940.9/1940.10: at Italy's war entry ITA held 9 divisions in the AOI, **9/9
inside the `put_unit_buffers` order pinned to {550,559}** (the two port states), with **zero front
orders in East Africa on either side** - ITS, the tag owning the AOI, defended under engine garrisons
only. Oromia/Somali/Amhara fell in two months; British Somaliland was never attacked. Cause: the Fix 97
abandon family braked the whole theatre alias {17,217,380,381}, including region 17 - the colony's own
region - so no defensive front could form or draw on the buffer (`area` = {17} allows the draw, but
there was never an order to do the drawing).

Three changes, none a counter-bid (per the 2026-08-25 ruling: gate in `enable`, never compensate):

| Piece | Change |
| --- | --- |
| `AXIS_abandon_east_africa_FRONT` | `-100` now targets `corridor_regions` {380,381} + `strategic_region = 217`; region 17 exempt for the whole family. 217 keeps only this FRONT brake (`area_priority` cannot address a bare strategic region) |
| `AXIS_abandon_east_africa_THEATRE` | `-200` retargeted to `corridor_regions`; new twin `_colony_THEATRE` carries `-200` on `colony_regions` {17} gated `NOT = { WA_AI_MILITARY_owns_east_africa_colony }` - allies (GER) keep the brake on 17, the owner-defender (ITA direct, ITS, RIT) is exempt |
| `ITA_east_africa_garrison_THEATRE` | buffer `states` widened {550,559} → {550,559,271,909,910}: the 0.10 garrison spreads over the whole colony including the inland border states (all five verified in region 17 against `map/strategicregions`, 2026-08-27) |

New triggers (`WA_AI_MILITARY_triggers.txt`): `WA_AI_MILITARY_owns_east_africa_colony` (self or own
subject holds 550/559 - deliberately NO faction limb, unlike `holds_east_africa_colony`) and
`WA_AI_MILITARY_AXIS_abandon_east_africa_family_gate` (the family's three identical inline `enable`
blocks extracted verbatim; FRONT/THEATRE/colony_THEATRE/DIPLOMACY all read it). The DIPLOMACY member
(`dont_defend_ally_borders ITS`) is per-ally and region-blind - untouched.

Ally leg (the FRONT exemption is family-wide, the THEATRE exemption is owner-only): GER at war reads
region 17 at FRONT 0 / area_priority −200 −90 frame = strongly negative, so no ally pull into the AOI.
ASSUMED, open until the campaign probe: whether the engine attributes the AOI border front to region 17
(R62 attribution risk) - if it attributes it to the enemy-side region the FRONT exemption is inert and
behaviour falls back to today's, minus nothing. Verification owned by the `aoi-border-garrison` subject
in WORK.md (owner `imgui show ai-strategy` on ITA/ITS + campaign probe; §12's R62 telemetry was retired
- re-instrument before scoring).

---

**[aoi-border-garrison] second leg (2026-08-27, owner report on the exemption's hole) - the colony is
prepositioned, then fights CUT OFF.**

The exemption above removed every negative on region 17 for the owner, so once at war the border front
requested units from the global pool and the engine shipped them from Europe past the Allied navy
(owner report; ITA in the AOI grew 9 → 11–23 across `24933fb9`). The engine never refuses such a
route on naval superiority alone: `MAX_ALLOWED_NAVAL_DANGER = 80` while complete enemy superiority
contributes at most `TRANSFER_DANGER_HOSTILE_SHIPS = 50` (install `00_defines.lua:2684-2685`), and WA's
own `05_defines.lua` makes transit 4× less punished (`NAVAL_TRANSFER_DAMAGE_REDUCTION` 0.0625) and
4.5× faster (`NAVAL_TRANSFER_BASE_SPEED` 27).

Three pieces, all keyed on the new control-panel trigger
`WA_AI_MILITARY_east_africa_sea_route_hostile` (at war + an enemy controls Suez 923; releases when our
side takes the canal):

| Piece | Change |
| --- | --- |
| `ITA_east_africa_garrison_THEATRE` | ratio 0.10 → **0.20** (owner order): ~2× the prepositioned colonial army, filled in peacetime while the seas are open. ITA non-yielding buffer budget rises to 0.69, inside the E4c 0.75 cap |
| `AXIS_abandon_east_africa_owner_cut_off_THEATRE` (new) | the owner-defender's own −200 on `colony_regions` {17}, armed only while cut off — kills the theatre-level pull that shipped divisions in. Exclusive with `_colony_THEATRE` by construction (owns vs NOT owns); capital-outside-Africa term keeps ITS exempt; deliberately not under the family gate (cut-off is a physical fact) — but both new blocks DO carry the family gate's Italian-homeland-side OR-term (architecture review): the cut-off premise only holds for the Mediterranean-homeland side, and an Allied conqueror of the AOI must never inherit the brake or the Indian-Ocean avoid |
| `WA_AI_NAVAL_FACTION_AXIS_east_africa_cut_off_sea_lane` (new) | `naval_avoid_region` +1000 on Red Sea 100 / Gulf of Suez 323 / Gulf of Aden 308 / Arabian Sea 104 / West Indian Ocean 60, same gate — closes the lane in BOTH directions, which is also what stops the residual "pull the extras back to the mainland" risk of the −200 |

Positive control for the evacuation fear: in `15176ce6` the −200/−100 brakes were armed on 17 and the
9 buffered divisions never left the AOI - `put_unit_buffers` pins its ratio regardless of
`area_priority`. ASSUMED, stated: whether `naval_avoid_region` gates division naval TRANSFERS (and not
only fleet missions) is undocumented - the EAI comment ("prevents generic strategies from selecting
this as an invasion target") suggests it reaches beyond missions, unverified; and whether −200 alone
(FRONT exempt) still lets the border front be manned from the local buffer has never been observed
with the front forming (in `15176ce6` both brakes were on and no front formed; in `24933fb9` neither
was). Both are the campaign probe's job.

---

### Italian prepositioning and defence of the colonial border [ita-aoi-front]

| Question | Answer |
| --- | --- |
| Baseline | **MEASURED** In `6a16d58d`, Army 9 had 10 Italian divisions on area defence on 1940.6.1. **DERIVED** The July and November saves contain no local Italian front order. |
| Before entry | **MEASURED** `autosave.hoi4`, session 2372, 1940.6.1.2, had 20 Italian divisions on fronts, 9 more in reserve and 10 separate ITS divisions. **DERIVED** Even the fronts alone exceeded floor(68 × 0.25) = 17. |
| Garrisons | **MEASURED** In `WA_AI_MILITARY_THEATRE_gate_triggers.txt`, Italian reserve 9607 is disabled during preparation and war whenever the non-capitulated subject ITS controls any of the five states. Otherwise it asks for 0.20, shared with the local fronts. `WA_AI_MILITARY_ITS_release_garrison_FRONT` writes `garrison` −5000 on ITS in the same window, because ITS kept 3 of 10 divisions on its own area defence in trial 1. **MEASURED** It empties an order that already exists: 5 of 10 ITS divisions on area defence in `1940.2_Feb`, 0 in trial 2. |
| Static trial | **MEASURED** `front_unit_request` −35 in region 17, read by Italy through `WA_AI_MILITARY_should_cover_east_africa_colony`. Trial 1 (session 2275, 1940.6.1) and trial 2 (session 1762, 1940.6.8) each gave 19 Italian divisions of 69 in the colony plus 1 inbound. The owner accepted about 19 in total, which replaces the 25% cap. Trial 2 put 8 of them opposite French Somaliland, where FRP has no army, so trial 3 adds −65 on state 268 while ITS holds the colony and 268 stays foreign with no massed army (`WA_AI_MILITARY_should_ita_leave_french_somaliland`). |
| Calibration | Use owner-run saves to check the target of about 19 divisions. Count distinct Italian-owned divisions present in 550/559/271/909/910 across all orders, including idle units. Divide by the Italian-owned fielded army. Exclude ITS and record inbound transports separately. Compare the same dates and agree on the next adjustment from the order breakdown. |
| Border defence | **MEASURED** `WA_AI_MILITARY_should_defend_east_african_subject` in the DIPLOMACY gates requires the Italian homeland power, the initial Ethiopian war finished and a non-capitulated ITS subject controlling at least one of the five states. In peace it uses the staging window. Any Italian war keeps it open, whether ITS has joined or not. The same decision enables Italy's +500 commitment and disables the Axis refusal to defend ITS. |
| Entry | **DERIVED** The commitment no longer drops between the Italian and the ITS declarations. Reserve 9607 and the commitment read the same ITS observation, so a capitulated, independent or absent ITS brings the reserve back. With the buffer gone, only the commitment holds the army there once Suez is hostile and region 17 carries −200 `area_priority`. Check both directions of sea traffic after entry. |
| Other setups | **DERIVED** Direct administration needs no subject commitment. An unrelated ally receives no exemption. The original staging window, adjacent-region penalties, hostile-Suez theatre penalty and sea avoidance remain in place. |
| Verification | **ASSUMED** Fronts stay staffed and the physical share stays within 25%. Run `event wa_ita_africa.1 ITA` from another country and expect `reserve-percent=0 defend-ITS=1 ignore-ITS=0 colony-trim=1 ITS-no-garrison=1`. Check actual orders with `plans.py ITA,ITS` using `--where`, `--oob` and `--fronts`. |

**[east-africa-stand-down] (2026-08-31, campaign `5ee2d112`) - the faction-wide conquest drive
retires against a rump.**

MEASURED on the BHU run: ENG→Eritrea and USA→Eritrea engine naval-invasion orders stayed live 18
months (1941.12.19→1943.6) against a 1-2 province ITS remnant, and were the faction's ONLY invasion
orders at 1942.9 and 1943.6 — while Egypt fell to Italy and 11 Allied tags held 34-52 divisions in
East Africa against a 4-8 division Axis rump. The anglo-major `conquer ITS 500` + `contain ITS 200`
block (`WA_AI_MILITARY_ALLIES_war_against_ITA_central_africa_DIPLOMACY`) had no release short of
annexation: its gate read only `country_exists` / `has_war_with` / `east_africa_enemy_held`.

The gate now also requires `WA_AI_MILITARY_east_africa_enemy_is_substantial`
(`WA_AI_MILITARY_triggers.txt`, with the East-Africa family): at least 2 of the 7 AOI core states
enemy-controlled, OR one enemy massing more than `@WA_AI_EA_RUMP_ARMY_BAR` (8) divisions in the
theatre. Strength is PER ENEMY — `num_divisions_in_states` cannot sum across countries; the
realistic AOI population is ITA/ITS only (GER is barred by the §12 abandon brakes), and a split
force that matters re-arms the territorial limb when it retakes a second state. The Fix 132
scenario stays covered: 12 divisions massed in one state read substantial, so the drive holds
through a counter-landing.

**[east-africa-proportionality] (2026-08-31, owner order) — the faction-wide +150 retires too.**
Supersedes the division of labour above (which reserved the contested_FRONT family at full pull for
the mop-up): that reservation assumed the mop-up needed the mass, and `5ee2d112` refuted it — 34-52
Allied divisions sat on a 4-8 division rump for 14 months, and the blocker was the never-executed
Massawa assault, not division count. `should_allies_east_africa_contested_front` now also requires
`east_africa_enemy_is_substantial`. Mop-up carriers at the stood-down state (net front_unit_request
on the alias): RAJ delegate **+100** (own Country gate), committed minors **+60**, fit uncommitted
members 0 (exec front_control untouched, fronts still execute), sink-armed members **−100** — they
used to net +50 through their own sink, so the tier change also closes that leak. Boundary walk:
at the 2-state / 9-division crossing the +150 aborts in one evaluation and re-arms on a second
state retaken or >8 divisions massed by one enemy; cost per crossing is ASSUMED (engine
re-request semantics of an aborted `front_unit_request`, never measured) and probe-owned. The
`east_africa_theatre_contested` OWNER limb keeps its rump hole (separate subject — it gates
presence, no longer mass). Flap t-walk and the multi-rump probe (several enemies each ≤ 8
divisions summing higher read as rump) live in WORK.md `east-africa-proportionality`; ASSUMED
(engine boundary, probe-owned): removing `conquer`/`contain` actually retires the standing engine
invasion orders.

## 13. The 1936 Ethiopian war - AI Italy attacks the mission's states, on every aggressive rule (Fix 98, 2026-08-17)

Campaign `0edbc955`: Italy lost the war by the `ETH_push_into_ethiopia_mission` timeout (100 days from 1936.5.1; success =
control of BOTH 910 Amhara AND 909 Somali) while winning 17:1 - the AIFC sector anchored on Addis (271) and drained the
Somali armies toward Oromia. The only execute block (`crush_ethiopia_1`) was `date < 1937.1.1` + rule ∈ {DEFAULT,
FASCIST_HISTORICAL}: FASCIST_ALTERNATE / RANDOM had no execute vs Ethiopia before 1937, nobody after 1938.

| Piece | File |
| --- | --- |
| Rush for the whole war on every rule except DEMOCRATIC / MONARCHIST | `WA_AI_MILITARY_COUNTRY_ITA_{FRONT,THEATRE,DIPLOMACY}.txt` `crush_ethiopia_1_*` (crush_ethiopia_2 merged) |
| Objective steering | `WA_AI_MILITARY_ITA_ethiopia_mission_objectives_FRONT` - `# aifc-tuning:` `force_concentration_target_weight` 909/910 +80, 271 -60, `front_unit_request state = 909/910` +50, while either mission state is still Ethiopian. Steering *where* the AI attacks is AIFC's job (ECONOMY rule 6); `front_control state =` only selects which orders a mode applies to and would have been a no-op |
| DEM/MON slow path | unchanged except the 16-17 May hole (`end_the_struggle` `date > 1936.05.15`) |
| Not touched (user decisions) | the mission timers / ETH acceptance / dead BBA events; supply ideas or cheats |
| Probe | checklist R63, `WA_TLM_r98_eth_both_*` |

Open item found on the way: on `0edbc955` every `wa_ai_aifc_*_ref` array (GER, SOV, ENG, ITA) reads `-10737.4x`, an unresolved
token, so the DEFAULT aifc block's `state_trigger is_in_array = { FROM.FROM.WA_AI_AIFC_sector_*_ref = THIS.id }` pairs may
have been inert campaign-wide - the sector was computed, the engine-side weighting may not have followed. Separate diagnosis.
**A route that avoids the question entirely:** both `force_concentration_front_factor` and
`force_concentration_target_weight` document `tag` / `state` / `strategic_region` / `area` /
`country_trigger` alongside `state_trigger` (`documentation.info` sections for the two types). The
encoded `*_ref` array is a workaround for a targeting limitation these types do not have. Whatever the
diagnosis concludes, a `country_trigger` route needs no scope reference to resolve.

---

## 14. The Axis Tunis bridge - garrison a Tunisian port when an enemy lands behind the African front (Fix 99, 2026-08-17)

Campaign `0edbc955` (Nov 1942 - Jun 1943): Torch landed 1942.11.8, Case Anton handed Tunisia 458/1061/665 to Germany within
days, and not one German division ever stood in Africa (252-263 divisions, 0 in Africa/Sicily in every save); a French division
walked into Tunis ~5 weeks later. No Axis block named a Tunisian state as a destination, no Axis trigger read Algeria (only the AIR
contest trigger did), Germany's post-Barbarossa net on the 7-region `north_africa` blob was area +20 / `front_unit_request` -175
(`war_with_soviets_2` -75, `africa_is_lost` -100 on a `date > 1942.10.1` + Suez calendar), and `libya_bridgehead_held` had no
Tunisian term, so a Tunis-only foothold read "no bridgehead" and armed Italy's -200 abandon.

| Piece | File |
| --- | --- |
| Triggers (control panel, PREV-relative) | `WA_AI_MILITARY_triggers.txt` Fix 99 section: `WA_AI_MILITARY_tunis_bridge_held` (own side controls 458 or 1061), `_maghreb_enemy_landed` (enemy controls an Algerian/Moroccan anchor - the AIR contest lists), `_tunis_bridge_contested` (at war ∧ held ∧ landed - THE gate), `_african_shore_port_held` (Libyan four + Tunis + Bizerte; sibling of `libya_bridgehead_held`, which stays the gate of everything that needs LIBYAN ground). One "our side": self / subject / faction ally / `has_war_together_with` - the last term makes a subject of an ally (ITL) count |
| Area | `WA_AI_MILITARY_areas.txt` `WA_AI_MILITARY_tunisia_regions` {329} - the buffer's `area` (orders that may draw on it) and the pull's key |
| Faction AXIS | `WA_AI_MILITARY_FACTION_AXIS_THEATRE.txt` `AXIS_tunis_bridge_THEATRE` (`put_unit_buffers` 458/1061/665, ratio 0.05 ≈ 13 divisions on the 1942 Heer = 5th Panzer Army, order_id 9608, `subtract_fronts_from_need = no`), `WA_AI_MILITARY_FACTION_AXIS_FRONT.txt` `AXIS_tunis_bridge_FRONT` (`front_unit_request strategic_region = 329` +200 - offsets the blob's -175 on the Tunisian front only). Gate: `is_axis_member` ∧ `can_open_secondary_fronts` ∧ NOT `home_threatened` ∧ NOT `italy_homeland_invaded` ∧ `tunis_bridge_contested`; releases when Tunis and Bizerte are lost or the Maghreb is cleared |
| Country ITA | `africa_pull` / `_reduced` / `abandon_north_africa` re-pointed to `african_shore_port_held` (+ 459/460 in the pull's enemy list); `protect_libya`, the R13 pair, the NAVAL air weights and `ita_armor.915` deliberately KEPT on `libya_bridgehead_held` (they need Libyan ground) |
| Country GER | `africa_is_lost_FRONT` / `_DIPLOMACY` re-gated `has_war ∧ NOT african_shore_port_held` (was the vanilla-inherited post-El-Alamein calendar; historical walk in the block header: arms 1939.9 inert, releases 1940.6, held through Torch, arms when Tunis + Libya are gone). `GER_focus_on_north_africa_*` (`NOT has_war_with = SOV`) untouched by decision; `GER_ignore_invading_these_countries_FRONT` (no Axis invasion order into north_africa) untouched - the bridge is held by sea-lift into an own port, not re-conquered |
| Probe | checklist R64, `WA_TLM_r99_tunis_*` (v23) |

Bounded claim (t0 Torch+Anton day 0-5 trigger true / t1 day 7-14 assignment + embarkation / t2 day 21-35 garrison before the ~day-35-50
walk-in): t1 is a hypothesis about the engine's sea-lift cadence whose only precedent is ENG's Egypt/Malta buffers under naval supremacy -
R64 leg 1 is its falsifier. Residual: an enemy-controlled strait leaves the buffer unfilled; nothing re-conquers a lost Tunis. Two engine
assumptions: the custom ai_area in `put_unit_buffers` `area` passed AI-strategy/on-action loading in the 2026-08-17 F9 boot;
campaign R64 must still prove that the buffer draws correctly and that a region-keyed `front_unit_request` sums with an area-keyed
one on the same front. Rejected alternative, recorded: a scripted Axis spawn into Tunis mirroring Torch (Option Q of the
design note) - historical-mode-only behaviour and a divisions-from-nothing spawn on the Axis side; kept behind a campaign result.

---

**Fix 133 (2026-08-21, campaign `8c0fea4c`, checklist R94) - the bridge on an ALLY's ground, and the
Italian tier.**

MEASURED at 1942.11.21: Tunis 458, Bizerte 1061 and Gabes 665 all read owner GER, controller GER. Italy
fielded **107 divisions** and had **one** in Tunisia, on a buffer order; `plans.py ITA --fronts` returns
only Army 14 and Army 15, both on Marsa Matruh / the Libyan plateau, and **no order of any kind touches
Tunisia**. Germany had none in Africa at all. By 1943.3.22 all three states read controller FRA.

The gate was never the problem - `WA_AI_MILITARY_tunis_bridge_contested` was TRUE on that save (458 held
by GER, in faction with ITA; 459/460 held by FRA, at war with ITA since 1940.6.11). **The FRONT half was
inert.** `front_unit_request strategic_region = 329` sizes an EXISTING front, and on an ally's ground
Italy has no border with the enemy inside region 329, so the +200 weights nothing. Same class as the
inert `front_armor_score id = "ITL"` that Fix 119 deleted from the German file.

Two changes:

| Piece | What |
| --- | --- |
| `WA_AI_MILITARY_AXIS_tunis_bridge_defend_ally_DIPLOMACY` (new, `WA_AI_MILITARY_FACTION_AXIS_DIPLOMACY.txt`) | `force_defend_ally_borders target = WA_AI_MILITARY_tunisia_regions value = 200`, on the bridge gate plus "458 and 1061 are NOT ours or a subject's". The type whose documented job is a per-ally umbrella commitment rather than a front sizing. |
| `_tunis_bridge_THEATRE` split into `_italy_THEATRE` (0.15, order_id 9619) and `_other_THEATRE` (0.05, order_id 9608) | Gate-exclusive on `WA_AI_MILITARY_is_italian_homeland_power`. 0.05 was sized on the 260-division Heer; on Italy the same number asked for 5 and delivered 1. 0.15 x 107 is ~16, still under the 0.25 Italy reserves for Libya itself. |

`WA_AI_MILITARY_tunisia_regions` is an EXISTING alias and must stay one: the engine takes at most **72**
`ai_area` definitions across the replaced folder and WA sits at exactly 72 - the 73rd crashed with
`C0000005` in `ai_area.cpp`, boot-tested (see the header of `common/ai_areas/WA_AI_MILITARY_areas.txt`).

**Deliberately NOT added: a `front_control` executor on region 329.**
`WA_AI_MILITARY_ITA_north_africa_offensive_exec_FRONT` already writes `ordertype = front` on
`area = north_africa`, which CONTAINS region 329; a second writer on overlapping ground breaks the
per-area+ordertype exclusivity policy of section 4. If the DIPLOMACY writer works, the existing executor
runs the front; if it does not, a second executor would not have helped.

**ASSUMED, and it is the one unverified term of the fix:** that `force_defend_ally_borders` on an area
makes the front allocator adopt an ally's border inside it. The 1.19.2 install documents no
`force_defend_ally_borders` section at all; the reading comes from vanilla usage and from
`WA_AI_MILITARY_TYPES_REFERENCE.md`. R94 leg 1 is its falsifier, and the recorded next lever if it fails
is a heavier `put_unit_buffers` - the only type whose effect is measured in this repo.

## 15. Faction theatres - WA owns them now (2026-08-18)

`common/ai_faction_theaters` defines the engine's theatres: a named list of strategic regions,
an `ai_will_do` that decides how likely a faction member is to take it, and a `cancel` that makes
it abandon one. **WA did not replace the folder, so vanilla's file ran in every campaign.**

### Why that was not harmless

WA re-cut the strategic-region map - **383 regions against vanilla's 304** - and **reused ids for
different ground**. Vanilla region 239 is Alborz in Iran; WA region 239 is Northern France. Measured
2026-08-18 over the 223 region ids vanilla's 30 theatres name:

| Compared to what vanilla meant | Ids |
| --- | --- |
| identical province set | 14 |
| mostly the same | 76 |
| mostly different | 59 |
| **completely disjoint - the id was repurposed** | **74** |

Province ids themselves are stable (WA keeps all 13,414 vanilla provinces and adds 1,111), so the
damage is entirely in the region layer.

The engine resolves `theatre_distribution_demand_increase id = <state>` to "the theatre containing
that state" through the **live** region map, so the mismatch reached behaviour. WA's six writers of
that type, before and after:

| Writer | State | WA region | Theatre BEFORE | Theatre AFTER |
| --- | --- | --- | --- | --- |
| `ALLIES_committed_minor_theatre_boost_europe` (ex `CAN_theatre_boost_europe`, generalised by `[allied-total-commitment]`) | 15 Lower Normandy | 239 Northern France | `middle_east` / `persia` | `western_europe` |
| `JAP_theatre_boost_home` | 533 Tohoku | 377 N. Home Islands | none - inert | `japanese_home_islands` |
| `SOV_theatre_boost_finland` | 146 Viipurin Karjala | 326 S. Karelia | none - inert | `barbarossa_north` |
| `USA_theatre_boost_pacific` | 629 Hawaii | 349 Hawaii | none - inert | `central_pacific` / `us_west_coast` |
| `ENG` | 126 North London | 1 S. England | `western_europe` | unchanged |
| `ALLIES` | 447 Alexandria | 128 Egypt | `north_africa` (+`_uk`) | unchanged |

Two of six worked. **The resolution chain is DERIVED** - state to region to theatre is the only
mapping the engine documents, but nobody has watched the engine do it. The falsifier is a campaign
reading; until then treat the AFTER column as the intended target, not a measured one.

### What WA generates and what it does not

`tools/gen/gen_ai_faction_theaters.py` writes `common/ai_faction_theaters/ai_faction_theaters.txt`.
Every theatre's `name`, `ai_will_do`, `cancel`, `preferred_countries` and `can_skip_first_region`
are **vanilla's, verbatim** - only `regions = { }` is computed, as the WA regions covering the
province area the vanilla list covered (threshold: half the WA region's provinces inside it).
Result: 272 of WA's 383 regions now sit in a theatre, against 223 of 304 for vanilla.

Two rules the generator encodes, both engine facts:

- **The first region is a gate.** The engine will not create a theatre until its first region is
  available, unless `can_skip_first_region = yes`. The regions covering vanilla's anchor are emitted
  first, and the best cover of the anchor is force-included even below threshold - WA cut region 139
  South Africa wider than vanilla's, putting it at 0.47, and dropping it would have decapitated that
  theatre.
- **The area must be connected.** Measured on `map/provinces.bmp` directly, because the generated
  `WA_AI_MAP_province_connections` effect is a LAND pathfinding graph with no sea province in it and
  theatres mix land and sea. Detached regions are dropped unless vanilla named them too: vanilla's
  own regions carry stray high-id provinces (its `163-Amazonian Brazil` owns province 13353, the
  Scheldt in Belgium), which WA re-homed into 1-2 province regions, so one shared province scores a
  100% overlap and would drop Lake Ladoga into the Brazil theatre. Positive control: 29 of vanilla's
  30 theatres pass this test on the vanilla map - `north_sea_region` (Ireland) is the one that does
  not, and WA keeps that split rather than inventing a fix vanilla never had.

**Do not hand-edit the generated file.** Change the generator and re-run it from `tools/`.

### Nothing in a savegame can verify this (measured 2026-08-18 on `0bbc1f60`)

The before/after table above is **DERIVED**, and it has to stay that way: a save does not expose
faction theatres at all. Three readings, all from the same 1946.5 save:

| What the save holds | Reading |
| --- | --- |
| `theatres={ theatre={ id area={...} orders_group={...} } }` | **98 theatres, 98 areas** captured by a brace-matched walk. Area sizes: min 1, median 31, **max 140 provinces**. A WA faction theatre spans 5-23 strategic regions, i.e. many hundreds of provinces. These are army-side operational areas - each one carries the `orders_group` blocks of the armies working it. |
| `theater_group={ name="..." }` | **133 groups, 64 distinct names**: Europe 19, Asia 10, South America 10, Middle East 6, Africa 5, then auto-generated "British Theater 1", "Swedish Theater 1"... Continents and nationalities. **Not one matches an `ai_faction_theater_id`.** |
| the theatre ids themselves | `japanese_home_islands`, `north_africa_uk`, `central_pacific`: **zero occurrences**. The strings never reach the save. |

So the falsifier this section used to carry - "a campaign save shows the six theatres exist and carry
the extra demand" - **is not executable, and no rewrite of it is**. The indirect route is worse: the
remap's effect is extra unit demand on a theatre's fronts, which is confounded by every other demand
term in the engine.

**What IS verifiable, and was:** the file parses and its region ids resolve. HOI4 logs a complaint
for a malformed theatre or an unknown region, and `0bbc1f60`'s boot produced **zero** mentions of
`ai_faction_theaters` in `error.log`. That establishes the file is live and well-formed - not that
the mapping is right.

**Correctness of the mapping is a build-time property, not a runtime one**, and that is where it is
checked: `gen_ai_faction_theaters.py` verifies connectivity on the real province bitmap, force-includes
each theatre's anchor, and is positive-controlled against vanilla's own 30 theatres on the vanilla map
(29 of 30 connected; `north_sea_region`/Ireland is vanilla's own split). Re-run the generator and read
its warnings - that is the verification. Do not open a savegame expecting one.

### How it takes over from vanilla, and the one loose end

WA's file has the same relative path and name as vanilla's, so it overrides it file-for-file -
**ASSUMED**, that is standard HOI4 mod loading, not something verified this session.
`replace_path="common/ai_faction_theaters"` was also added to `descriptor.mod` as belt and braces
(it additionally deletes anything else vanilla might put in that folder in a future patch).

**`descriptor.mod` is in `.gitignore` and is not tracked**, so that line is a local change on one
machine. Whatever descriptor actually ships needs the same line adding by hand, or the folder rests
on the filename override alone.

---

## 16. Commonwealth defensive handoff (2026-08-19)

The British Country layer delegates three static defensive burdens to Commonwealth field armies,
but keeps a dynamically selected fallback. The delegate and ENG read the same availability trigger:
if that verdict becomes false, the delegate aborts and the matching British fallback becomes live.
Country identity is confined to `WA_AI_CONFIG.txt`; readiness is based on current war, army size,
controlled ground and home pressure rather than a focus, date or historical faction.

| Mission | Delegate live | ENG floor | ENG fallback | Delegate gate |
| --- | ---: | ---: | ---: | --- |
| British Isles | CAN `0.25` normally / `0.50` during an actual invasion | `0.10` | `0.25` | AI CAN-role country, >11 divisions, common war plus faction/subject/access relation with ENG, Britain held by ENG's side, no enemy on a Canadian core, no home-area neighbour at war with CAN and no war with USA |
| El-Alamein primary guard | SAF `0.25` on Marsa Matruh | see ladder | see ladder | AI SAF-role country, >4 divisions, common war plus access relation, Egyptian line active, Marsa Matruh friendly, no SAF home/border threat |
| El-Alamein support | RAJ `0.05` on Marsa Matruh | `0.05` if both live | `0.15` if exactly one lives; `0.25` if neither lives | AI RAJ-role country, >49 divisions, operational army, common war plus access relation, Egyptian line active, Marsa Matruh friendly, no enemy on a RAJ core and no home-area neighbour at war with RAJ |
| Kuwait | RAJ `0.05` | `0.02` | `0.08` | AI RAJ-role country, >29 divisions, operational army, common war plus access relation, Kuwait held by ENG's side **and the Gulf approach threatened (Fix 125)**, Ethiopian colonial war finished, no enemy on a RAJ core and no home-area neighbour at war with RAJ |
| **East Africa (Fix 124, 2026-08-21)** — an OFFENSIVE mission, the first of the family | RAJ `front_unit_request +100` on `WA_AI_MILITARY_east_africa_regions`, on top of the Faction `+150` | — | ENG returns to the Faction `+150` when the delegate is unavailable | AI RAJ-role country, >29 divisions, **delegate force floor** (controlled states + manpower, no 41-division/0.9-equipment brake — 2026-08-24, see below), common war plus access relation, the East-African theatre contested, **the Pacific quiet (`NOT pacific_threat_imminent`)**, no enemy on a RAJ core and no home-area neighbour at war with RAJ |

**Fix 124 — East Africa (2026-08-21, campaign `8c0fea4c`, checklist R85).** The first *offensive*
delegation of the family: the other three park divisions, this one sends them. **ENG's half was
rewritten on 2026-08-25**: the counter-bid `WA_AI_MILITARY_ENG_east_africa_delegated_FRONT` (`-75`,
then `-130` from 2026-08-24) is DELETED — `-130` saturated at `-100` per rule E2, leaving ENG at a
net `+50` on East Africa, **above a quiet Egypt's `+45`**, which is the arithmetic that lost Egypt
in the pre-Torch window of the `15176ce6` baseline (EA+Sudan 13→18 ENG divisions vs Egypt 7→4 at
the fall, 1940.8-9). The stand-down is now an **exemption term inside the Faction `+150` itself**
(`WA_AI_MILITARY_ALLIES_east_africa_contested_FRONT`): while
`WA_AI_MILITARY_commonwealth_east_africa_available` holds, the British mission owner is not pulled
at all — net **0** against RAJ's `+250`, correct under EITHER cross-area summing reading (a removal
needs no summing assumption; the counter-bid did). The fallback survives: delegate unavailable →
the term reads true again and ENG returns to the full `+150`.

**That `north_africa` net is CONDITIONAL since [commonwealth-handoff] (2026-08-24).** It is `+45` while
Egypt is clear (Faction `+75`, the `egypt_held` brake `-40`, `focus_on_land_War_in_north_africa` `+10`)
and **`+85` while an enemy stands on Egyptian soil**, when the brake stands down - it lives in
`WA_AI_MILITARY_COUNTRY_ENG_FRONT_north_africa_brake_egypt_held`, gated on
`NOT = { WA_AI_MILITARY_egypt_is_invaded = yes }`. **`WA_AI_MILITARY_ENG_africa_war_3_FRONT` and its
`_border_held` split are DELETED** (owner decision 2026-08-24): the `-20` peacetime-onward throttle is
gone unconditionally, and with the parent go its two `front_control` entries on the ITA / ITL fronts -
ENG's north-African fronts return to engine-default `ordertype = front` handling, which is a behaviour
change and not a bookkeeping one. The delegation's `-130` is NOT re-sized: its intent (Egypt outbids
East Africa) holds at both nets - the margin over East Africa's `+20` is 25 points while Egypt is clear
and 65 while it is attacked, the case the delegation was written for. **Both numbers
assume the engine SUMS `front_unit_request` entries sharing an `area`, which is unresolved** — see
`.claude/skills/wa-diagnosis/SKILL.md` technique 5 rule 3. Any retune of these values waits on that
question; the throttle split does not, because removing an entry works under either reading.
On regions 17/217 the `central_africa` `-50` of `africa_war_1` also applies (that alias contains
both), taking ENG to `-30` there under delegation. **The ENG half is the point** — without it the
delegate only adds divisions to Ethiopia and nothing is freed for Egypt.

**Deepening to `-130` (2026-08-24, campaign `eefaa9fc`, save 1940.10).** MEASURED: ENG held **40 of
62 divisions in East Africa + Sudan against 9 Italian**, and **3 in Egypt against 39** (Italy already
in Marsa Matruh) — at `-75` the East-African net (`+75`) still outbid Egypt (`+25`) 3:1. Two caveats,
both open: (a) **the delegation was OFF in that save** — RAJ (36 divisions, `WA_AI_fielded_eq_ratio`
0.6033) fails `WA_AI_MILITARY_army_still_operational` (bars 41 divisions / 0.9 equipment, calibrated
on major-power collapse data in `WA_AI_MILITARY_posture_triggers.txt`), so no readiness verdict of
the Commonwealth family armed, while the Faction `+150` still sent 16 RAJ divisions to East Africa
anyway — the delegate fights unready, only ENG's stand-down waits for paper readiness; (b) cross-AREA
ordering of `front_unit_request` values (Egypt `+45` beating East Africa `+20`) is ASSUMED engine
behaviour, same status as the §17 magnitude caveat — verification is the campaign probe on
`commonwealth-handoff` in WORK.md.

**(a) resolved (2026-08-24, owner decision "plancher léger").** The two ADD-force verdicts —
`WA_AI_MILITARY_RAJ_east_africa_available` and `WA_AI_MILITARY_RAJ_egypt_reinforcement_available` —
now read `WA_AI_MILITARY_delegate_force_floor` (controlled states + manpower + equipment
`constant:wa_ai_posture.delegate.min_eq` = 0.45, calibrated to the delegate population's healthy
~0.6 baseline rather than major-power collapse; `has_variable` reads absent as not-proven; each
verdict keeps its own `num_divisions` bar) instead of the full `army_still_operational` brake. The
`delegate.*` keys are deliberately separate from `alive.*`/`manpower.*` (advisory registry groups)
so retuning the collapse brake never silently moves the handoff. The three pure STAND-DOWN verdicts
(El-Alamein support/handoff, Kuwait guard, UK guard) keep the full brake unchanged: a weaker gate
there makes the guarded ground weaker (Fix 128 warning). The East-Africa verdict is ADD-force for
RAJ **and** stand-down for ENG in one sentence — the 0.45 equipment term is what keeps a hollow
delegate (30+ paper divisions, no equipment) from releasing ENG there. With RAJ's measured 1940 army
(36 divisions, equipment 0.60) both ADD verdicts now arm: RAJ bids `+50` on `north_africa` and ENG's
`-130` stand-down goes live. MEASURED at 1940.10: ENG had **37 of its 66
divisions (56 %) in the East-African theatre and 8 in Egypt/Libya**, while RAJ had **24 of 42 (57 %)
sitting in India**. The pull already reached RAJ (Faction `+150`) and its own `-100` Asia-first
suppression was not armed — the Indian army was *reserved*, not unasked, which is why Fix 123 is a
hard prerequisite and R85 cannot pass while R84 fails.

**Fix 123 — releasing the Pacific Commonwealth's home garrison (2026-08-21, checklist R84).**
`WA_AI_MILITARY_ARCHETYPE_minors_home_first` (`WA_AI_MILITARY_DEFAULT_FRONT_archetypes.txt`) gives
**every minor at war `garrison = +50`** — more engine area defence, not less. AST and NZL have no
`garrison` writer of their own, so MEASURED at 1941.6 they held **17 of 22 (77 %)** and **8 of 11
(73 %)** of their armies in area-defence orders while Japan was still neutral; RAJ held 17 of 40.
`WA_AI_MILITARY_ALLIES_pacific_quiet_release_garrison` (`WA_AI_MILITARY_FACTION_ALLIES_FRONT.txt`)
wrote `garrison = -5000` plus `+60` on `north_africa` and on the East-Africa alias for AST / NZL /
RAJ, behind `WA_AI_MILITARY_pacific_commonwealth_garrison_releasable`. **Superseded 2026-08-25 by
`[allied-total-commitment]` (§23): the release is now the Default-layer
`WA_AI_MILITARY_ARCHETYPE_committed_minor_releases_home` (any committed faction minor, not just the
Pacific Commonwealth), the `+60` direction pulls live on in
`WA_AI_MILITARY_ALLIES_committed_minor_join_africa`, and the Pacific term of the old verdict became
one branch of `WA_AI_MILITARY_home_theatre_threatened`.** The measurements below were taken on the
per-tag release and carry over: the mechanism (`-5000` over `minors_home_first`'s `+50`) is unchanged.

The switch is **`WA_AI_MILITARY_pacific_threat_imminent`**: a Pacific war is running, a Pacific
expansionist has a wargoal against us, is justifying one, or has completed a southward focus
(`WA_AI_CONFIG_MILITARY_pacific_offensive_posture`, which is where the focus ids live because focus
ids are tag-specific classification).

**`JAP_strike_south_doctrine` was in that posture list for one build and was removed on 2026-08-21.**
It is an army-branch *doctrine* focus, not a decision to attack, and it completes far too early to be
a warning: MEASURED on the retest, absent at 1940.6.24, complete by 1941.5.23, against a Japanese war
on Britain starting **1942.1**. Eight to twelve months of false alarm, during which this release and
the Fix 124 delegation were both held OFF and RAJ sat on 25–29 of its 40 divisions in India. What
remains is `JAP_strike_south` — the actual southward war focus — plus the wargoal pair, which is a
real intent signal rather than a doctrine purchase. `WA_AI_MILITARY_AST_japan_war` and
`WA_AI_MILITARY_RAJ_japan_war` read the same verdict and therefore arm later than they used to; that
is the deliberate trade and R84 leg 4 is its falsifier. It now also gates `WA_AI_MILITARY_AST_japan_war`,
`WA_AI_MILITARY_RAJ_japan_war` and `WA_AI_MILITARY_RAJ_unit_saving`, so the release and the
re-garrison are two sides of one verdict rather than three independent Japan tests.

**`garrison = -5000` is no longer an untested convention.** The paragraph below this table used to
say the force-off convention "is not documented by the engine and remains a campaign test" — RAJ is
its own control on campaign `8c0fea4c` and answers it: area-defence divisions read **14 / 17 / 16**
at 1940.10 / 1941.6 / 1941.12 with no `-5000` armed, and **0 / 3 / 2** at 1942.3 / 1942.6 / 1943.6
once the JAP war armed `WA_AI_MILITARY_RAJ_core_front_requests`, while the BUFFER count *rose*
17 → 21 → 25. **DERIVED**, rival explanation named: the switch coincides with Japan's entry, which
also opens fronts. The cross-section closes it without the date — on the single 1941.6 save, GER
reads 1 of 203 and ITA 4 of 84 (both carry `-5000`) against AST's 77 % and NZL's 73 % (neither does).
`garrison` is **Additive** (owner ruling 2026-08-21), so `-5000` over `+50` nets `-4950`; R84's first
fail-tell is the falsifier if that ruling is wrong.

**Fix 128 — the El-Alamein mission had a bar nobody could clear (2026-08-21, checklist R89).**
The support mission's verdict `WA_AI_MILITARY_RAJ_egypt_support_available` requires
`num_divisions > 49`. MEASURED on the retest of campaign `8c0fea4c`: RAJ fields **59** divisions in
June 1940, loses its BEF / Norway contingents with France, and runs at **40 / 40 / 42** at 1941.5.23 /
1941.6.10 / 1941.10.6 — so **the mission has never armed in any campaign**, and RAJ held **25 / 29 /
25** divisions in India while the entire Allied force on the Egyptian front was **13 / 13 / 15**.

**The bar was not lowered, and that is the point.** ENG's three-tier ladder reads the same verdict and
**stands down** when it is true (0.25 → 0.15 with one delegate → 0.05 with two). On the measured armies
lowering it would have taken ENG from 0.15×55 ≈ 8.2 to 0.05×55 ≈ 2.8 against RAJ's 0.05×40 = 2 — a net
**loss** of about 3.5 divisions at El Alamein, the opposite of the report. Fix 128 adds a **second
verdict**, `WA_AI_MILITARY_RAJ_egypt_reinforcement_available`, identical except `num_divisions > 29`,
read by the three RAJ writers that ADD force (`_FRONT_support_el_alamein` +50, `_THEATRE_support_el_alamein`
0.05, `_DIPLOMACY_defend_north_africa` 100) and by nothing else.

**Stated departure from the handoff invariant of this section:** between 30 and 49 RAJ divisions, ENG
does *not* stand down and RAJ reinforces anyway, so Egypt is deliberately double-covered. The change is
monotone in RAJ's army size — below 30 nothing moves, above 49 both verdicts are true and the ladder
behaves exactly as before — and there is no band where Egypt is weaker than it is today. R89 leg 3 is
the regression test for the split.

**Fix 125 — the Kuwait guard needs a threat (2026-08-21, checklist R86).**
`WA_AI_MILITARY_ENG_kuwait_guard_active` asked only "is ENG at war" and "do we hold 656", so the
mission ran from 1939.9 to the end of the war over interior allied ground: MEASURED, ENG held
1 / 1 / 3 / 4 divisions in Kuwait at 1940.10 / 1941.6 / 1942.6 / 1943.6 and RAJ never took the
delegated mission at all. The third term is `WA_AI_MILITARY_gulf_approach_threatened` — an enemy of
ENG on 291 / 675 / 1041 (Iraq), 413 (Khuzestan) or 292 (Nejd), or `ENG = { pacific_war_active }`.
The maritime half deliberately uses `pacific_war_active`, **not** `pacific_threat_imminent`: a fleet
has to be at war to appear in the Gulf, and the owner's rule for Kuwait was literally "Japan not in
the war" where the rule for the dominions' garrison was the wider "not about to attack". The term
disarms all three consumers together — ENG floor, ENG fallback and RAJ's delegate — which is the
intent: there is no mission, so there is nothing to delegate.

CAN's Canadian-front request is split into a safe floor (`+10`) and a threatened tier (`+200`).
The threatened tier re-arms on an enemy-controlled Canadian core, a home-area neighbour at war or war
with the USA; CAN's British mission is disabled on the same verdict. While that mission is live, a
Country `garrison = -5000` applies WA's force-off convention to release the generic minor-country
area-defence army. **That convention is no longer untested** - the `garrison = -5000` paragraph
above measures it on RAJ and on a five-country cross-section of one save (2026-08-21, campaign
`8c0fea4c`). It is still undocumented by the engine; what changed is that its effect is observed.
The historical Africa/date block and the permanent Dover buffer are deleted, so Canada is not told
to defend Britain and Africa at once. The normal and invasion tiers are exclusive: one `0.25` order
outside an invasion, one `0.50` order during it; no ratio is inferred by adding two orders.

SAF and RAJ receive matching `front_unit_request` (`+50 north_africa`) and
`force_defend_ally_borders` (`100 north_africa`) writers while their El-Alamein availability is true.
The former Faction SAF/RAJ Africa trio is deleted; AST/NZL retain only the existing `0.10` Egyptian
top-up. RAJ's former Iraq/Kuwait pair is narrowed to Kuwait, after the Ethiopian campaign gate.

### Historical and ahistorical walks

| Situation | Result |
| --- | --- |
| Historical coalition, all delegates ready | CAN guards Britain; SAF guards Marsa Matruh; RAJ supports Marsa Matruh and guards Kuwait; ENG runs reduced floors. |
| CAN-role country absent, player-controlled, weak, without access, threatened at home or fighting USA | CAN mission aborts; ENG restores its `0.25` British reserve. |
| SAF or RAJ absent, player-controlled, weak or under its safety threshold | ENG uses the middle `0.15` Egyptian tier when one delegate remains, or restores the former `0.25` tier when neither remains. |
| Ethiopia survives outside Italy's colonial war | The generic `ethiopian_war_finished` verdict can release RAJ once no Italian homeland power is fighting a colonial-only Ethiopian war; no annexation, focus or calendar is required. |
| ENG changes faction or the historical setup diverges | A delegate needs a real common war with ENG. If it cannot take the mission, the ENG fallback remains the owner; no historical-focus branch is required. |

### Campaign probe

Pre-change baseline: campaign `2f8cbd51-0a44-40a2-a371-714ba21c96b5`, save
`1942.7_Jul.hoi4` at `1942.7.1.2`. ENG had 85 divisions: 54 in buffers, 7 on fronts,
18 in area defence and 6 in invasions. Eight of its nine armoured divisions were in buffers.
CAN had 16 divisions (14 in Canada, 2 in Britain); SAF had 6 (none in Egypt); RAJ had 61,
including 12 with no order.

The next campaign closes this change when the same date/state shows:

1. the eligible delegate orders on Britain, Marsa Matruh and Kuwait, with the Canadian area-defence count falling from its pre-change 12;
2. the corresponding reduced ENG tier, with exactly one Egyptian ENG tier active;
3. automatic restoration of each ENG fallback after making its delegate unavailable;
4. fewer ENG divisions in buffers and more than one ENG armoured division on a front;
5. no loss of Britain, Marsa Matruh or Kuwait attributable to the handoff.

Engine boundary: `put_unit_buffers` cannot select an infantry template. The script reduces the
British reserve demand and transfers destinations to other countries; the exact British divisions
released, and whether the engine selects armour for a remaining buffer, are not observable script
decisions and must be measured in the campaign.

---

**Fix 134 (2026-08-21, campaign `8c0fea4c`, checklist R95) - the Kuwait guard is sized against the
force on the approach.**

MEASURED: Kuwait 656 held **1 RAJ division** at 1941.4.28 while Iraq had **7** on the approach (Dhi Qar
3, Al Hajara 2, Ninawa 1, Baghdad 1). The state read controller GER by 1941.9.20 and IRQ by 1942.4.4.
RAJ fielded 45 divisions and ENG 68, so the guard was not short of men.

**The arming was never the defect.** The pre-Fix-125 gate was true throughout; every tier of the family
is a fraction of the GUARD's own army (0.05 RAJ, 0.02 ENG delegated, 0.08 ENG fallback) and nothing in
it reads the other side. 0.05 x 45 = 2, and it would have been 2 against 7 or against 70.

| Trigger (new) | Question it answers |
| --- | --- |
| `WA_AI_MILITARY_gulf_approach_massing` | PREV-relative, for `any_country`: does this country have `divisions_in_state size > 2` on 291 / 675 / 1041 / 1042 / 413 / 292 |
| `WA_AI_MILITARY_gulf_approach_massed` | the same asked at fixed ENG scope - the SIZE question, read by the reinforced tiers |
| `WA_AI_MILITARY_gulf_approach_imminent` | a non-allied holder of the approach that is preparing a war on Britain (`has_wargoal_against` / `is_justifying_wargoal_against`) **or** massing - the ARMING question, added as a limb of Fix 125's `gulf_approach_threatened` so the buffer is not still empty on the day of the declaration |

Sizing becomes two gate-exclusive tiers on `_massed`: RAJ 0.05 -> **0.15** (order_id 9208), ENG fallback
0.08 -> **0.20** (order_id 17). Exclusive, not additive, and on separate order_ids - this repo sizes
`put_unit_buffers` tiers exclusively (see the handoff table above: "no ratio is inferred by adding two
orders") and a shared id would be one diluted pool.

`divisions_in_state` is a COMPARISON trigger - script carries no exact per-state count - so "massing" is
a threshold on ONE state, never a sum across the approach. `> 2` is the bar because three divisions in
one border state already outnumbers a 0.05-sized guard two to one; on the measured save Dhi Qar reads 3
and clears it, **four months before the state falls**.

## 17. The Afrika Korps window - a German armoured expedition toward Egypt (Fix 119, 2026-08-20)

User decision 2026-08-20: Germany sends armour to attack Egypt at least until the Soviet war or a
D-Day-type landing; Italy garrisons the conquered Egyptian ports and holds the line.

Pre-fix state (MEASURED this session): Germany's whole Africa posture was negative
(`focus_on_north_africa` `front_unit_request` -75, standing area tilt -80, `war_with_soviets_2` -75)
and its only armour steer toward Africa, `front_armor_score id = "ITL"` 10, was **inert** - `id` is
the ENEMY tag of the front (vanilla usage: GER `id = POL` 250, `id = SOV` 500) and Germany is never
at war with its ITL ally. Germany also had no `ordertype = front` control on the `north_africa`
area, so German divisions there would never have executed an offensive.

The window: `WA_AI_MILITARY_afrika_korps_window` (`WA_AI_MILITARY_triggers.txt`, Fix 99 family) -
allied with the Italian homeland power, our-side Libyan staging ground (Fix 99 one-side definition:
`libya_bridgehead_held` is unreadable from GER's scope because ITL is ITA's subject, not a faction
member), an enemy controlling the East-Egypt anchor 446/447/453, NOT `home_threatened`, and NOT
`AIR_theatre_contested_western_europe` - the last term covers both the Battle of France and any
D-Day dynamically. The "no Soviet war" clause is deliberately NOT in the shared trigger (the
section is tag-free); it sits in the `enable` of each GER consumer.

Consumers, all Country-layer GER: `WA_AI_MILITARY_GER_focus_on_north_africa_FRONT` (+60
`front_unit_request` on the blob; `front_armor_score` 150 on the ENG/UKE/UKM anchor payload tags -
an ahistorical Egypt controller gets request+exec but no armour bias, a named degradation),
`_THEATRE` (area_priority 130, nets +50 over the -80 tilt), and
`WA_AI_MILITARY_GER_north_africa_offensive_exec_FRONT` (`front_control` balanced, gated on the
generic `north_africa_offensive_viable` verdict - the R13 mirror). Italy's rear:
`WA_AI_MILITARY_ITA_garrison_conquered_ports_THEATRE` (`put_unit_buffers` order 9616, states
447/452/923 at 0.10, gate survives full conquest via a control branch).

Window close (Barbarossa or D-Day) removes the pull, not the force: t0 the blocks abort and
`war_with_soviets_2` re-arms -75; t1 the weekly allocator re-targets surplus and AIFC re-steers
armour; t2 the force drains at convoy speed - a cut strait strands it (historical DAK shape,
accepted; R80 fail-tell). Sea-lift INTO Africa is MEASURED viable (R64: 0 -> 8 GER divisions into
Tunisia in 31 days on 9d83084c). Probe: checklist R80. R64 leg 3 was re-cut the same day - its old
"GER divisions in Libya/Egypt stay <= 3" bar forbade exactly this expedition.

**Fix 121 (2026-08-21, campaign `8c0fea4c`, checklist R82) - the expedition halved.** Fix 119 worked,
and that is the problem this retune answers. MEASURED: German divisions in the African scope went
2 (1940.9) -> 9 (1940.11) -> **16 (1940.12)** -> 15 (1941.1) -> 1 (1941.2) -> 7 (1941.6) -> 0 (1941.12),
the window opening on Italy's entry and closing on Barbarossa exactly as designed. But at the 1940.12
peak the Axis held **57 divisions** in the scope (GER 16, ITA 35, ITL 6) on a corridor with **4 BREAK
hops out of 9** and nothing above level 1 east of Sirte (same month, the Fix 120 reading in
`WA_AI_RAILWAY_SYSTEM.md`). User ruling 2026-08-21: reduce, do not cancel; start at 50 %.
`front_unit_request` **60 -> 30** and `area_priority` **130 -> 105** - the standing area tilt is -80, so
the net goes +50 -> +25, half measured on the net, which is the number the engine sees.
`front_armor_score` 150 is deliberately **not** halved: armour is the nature of the expedition, not its
size.

**The risk, stated.** It is **ASSUMED** that halving a `front_unit_request` weight halves the divisions
that arrive; the engine's weight-to-division mapping is not observable in a save, and the one anchor
that is measured is "at 60, the peak was 16". A division-count brake (`divisions_in_state` caps on the
corridor states - COUNTRY scope, already used as an ai_strategy gate at
`WA_AI_MILITARY_COUNTRY_GER_FRONT.txt` `FRA = { divisions_in_state = { state = 28 size > 4 } }`) was
designed and **DEFERRED by owner decision**: do the arithmetic cut, measure, then decide. R82 leg 1's
fail-tell is what puts the brake back on the table. **R80 and R82 are twins and must be scored in the
same session** - R82 leg 2 ("not cancelled") is R80 leg 1 read from the other side.

---

**Fix 131 (2026-08-21, campaign `8c0fea4c`, checklist R92) - the window no longer closes at Barbarossa.**
User ruling 2026-08-21, which reverses one half of the 2026-08-20 rule this section was written to:
German armour STAYS in Africa. The `NOT = { has_war_with = SOV }` clause is deleted from all three GER
consumers. The D-Day half of the original rule is untouched and still dynamic - it lives inside
`WA_AI_MILITARY_afrika_korps_window` as `NOT = { WA_AI_MILITARY_AIR_theatre_contested_western_europe }`,
so the window still closes by itself when the West opens, with no date and no tag.

**The paired half, and it is not optional.** `front_unit_request` is ADDITIVE per area, so removing the
gate alone would have left `WA_AI_MILITARY_GER_war_with_soviets_2_FRONT`'s `area = north_africa` `-75`
standing against the expedition's `+30`: net -45 over the standing -80 tilt, an expedition that exists
in the file and never arrives. That one line is therefore split out into
`WA_AI_MILITARY_GER_war_with_soviets_africa_suppression_FRONT`, gated `has_war_with = SOV` AND
`NOT = { afrika_korps_window }` - exclusive with the expedition, re-arming on the same tick the window
closes. The two `strategic_region` -35 lines and both `garrison` lines stay where they were: they are
not part of this trade.

**MEASURED, and it is why this is a fix and not a preference.** On campaign `8c0fea4c`, **zero** German
divisions stood anywhere in North Africa on all five saves from 1941.4.28 to 1943.3.22 - including
1942.11.21, four weeks after Torch, when Germany **owned and controlled** Tunis 458, Bizerte 1061 and
Gabes 665 and they were defended by **one Italian division** (section 14, Fix 133). Italy, and so
Germany, had entered the Soviet war on 1941.6.22. Every one of the window's five terms was true on that
save; the SOV clause was the only lock.

Fix 121's magnitudes (`front_unit_request` 30, `area_priority` 105) are **deliberately unchanged**.
Extending the duration and raising the weight in one commit makes the next campaign unreadable: R92 asks
whether the force survives Barbarossa and whether it still comes home for a D-Day, and both questions
need the old weights to mean what they meant.

---

**Fix 137 (2026-08-21, campaign `8c0fea4c`, checklist R82) - `front_unit_request` 30 -> 40.** Owner
ruling after the first in-game run of Fixes 120-135 (build `bc90346af`, saves 1940.7.24 → 1941.10.23).

**MEASURED on that run.** German divisions in the African scope: 0 (1940.7) → 2 (1940.10) → **7
(1940.11)** → 0 (1941.4) → 0 (1941.6) → 0 (1941.10). German front orders touching Africa: 8 divisions
on a "Marsa Matruh" front at 1940.11, **1** division at 1941.4, **no African front at all** at 1941.10.
Every one of the window's five terms was TRUE at every one of those dates (Axis with ITA/ITL; ITL holds
448/450/451/663 on all six saves; ENG holds 446/447/453 on all six; GER `surrender_progress` 0; Western
Europe = GER 16 / VIC 9 / RBE 5 / RHO 3, no enemy). So R82 leg 1 (peak ≤ 8) is met and **leg 2 (≥3
divisions on ≥3 consecutive saves) fails**.

**Why the number alone probably does not close it, stated before it is tested.** The collapse to ~0 in
early 1941 also happened at weight 60 (16 at 1940.12 → 1 at 1941.2, previous campaign) - it PRECEDES the
Fix 121 cut and is independent of it. The binding constraint is the engine's arbitration between 18
contiguous eastern fronts and one overseas theatre; no `front_unit_request` magnitude is known to move
it, and the mapping from weight to divisions is **ASSUMED** (§17, Fix 121's stated risk). +10 buys
margin, not a mechanism. Recorded next lever if leg 2 fails again:
`theatre_distribution_demand_increase` on `north_africa` gated on the window - a demand type rather than
a front bias.

**Ruled out as the lever, with the measurement (2026-08-21).** AIFC cannot bring the armour: it
redistributes units already assigned to a front (`documentation.info` `force_concentration_factor`), it
needs an African front to rank (`AIFC_MAX_NR_FRONTS = 4`) and Germany has none, and its sector engine
can never anchor there - the native pass needs a ROOT-controlled state adjacent to an enemy, and the
expeditionary pass (`WA_AI_AIFC_helpers.txt:119`) is gated on `_aifc_cand^num < 3`, which Germany's
eastern candidates never satisfy. MEASURED sector: 144 Nord-Norge + 878 Troms from 1940.11 to 1941.6,
then Chernigov / Sumy / Bryansk / Gomel / Kiev / Poltava at 1941.10.
**One real collision found and NOT fixed here:** `WA_AI_AIFC_armor_reconcile` writes +400 on the sector
enemy and **−150 on every other enemy**; MEASURED in the save (88 `persistent_strategy type=83` entries,
net per country) SOV +400 and **ENG −150**, exactly cancelling this section's `front_armor_score id =
"ENG" value = 150`. The claim in `WA_AI_AIFC_helpers.txt` that −150 always sits "below the explicit
faction/country steering entries" is false for that entry. Left alone deliberately - it is second-order
while Germany has no African front, and fixing two things at once makes R82 unreadable. QUEUE it.

`area_priority` (105 over the standing −80, net +25) is **deliberately not raised with it**, for the same
reason Fix 131 gave: two magnitudes in one commit and the next campaign cannot attribute the outcome.

## 18. Allied and Axis air policy - the Reich bombing ladder and the Western Europe / Mediterranean family

(Moved here 2026-08-20 from the AGENTS.md system table, verbatim in substance - this section is the owner.)

Every coalition-level `strategic_air_importance` rule of the Allies, and the mirrored Axis family.

| Piece | File |
| --- | --- |
| Allied faction rules | `common/ai_strategy/WA_AI_MILITARY_FACTION_ALLIES_AIR.txt` |
| Axis-wide avoidance | `common/ai_strategy/WA_AI_MILITARY_FACTION_AXIS_AIR.txt` |
| Reich air-defence pull | `common/ai_strategy/WA_AI_MILITARY_COUNTRY_GER_AIR.txt` |
| Switches (control panel) | `common/scripted_triggers/WA_AI_MILITARY_triggers.txt`, sections "AIR - Allied Reich bombing ladder", "AIR - Allied Western Europe / Mediterranean state triggers", "AIR - Axis western front / Battle of Britain / Reich air defence" |
| Type semantics | `documentation/WA_AI_MILITARY_TYPES_REFERENCE.md` (`strategic_air_importance`) |

**First fact: the type ranks regions for the planes the engine already requests, it does not create
demand** - requests come from own combats/armies, enemy planes, enemy factories, ships (campaign
`a232d96c`, checklist R15 RECUT) - so no value here can stage an air force ahead of the ground war.

**Phase 7d (2026-08-16)** moved the whole former ENG.txt Allied family to the Faction layer
(Channel-coast push/avoidance, Sicily push, home-islands threat/lost, occupied-Europe and
out-of-theatre avoidance), gated on `WA_AI_MILITARY_is_allies_member` plus state triggers (an
overseas ally staging in a Channel county, a Sicily foothold, a human enemy on the far shore)
instead of eight-tag lists and 1943/1944 date windows; the last -500k black holes of that family
were retuned to the -20k tier. **Phase 7e** did the same for the GER.txt family (Axis-wide
avoidance in the AXIS file, the Reich air-defence pull in the GER Country file). It replaced the
legacy ENG.txt date-gated family (`Allies_bombing_germany_is_too_costly`,
`allies_avoid_bombing_austria_prussia`, `ENG_FRA_allies_avoid_bombing_GER`).

**Small-force home defence (2026-08-18):** an Allies member fielding <= 399 aircraft
(`@WA_AI_AIR_HOME_ONLY_ARM`, released above 499) gets -300,000 on every foreign air theatre and
keeps its whole force over its own capital theatre - twelve `WA_AI_MILITARY_ALLIES_AIR_home_only_*`
blocks, gated only on faction membership, plane count and control of its own capital; the exclusion
is a per-block `capital_scope` region test, so no tag and no archetype list. The goal is the
coalition's, not the minor's: forward air-base capacity is finite and half of vanilla's in WA
(`AIRBASE_CAPACITY_MULT` 100 vs 200), so a slot a minor does not occupy is a slot the majors'
better aircraft do.

**The Reich bombing ladder:** how hard the western Allies are told to avoid German air space, and
when that lifts. Three additive `strategic_air_importance` rungs over the near ring (regions
6/7/8/296) and deep ring (294/38), each gated on a **deployed strategic-bomber count** rather than
a date, each enabling below its own bar and aborting above the next one so the net walks down with
hysteresis. The four thresholds, the ring membership and the contested-Germany backstop are all in
the trigger sections above - **change behaviour there, never by editing the strategy blocks**.

**[phoney-war-no-reich-bombing] Who the ladder applies to (2026-09-20).** The three SUPPRESSION
rungs are gated on `WA_AI_MILITARY_AIR_should_avoid_reich` = `WA_AI_CONFIG_MILITARY_is_western_allied_power`
(ENG/USA/CAN/FRA/RAJ/SAF/AST/NZL). Phase 7c had written `WA_AI_CONFIG_MILITARY_is_western_allies_major`
(ENG/USA/CAN), which silently dropped FRA, RAJ and AST from the legacy block it replaced
(`ENG_FRA_allies_avoid_bombing_GER`, `allowed = ENG/FRA/CAN/RAJ/AST`, `date < 1941.10.1`, -500,000 on
6/7/8/22/294/38). Net effect until now: **France carried 0 on every region of both rings** - the one
Allied air force on the German border during the Phoney War had nothing telling it to stay out.
MEASURED on campaign `b28209dd`, 1939.10-1940.6: FRA fields 757 -> 1 165 aircraft, far above the
home-only band (399 arm / 499 release), so `_home_only_reich` never covered it either; and FRA, ENG
and USA field **zero** strategic bombers for the whole window, so the Allied bombing of that period is
flown by tactical/strike bombers, which the ladder's strategic-bomber thresholds do not count but
`strategic_air_importance` does rank. The two raid PULLS keep the narrower major set: a released rung
already nets 0, so a non-major simply falls back to the engine's own terms.
**Not covered by this change:** `WA_AI_MILITARY_AIR_theatre_contested_germany` still aborts all three
rungs for the WHOLE coalition as soon as any co-belligerent controls one listed German state - a Saar
offensive would lift the blackout for ENG and USA too. MEASURED on `b28209dd`: it never fired (GER
holds 24/24 states and 198/198 provinces in all ten Phoney-War saves), so it is a latent hazard, not
this campaign's cause.

**[east-air-theatre] Poland 296 sits in the near ring AND in the Default Eastern Europe theatre.**
Until 2026-08-29 the western Allies collected both pulls: `WA_AI_MILITARY_DEFAULT_AIR_eastern_europe`
arms on `WA_AI_MILITARY_AIR_theatre_contested_eastern_europe`, whose "our side" half accepts any
co-belligerent's ground (`has_war_together_with`), so the Soviet front made the East read as London's
and Washington's own theatre. Net on 296 was +92,000 (50k theatre + 50k raid pull - 8k out-of-theatre)
against +50,000 on 6/7/8 - the Default file carries no German block by design - and the RAF/USAAF
ranked Poland above Germany proper. The block now also requires
`WA_AI_MILITARY_AIR_theatre_own_ground_eastern_europe`: ground held by ROOT or a subject inside
296/37/39/131/130/270. GER and SOV are unaffected; ENG/USA fall back to the raid pull alone (+42,000),
one tier below the German regions. The other nine Default theatres keep the single gate - there an
ally's foothold is exactly the pull that softens a target before our own landing.

The positive half of the campaign is `WA_AI_MILITARY_ENG_strategic_bombing_focus_THEATRE`, which
writes `area_priority` and is a separate axis.

**[phoney-war-no-reich-bombing] Hidden AI blackout recon compensation (2026-12-19).**
Why this hidden AI cheat exists:
- **Engine constraint:** HOI4 exposes only a single air-assignment `ai_strategy` token (`strategic_air_importance`, install `common/ai_strategy/_documentation.md:124-126`), keyed solely by strategic region ID with no mission (`recon`) or aircraft-type (`scout_plane`) filter.
- **Measured side effect (`753b1a53`, `1940.1`–`1940.5`):** `WA_AI_MILITARY_ALLIES_AIR_reich_blackout` (`-150 000`) + `_reich_raid_too_costly` (`-40 000`) = `-190 000` on German regions `6/7/8/296/38/294` successfully stopped Phoney-War Allied tactical/strike bombing of Germany, but also prevented AI France's 3 deployed `scout_plane` wings (75 aircraft) from flying `recon` over Western Germany (before the blackout armed on `1939.9.1`, all 3 wings were over regions `7`/`8`; once armed, they sat idle or drifted to Norway `11`/`297`). As a result, France entered May 1940 with `2.3%` organic recon army intel on Germany instead of `~20–25%`, compounding Germany's `+15%` land-combat intel advantage.
- **Why the blackout cannot simply be lifted:** lifting `-190 000` on region `7` re-opens Western Germany to French fighters and tactical/strike bombers during the Phoney War (`1939.9.1` save proof).
- **Mechanism (smooth decaying `EVENT` pool — never on/off):**
  - Gate: `WA_AI_ESPIONAGE_should_compensate_blackout_recon` (`common/scripted_triggers/WA_AI_ESPIONAGE_triggers.txt`) — AI-only (`is_ai = yes`, a human player can fly recon manually), live belligerent (`has_capitulated = no`, `has_war = yes`), subject to the active Reich blackout (`WA_AI_MILITARY_AIR_should_avoid_reich = yes` + `WA_AI_MILITARY_AIR_should_black_out_reich = yes`), Western Europe not yet contested (`NOT = { WA_AI_MILITARY_AIR_theatre_contested_western_europe = yes }`), and actually fielding deployed recon wings (`has_deployed_air_force_size = { size > 0 type = scout_plane }`, global proxy since HOI4 lacks an in-region wing-type trigger; conservative in the 451–700 bomber hysteresis band because it reads the 450 enable bar).
  - Effect: `WA_AI_ESPIONAGE_apply_blackout_recon_compensation` (`common/scripted_effects/WA_AI_espionage_effects.txt`, called from `on_weekly` in `common/on_actions/WA_AI_misc_on_actions.txt`) injects `@BLACKOUT_RECON_WEEKLY_ARMY_INTEL = 2.6` via `add_intel` against every living, uncapitulated enemy bordering `ROOT`'s home area (`any_home_area_neighbor_country`) that controls any state in the near-ring Reich regions `6/7/8`.
  - Calibration (`00_defines.lua:3846-3852`, none overridden in WA `05_defines.lua`): `DYNAMIC_INTEL_SOURCE_EVENT` uses `FLAT_DECAY = 0.0`, `MULT_DECAY = 0.985`/day (`0.985^7 = 0.89962` per week), `AGGREGAT_LOG_FACTOR = 0`, `AGGREGAT_DIVISOR = 1`, `MAXIMUMS = { 40, 40, 40, 40 }`. Under `2.6/week`, steady state is **`23.3%` (pre-pulse) – `25.9%` (post-pulse), mean `24.6%`** (matching the `~25%` recon scale; `DYNAMIC_INTEL_SOURCE_AIR_RECON_ABSOLUTE_MAXIMUMS` army slot = `25`, cap = `20`).
  - **Smooth handoff & bounded overlap (`EVENT + AIR_RECON`):** when Western Europe becomes contested (e.g. May 10, 1940) or the blackout lifts, weekly injection stops immediately. The `EVENT` pool decays organically at `0.985^days` while real `scout_plane` recon climbs in its separate `AIR_RECON` pool (`753b1a53` measured FRA→GER `p5` = `2.3%` at `1940.5.1` → `4.6%` at `1940.6.1`, +21d):

| Time after WEU contest / blackout lift | `EVENT` pool (`0.985^d`) | Organic `AIR_RECON` (measured / cap) | Combined `EVENT + AIR_RECON` |
| --- | ---: | ---: | ---: |
| `t1 + 0 d` | `24.6 %` | `2.3 %` (measured `1940.5.1`) | `~26.9 %` |
| `t1 + 7 d` | `22.5 %` | `~3 %` | `~25.5 %` |
| `t1 + 14 d` | `20.2 %` | `~4 %` | `~24.2 %` |
| `t1 + 21 d` (`1940.6.1`) | `18.2 %` | `4.6 %` (measured `1940.6.1`) | `~22.8 %` |
| `t1 + 30 d` | `15.9 %` | `~7 %` (or `20 %` cap) | `~22.9 %` (max `35.9 %`) |
| `t1 + 60 d` | `10.1 %` | up to `20.0 %` cap | `<= 30.1 %` |
| `t1 + 90 d` | `6.4 %` | up to `20.0 %` cap | `<= 26.4 %` |

- **Retirement condition:** delete `WA_AI_ESPIONAGE_should_compensate_blackout_recon`, `WA_AI_ESPIONAGE_apply_blackout_recon_compensation`, `@BLACKOUT_RECON_WEEKLY_ARMY_INTEL`, and the `on_weekly` call if Paradox adds a mission-/aircraft-filtered `strategic_air_importance` lever or if `WA_AI_MILITARY_ALLIES_AIR_reich_blackout` is ever removed.

---

## 19. Allied convoy interdiction in the Mediterranean (Fix 122, 2026-08-21)

User report on campaign `8c0fea4c`: Britain should raid harder in the central Mediterranean, with
surface fleets if that is what it takes - regions **29** (Strait of Sicily) and **269** (Ionian Basin)
for as long as Malta or Tunis is Allied-held, and **327** (Levantine Basin) while Tobruk is Axis-held.

**The pre-fix state is a repo measurement, and it is the strongest half of the evidence.** A census of
every `ai_strategy` in `common/ai_strategy/WA_AI_NAVAL_*.txt` finds **no Allied
`naval_convoy_raid_region` on 29, 269 or 327 at all**. The only writers on those three regions are
`WA_AI_NAVAL_COUNTRY_USA_convoy_raid_strategy` (ex legacy_USA_) at **-1000** and
`WA_AI_NAVAL_COUNTRY_GER_legacy_GER_dont_convoy_raid_too_far_away` at -1000. ENG's only positive raid
regions are 16, 18 and 365 - all home waters, all gated on Britain being invaded. The campaign
consequence: Italy's free convoy pool read **1023 / 1008 / 1004** at 1941.6 / 1942.6 / 1943.6, a 1.9 %
dent over three years of running the entire Libyan supply line, while 35-42 Italian divisions and up to
16 German ones were fed across it.

| Piece | File |
| --- | --- |
| Faction blocks | `common/ai_strategy/WA_AI_NAVAL_FACTION_ALLIES.txt`: `WA_AI_NAVAL_FACTION_ALLIES_med_lifeline_raid` (29 + 269 at +250, `naval_avoid_region` -250) and `_tobruk_route_raid` (327 at +250, avoid -250) |
| Switches (control panel) | `WA_AI_MILITARY_triggers.txt`, the Fix 122 section next to the NAVAL corridor triggers: `WA_AI_MILITARY_NAVAL_med_raid_base_held` (Malta 116, Tunis 458 or Bizerte 1061 held by our side), `_axis_african_lifeline_active` (an enemy holds 448/450/451/458/1061 - the convoys exist), `_tobruk_held_by_enemy` (state 451). Same PREV.PREV "our side" idiom as the Fix 99 family |
| Capability gate | `WA_AI_MILITARY_has_ocean_going_fleet` (`has_navy_size = { size > 100 }`) in each block's `enable` - **owner ruling 2026-08-21: only large, major navies raid the narrows**. MEASURED 1941.6: ENG 494 hulls and USA 476 pass; AST 11, FRA 21, NZL 7, CAN 2, RAJ 1, SAF 0 do not |
| Probe | checklist R83 |

**Three things to know before touching it.**

- **The type ranks, it does not recruit.** `naval_convoy_raid_region` orders the regions the engine has
  already decided to raid in; it cannot stage a task force that is committed elsewhere. **ASSUMED**, by
  analogy with the documented behaviour of `strategic_air_importance` (section 18). R83 leg 1 measures
  the outcome (the Italian convoy pool) precisely because the arming is not observable.
- **There is no surface-fleet mission lever.** The block once carried
  `naval_mission_threshold "MISSION_CONVOY_RAIDING" -100`; that type is parsed but has no engine reader
  in 1.20.2.0 (decompile 2026-12-18), so it was inert and was removed. The substring-grep lesson it
  produced (`MISSION_CONVOY_RAID` rejected at boot) stays in `wa-lessons-learned`.
- **It does not fight `ENG_med_is_lost`.** That legacy block writes `naval_avoid_region 29 = +2000`, but
  it needs Malta **lost**, and `med_raid_base_held` needs Malta or a Tunisian port **held**. Lose Malta
  with no Tunisian port and this block aborts in the same pass the other arms. MEASURED on `8c0fea4c`:
  `med_is_lost` never fired - Malta 116 and Gibraltar 118 were ENG on all 121 saves, which is also why
  **Malta, not Tunis, is what actually carries the gate** (Tunis 458 / Bizerte 1061 were Vichy until
  1942.12 and German after, so the Tunisian terms only pay from 1943.6). Both terms are kept: a world
  where Malta falls is exactly the world the Tunisian ones are for.

## 20. The Italian-entry tripwire on the colonial frontiers (Fix 127, 2026-08-21)

Section 12 gave East Africa a theatre. This gives it a **frontier before the war reaches it**.

User report on campaign `8c0fea4c`: "il n'y avait personne à la frontière ITS". MEASURED at the
**1940.6** save, four weeks before Italy's declaration on **1940.6.30**: ENG held **2 divisions in
Aden and nothing else** on the Sudan / Kenya / Somaliland frontier; RAJ **zero**; SAF **zero**.

**Why neither existing family could cover it.** Both are reactive by construction:
`WA_AI_MILITARY_ALLIES_east_africa_contested_FRONT` (§12) needs
`WA_AI_MILITARY_east_africa_theatre_contested`, which needs an **enemy already holding**
East-African ground; `WA_AI_MILITARY_ENG_el_alamein_guard_active` needs an enemy on Libyan ground
(450/663/451). Before the declaration neither can arm, and the region sits in the DEFAULT sink
lists. The Axis has no such gap — ITA's `east_africa_garrison_THEATRE` stands on 550/559 in peace.

| Piece | File |
| --- | --- |
| Verdict | `WA_AI_MILITARY_triggers.txt` `WA_AI_MILITARY_italian_entry_likely` — the ideology match AND (the bulwark collapsing OR the German homeland power at war with the bulwark OR `date > 1940.8.1`) — third limb added 2026-08-31, `[bof-commonwealth-posture]` |
| Release | `WA_AI_MILITARY_italian_entry_still_pending` — false the moment the Italian homeland power is at war with us, at which point §12 and the El-Alamein ladder own the ground (Italy owns the AOI, so `east_africa_theatre_contested` is true from day one). Exclusive **by timing**, not by a gate term |
| Identities and the pair test | `WA_AI_CONFIG.txt` — `_is_western_european_bulwark`, `_is_german_homeland_power`, `_italian_power_shares_german_ideology`, `_western_bulwark_is_collapsing`, `_is_italian_frontier_tripwire_force` (ENG + RAJ) |
| Payload | `WA_AI_MILITARY_FACTION_ALLIES_THEATRE.txt` `WA_AI_MILITARY_ALLIES_italian_entry_tripwire_THEATRE` — `put_unit_buffers` order **9617** at 0.12 on {551 Khartoum, 1096 Kurdufan, 549 South Sudan, 1100 Northern Kenya, 269 British Somaliland, 659 Aden}, order **9618** at 0.10 on {452 Marsa Matruh, 960 Libyan Plateau} (0.06/0.04 until 2026-08-31, `[bof-commonwealth-posture]`) |
| Probe | checklist R88 |

**There is no "same ideology as" trigger in HOI4 1.19.2.** `has_government` takes a literal ideology
group and nothing compares two countries' governments (checked in the install's
`documentation/triggers_documentation.md`), so
`WA_AI_CONFIG_MILITARY_italian_power_shares_german_ideology` enumerates the four groups. It lives in
CONFIG because it needs two tags and CONFIG is the only WA_AI file allowed to carry them.

**The date term is an OR fallback, never the only path** (design principle 1): it can only make the
tripwire arm *earlier* in a world where France does not fall, and deleting it leaves the dynamic
term standing alone.

**The widening is APPLIED ([bof-commonwealth-posture], 2026-08-31, owner order after the save_demo
report).** The limitation measured before shipping — France held 29 of 29 metropolitan states at
1940.6.1, so `surrender_progress > 0` was a mid-June event and `date > 1940.8.1` fell after the
1940.6.30 declaration, leaving days to three weeks of warning — is closed by the third OR term "the
German homeland power is at war with the western bulwark" (`any_country` over
`_is_western_european_bulwark`, `any_enemy_country` over the new
`WA_AI_CONFIG_MILITARY_is_german_homeland_power`), true from **1939.9.1** on a historical timeline:
ten months of warning. R88's first fail-tell pointed at exactly this.

**Ratios were raised from tripwire to pre-position in the same change** (0.06 → 0.12 East Africa,
0.04 → 0.10 Libyan border): the owner's save_demo rule is that the frontiers are *manned* through
the Battle of France, not merely non-empty. On the 1940.6 army sizes that is ENG ≈ 8 / RAJ ≈ 5 in
East Africa and ENG ≈ 6 / RAJ ≈ 4 on the Libyan border. The `NOT home_threatened` enable is the
escape hatch — a homeland in danger reclaims everything. AST / NZL / CAN / SAF stay excluded from
`_is_italian_frontier_tripwire_force`: a buffer they cannot reach is a wasted order, and SAF
fielded three divisions in 1940.

## 21. The Mediterranean Fleet - a base at Alexandria and a sea-control target (Fix 136, 2026-08-21)

Section 19 gave the Mediterranean a **raiding priority**. It never gave it a **presence**.

User report on campaign `8c0fea4c`: "la royal navy n'employait pas ses flottes lourdes de surface dans
la méditerranée. La royal navy, qui doit être basée vers Alexandrie, doit tenter de construire de la
suprématie navale sur les régions 69, 327, 269 et 29."

**MEASURED on the `1942.10_Oct` save.** ENG holds **46 heavy hulls** (battleship / battlecruiser /
heavy cruiser / carrier). Where every one of them was:

| Fleet | ships | heavy | mission | strategic regions |
| --- | --- | --- | --- | --- |
| Fleet 13 | 80 | **20** | escort + strike | 60 West Indian Ocean, 85 SW Indian Ocean |
| Fleet 12 | 5 | **5** | raid | 72 Straits of Malacca |
| Fleet 5 | 49 | **13** | reserve | none - in port, no admiral |
| Reserve fleet 3 | 30 | **6** | reserve | none - in port, no admiral |
| Fleet 3 | 102 | **2** | none | none - in port, no admiral |
| Fleet 15 | 7 | 0 | raid | 30, 312, **69**, 323, **327** |
| Fleet 11 | 20 | 0 | escort | **269** |
| Fleet 14 | 10 | 0 | raid | 48, 249 |
| Fleet 17 | 5 | 0 | raid | 68 |
| Fleet 10 | 40 | 0 | escort | 249 |

**Zero heavy hulls in any Mediterranean region.** 25 of the 46 were in the Indian Ocean and Malacca;
the other 21 sat in port in fleets with no admiral. The Mediterranean was a destroyer-and-submarine
war.

**The script line.** ENG's `strike_force_home_base` set was `{ 16 North Sea, 365 Southern Bight,
18 English Channel, 112 Azores, 249 Alboran }` - nothing east of Gibraltar. (That type is parsed but
has no engine reader in 1.20.2.0, decompile 2026-12-18, so the set never did anything; every
`strike_force_home_base` was removed from WA on 2026-12-18.) A census of `common/ai_strategy/` finds **no
`naval_dominance` on 29 / 269 / 327 / 69 anywhere** - Allied sea-control blocks cover the Atlantic
corridors (43/55/50/247/243/244/44 at 80; 54/57/112/47/48/61/356/371/370/53 at 70) and, in the Med,
only 249 Alboran and 68 Algerian Coast at 70.

**Alexandria is region 69.** MEASURED from `WA_AI_MAP_province_coordinates.txt`: region 69's province
13330 lies **79 map units** from Alexandria's port province 4076 (state 447, `naval_base = 4`,
Mediterranean Fleet HQ), against **259** for the nearest province of any other Mediterranean region.

| Piece | File |
| --- | --- |
| Faction blocks | `common/ai_strategy/WA_AI_NAVAL_FACTION_ALLIES.txt`: `WA_AI_NAVAL_FACTION_ALLIES_med_fleet_alexandria` (`naval_dominance` 69 / 327 at 100, `naval_avoid_region` -1000 on both) and `_med_narrows_sea_control` (`naval_dominance` 269 / 29 at 100, `naval_avoid_region` -1000 on both). 100 is the documented 0-100 ceiling of the type; the code carried 500 before `[naval-invasion-discipline]` normalised it |
| Switch (control panel) | `WA_AI_MILITARY_triggers.txt`, Fix 136 section: `WA_AI_MILITARY_NAVAL_med_fleet_base_held` = `controls_state = 447` |
| Capability gate | `WA_AI_MILITARY_has_ocean_going_fleet`, the same Fix 122 owner ruling |
| Probe | checklist R97 |

**Four things to know before touching it.**

- **`controls_state = 447` is the tag-free way to mean "the Royal Navy".** MEASURED 1941.6: ENG 494
  hulls and USA 476 both clear `is_major_naval`, but only Britain holds Alexandria - so only Britain
  gets the eastern-basin dominance, and the block releases by itself the day Egypt falls. This is
  deliberate: handing that pull to the USN would draw the fleet that has to invade Sicily out of the
  western basin.
- **The two blocks have different lives on purpose.** The eastern pair keys on Alexandria; the
  narrows pair keys on the Fix 122 raid gate (Malta 116, or Tunis 458 / Bizerte 1061). Losing Malta
  must stop the push into the narrows without evicting the fleet from its own base.
- **The avoid arithmetic, because the type is Additive and one writer misleads.** 69: this -1000, plus
  `_trade_through_cape` +2000 only when Suez or Gibraltar is hostile, so +1000 net in that contingency
  - a soft wall, not a hard one, which is right for a fleet still based there. 327 / 269 / 29: this
  -1000 plus Fix 122's -250 = -1250 while its gates hold. `ENG_med_is_lost`'s +2000 on 29 cannot be
  live at the same time as the narrows block (it needs Malta **lost**, `_med_raid_base_held` needs
  Malta or Tunis **held**).
- **What the type cannot do. ASSUMED**, and it is the same honesty Fix 122 owes: `naval_dominance` is
  documented only as "used to set the naval dominance for an AI area", value "a Percentage between 0
  and 100". It does not recruit a task force out of a fleet with no admiral - and 21 of ENG's 46 heavy
  hulls were exactly that. Neither `strike_force_home_base` (once on 69 here) nor
  `naval_mission_threshold "MISSION_STRIKE_FORCE"` is a fallback lever: both are parsed with no engine
  reader in 1.20.2.0 (decompile 2026-12-18) and were removed from WA.

**Known residual, recorded rather than silently edited.**
`WA_AI_NAVAL_COUNTRY_ENG_legacy_ENG_try_to_avoid_the_med` still writes `naval_avoid_region 218`
(Ionian Sea) `= +2000` for ENG whenever Libya 448 is Italian and ENG is at war with ITA or GER. 218 is
not one of the four regions the user named. MEASURED on 1942.10: Allied task forces reached 269 and
327 with that wall standing, so it is not a blocker today, but it is the first thing to look at if the
fleet bases at Alexandria and then never sails west. QUEUE row, not a silent edit.

---

## 22. Scripted-target reservation - the calendar's targets are off-limits BEFORE the operation ([scripted-invasion-reservation], 2026-08-23)

Owner request (2026-08-23): while the scripted-invasion system is active, the invader's faction must
not run ENGINE-planned naval invasions **against the countries the calendar will hit** until the date
of the LAST scripted invasion against that country - the engine parking a corps for its own Brittany
landing while the calendar will open Normandy immobilises divisions for nothing. Per COUNTRY, not per
state - the owner's explicit call over a state-level draft.

Forward-looking twin of the sec.10 freeze: sec.10 suppresses the theatre for 90 days AFTER a scripted
landing executes; this suppresses the calendar's own targets BEFORE their scheduled dates.

| Piece | File |
| --- | --- |
| Calendar data (GENERATED - regenerate, never hand-edit) | `common/scripted_effects/WA_AI_LANDING_reservations_data.txt` via `tools/gen/gen_ai_landing_reservations.py` |
| Epoch init + monthly updater + stamp | `common/scripted_effects/WA_AI_LANDING_effects.txt` (reservation section) |
| Switch (control panel) | `common/scripted_triggers/WA_AI_LANDING_triggers.txt`, `WA_AI_LANDING_reservations_enabled` |
| Consumer (Default layer) | `common/ai_strategy/WA_AI_MILITARY_DEFAULT_INVASION_landing_freeze.txt`, `WA_AI_MILITARY_INV_reserved_scripted_target` |
| Wiring | `WA_AI_startup_on_actions.txt` (load + epoch), `WA_AI_misc_on_actions.txt` on_monthly (update, after `WA_TLM_tick_clock`) |
| Probe | `WA_TLM_resv_stamp_n` / `_first_t` / `_last_t` (telemetry doc §5, v30) |

**Mechanism.** The generator reads the two hand-maintained sources - `WA_KDE_AI_effects.txt` (who
fires which `WA_AI_invasions.N` in which year at which day offset; `#`-commented lines skipped) and
`events/WA_AI_invasions.txt` (each operation's ANCHOR STATE: the state whose CONTROLLER the event
reads as its target; three events read OWNER, same anchor either way) - and emits per-invader arrays
`WA_AI_LANDING_op_anchor` / `WA_AI_LANDING_op_expiry` (expiry = scheduled day since 1936.1.1 + 45
grace). 75 active operations, 5 invaders (AST 5, ENG 6, GER 4, JAP 30, USA 30) at generation time.

Monthly, each AI invader on the historical difficulty (`WA_AI_DIFFICULTY_is_historical` - the same
gate the calendar events carry) at war walks its pending ops. Target = CURRENT controller of the
anchor state - dynamic geography, never a stored tag: a fallen France reserves GER, a Torch against
an unconquered Vichy reserves VIC, and an ahistorical world reserves whoever actually holds the
anchor. If the target is at war with the invader, a timed flag
`WA_AI_LANDING_reserved_for_<TAG>` (lease 50 days > the 31-day pulse gap) is stamped ON THE TARGET
for the invader and every AI faction member. The lease renews while any op against that target is
pending and dies by itself within one lease of the last scheduled operation - which is the requested
"until the date of the last scripted invasion", to a bounded tail: t0 stamp, t+31 re-stamp, t+50
expiry after the final pulse that still saw a pending op.

The consumer is one Default-layer block, `invasion_unit_request value = -200` with
`country_trigger = { has_country_flag = WA_AI_LANDING_reserved_for_@FROM }` (country_trigger scope =
enemy country, FROM = the evaluating country - `documentation.info` section `front_unit_request /
invasion_unit_request`). Same -200 magnitude and same base assumption as sec.10: ASSUMED it floors
the request at zero; a deliberate Faction-layer site boost (`WA_AI_MILITARY_ALLIES_dday_prep_INVASION`
+1000 on the Normandy states) still outranks it, which is intended - the scripted operation's own
staging must survive its own reservation.

**Epoch.** Day arithmetic uses the engine's `global.num_days` (install
`dynamic_variables_documentation.md`, global scope) minus `global.WA_AI_LANDING_epoch`, calibrated at
startup to 1936.1.1 (the Blitzkrieg 1939.8.14 bookmark backdates by 1321 days; a third bookmark
needs its own branch in `WA_AI_LANDING_init_reservations`).

**Stated ASSUMED, and how a campaign falsifies it.** (a) `@FROM` dynamic-flag rendering inside an
ai_strategy `country_trigger` - vanilla idiom in decisions (`WTT_border_conflict_*_@FROM`), no other
ai_strategy user in this repo; if inert, saves show `wa_tlm_resv_stamp_n > 0` and the reservation
flags on targets while the faction still opens engine invasions against them. (b) -200 floors the
request - inherited from sec.10, still unmeasured. PDXScript fails silently; the probe row in the
telemetry doc names both.

**Timing residuals, tabulated (AGENTS rule f) - monthly pulse (31d max gap) vs lease 50 vs grace 45:**

| Case | t0 | t1 | t2 | Residual |
| --- | --- | --- | --- | --- |
| Nominal | pulse stamps (op pending) | every following pulse re-stamps | last pulse with a pending op: last-scheduled-day + 45 grace | flag dies alone <= 50d after t2 -> reservation ends <= 95d after the last scheduled date |
| Op fires LATE (preconditions unmet > 45d past schedule) | schedule passes | grace passes, reservation lapses | op still refires weekly and may land later | UNPROTECTED window between t1 and the landing - accepted: post-landing the sec.10 freeze takes over, and the reservation's purpose (do not park divisions in advance) matters before the schedule, not after |
| Op succeeds EARLY in its window | landing executes | ops against that target all past -> pulses stop stamping | — | suppression lingers <= last-stamp + 50d on a target that may already be half-conquered - harmless: engine invasions of a collapsing enemy resume within the lease |
| Target changes controller between pulses | stamp on old controller | next pulse (<= 31d) stamps the new controller | old lease expires <= 50d after t0 | <= 50d of stale reservation on the old controller |
| Country joins the faction mid-war | — | next pulse (<= 31d) stamps its flag | — | <= 31d without protection for the newcomer |

**Scheduled, not fired.** Expiry keys on the calendar's SCHEDULED day, never on whether the KDE event
actually fired - script cannot see a hidden event's execution short of hooking `spawn_invasion`, and
the two accepted residuals above (late-firing, early-success) are exactly the cost of that choice.

**Resumed saves.** `on_startup` does NOT re-fire when a savegame is loaded (MEASURED - lessons-log
entry of that name), so the loader runs once at NEW-GAME creation and everything persists in the
save thereafter. ACCEPTED consequence: a campaign saved on a build without this system never
initializes it - inert for that campaign, fingerprint = `wa_tlm_resv_*` absent. No migration path
on purpose; the mis-dated-epoch scenario (init running mid-campaign) cannot occur for the same
reason.

**What this supersedes eventually, not yet.** The hand-dated Allied holds
(`WA_AI_MILITARY_ALLIES_dday_hold`, `_no_italy_invasion_early_INVASION`,
`_norway_invasion_hold_INVASION`) express the same intent for three specific cases with literal
dates. They stay untouched - retiring them is its own subject with its own impact analysis, recorded
in WORK.md, not a side effect of this one.

---

## 23. Allied total commitment - a safe dominion's whole army goes to the war (2026-08-25)

**Owner rule (2026-08-25): a faction-member minor whose home nobody can reach sends 100 % of its
army to the coalition's theatres.** No home garrison in Canada, South Africa, Australasia or India
while the war is elsewhere; the garrison comes back the moment somebody can actually reach home
(for the Pacific Commonwealth, that is Japan entering - or visibly preparing - the war).

### Control panel (`WA_AI_MILITARY_triggers.txt`)

| Trigger | Question it answers |
| --- | --- |
| `WA_AI_MILITARY_home_theatre_threatened` | "Can someone actually reach my home ground?" - collapse metric (`home_threatened`), an enemy on a core, a hostile land border on the home area, or (Pacific Commonwealth only, CONFIG classification) `pacific_threat_imminent`. ROOT-relative: read it ONLY from a country's own `enable`, never through an ENG-side `any_country` role lookup. |
| `WA_AI_MILITARY_total_commitment_active` | The whole rule: AI + minor + at war + in a faction (or a subject) + `is_fit_for_expeditionary_front` + home not threatened. One verdict, every consumer stands down together when it flips. |

### Consumers

| Block | Layer | Payload |
| --- | --- | --- |
| `WA_AI_MILITARY_ARCHETYPE_committed_minor_releases_home` (`DEFAULT_FRONT_archetypes.txt`) | Default | `garrison = -5000` - dominates `minors_home_first`'s `+50` (mechanism MEASURED on RAJ, §16) |
| `WA_AI_MILITARY_DEFAULT_THEATRE_non_african_avoid_africa` | Default | the `-90` African `area_priority` brake now EXEMPTS committed minors (gate, not a counter-entry - a counter only works if the engine sums per area, which is ASSUMED) |
| `WA_AI_MILITARY_ALLIES_committed_minor_join_africa` (`FACTION_ALLIES_FRONT.txt`) | Faction | `front_unit_request +60` on the East-Africa alias - the direction for the released army. The `north_africa` +60 lives in the sibling `..._join_north_africa`, gated by the §24 guest gate (the area contains French Morocco/Algeria/Tunisia) |
| `WA_AI_MILITARY_ALLIES_committed_minor_theatre_boost_europe` (`FACTION_ALLIES_THEATRE.txt`) | Faction | `theatre_distribution_demand_increase id = 15 value = 6` once the coalition holds a western foothold - theatre demand, not a front request, is what moves an army across an ocean (campaign 5078fe10). Also gated by the §24 guest gate: the foothold test counts FRENCH-controlled states while FRA is an ally, so without the gate the demand is armed from 1936 |
| `WA_AI_MILITARY_COUNTRY_CAN_FRONT_protect_home_floor` (`COUNTRY_CAN_FRONT.txt`) | Country | the `+10` Canadian home floor carries `NOT total_commitment_active` in its enable - a committed Canada keeps NO home request; the threatened `+200` tier re-arms on `CAN_home_defense_required` alone |
| `WA_AI_MILITARY_COUNTRY_CAN_THEATRE_total_commitment_empty_mainland` (`COUNTRY_CAN_THEATRE.txt`) | Country | `put_unit_buffers` order 9403, britain states, ratio 0.75 on top of `defend_britain`'s 0.25 - the whole spare parks in Britain (`subtract_fronts_from_need` leaves front divisions abroad). Exists because the `-5000` garrison release, though armed and held (owner imgui 2026-08-27: one SUMMED garrison entry at -4950 - also the first direct proof that same-type/same-target entries sum), does not empty the engine's home areadef orders - the buffer is the proven mover |

The Faction pulls that already existed (`ALLIES_europe_first` +150/+75, `ALLIES_east_africa_contested`
+150, `ALLIES_theatre_boost_north_africa` id 447) are unchanged and compose with these.

### Axis-minor home reserve ([axis-minor-home-buffer], 2026-09-10, retargeted 2026-09-11)

The owner request adds a deliberate exception for non-major members of the German faction: while
at war, the standard minor writers keep a 0.25 `put_unit_buffers` reserve at home. The shared
decision gate is `WA_AI_MILITARY_should_axis_minor_keep_home_buffer_theatre`; state-level writers
live in the Country THEATRE files because `put_unit_buffers` accepts literal state IDs, not a
dynamic "each member's home" selector.

**The reserve is the country and its borders, not the capital (owner request 2026-09-11).** The
first version listed one state per country - the capital - which parked the whole quarter in a
single interior province. Each country now carries TWO blocks with DIFFERENT order ids, because
one flat state list is MEASURED not to spread: Fix 110 (campaign `07270b64`, §"Italian theatre")
found the nine-state Italian Southern France buffer had put six divisions on five inland states
and none on the invasion shore, and the remedy was to split the list by order id, not to lengthen
it. Same remedy here.

| Tier | Block | Order | Ratio | `subtract_fronts_from_need` | States |
| --- | --- | --- | --- | --- | --- |
| Frontier | `WA_AI_MILITARY_COUNTRY_<TAG>_axis_minor_home_buffer_THEATRE` | 9620 | 0.15 | `no` (the half that must not be drained) | FIN 1045/1044/147/722/148, HUN 43/155/890/891/154, ROM 76/83/82/81/80/78/766/79/77/899, BUL 875/211/905/212, SLO 664/71/73, CRO 887/1022/999/103/104 |
| Interior | `WA_AI_MILITARY_COUNTRY_<TAG>_axis_minor_home_buffer_interior_THEATRE` | 9621 | 0.10 | default `yes` (it yields to real front demand) | FIN 111/150/149/870/879, HUN 889, ROM 46/900/84, BUL 48, SLO 70, CRO 109 |

The two tiers sum to the owner's 0.25. FIN omits Aland 145 (an island the reserve should not sit
on) and omits 146 / 972 from both tiers because its own winter-war blocks already hold those two
states at 0.5 (order 2) and 0.25 (order 3) - the point is not to stack a third order on the same
ground. Neither tier declares `area`, matching the 62 of 154 buffer blocks mod-wide that omit it.

Three engine facts this rests on are **ASSUMED**, not measured, and the verification below is
their falsifier:

- that a listed state which is not friendly is dropped while the rest of the list still arms. The
  engine documents only "if no state is friendly, strat is invalid" (`documentation.info` section
  `put_unit_buffers`); the partial case is undocumented. Note **friendly is not the same as
  owned** - an ally-held state (GER-held Stajerska, ITA-held Dalmatia, HUN-held North
  Transylvania) may well take a garrison order, so CRO and ROM could be garrisoning an ally's
  soil. This is also what would let the Second Vienna Award and the Dalmatian transfers move the
  reserve with no date gate.
- how one block's N listed states split into engine order instances, and therefore whether
  `ratio` is the whole list's share or each instance's. Do not derive a per-state figure from it.
- what an `area`-less buffer means for which orders may draw on it. No sizing argument here rests
  on it.

**E4c debt, pre-existing and unresolved (`WA_AI_MILITARY_ECONOMY.md`):** FIN's non-yielding buffer
sum is order 2 (0.5) + order 3 (0.25) + order 9620 (0.15) = **0.90**, over the 0.75 per-country
budget. It was 1.00 before this change and the split reduced it; closing the rest means retuning
the winter-war blocks, which belong to a different subject.

It intentionally coexists with `WA_AI_MILITARY_ARCHETYPE_committed_minor_releases_home`: the
generic area-defence release still stands down, while this explicit reserve keeps the requested
quarter at home.

The remaining engine arbitration is unmeasured: existing area-defence orders can persist after a
negative `garrison`, and the realised share of separate buffer orders must be checked in a
campaign. The verification is a boot parse check plus a campaign read for the six countries in a
German-faction war, including a safe-war window where `total_commitment_active` is true, carrying
four readings:

1. **divisions PER LISTED STATE**, not a total - the even-spread claim is the whole change, and
   Fix 110 is the precedent for it failing silently;
2. at least one FRONTIER state garrisoned in each country, which is the owner's actual request;
3. the buffer order states per country BEFORE and AFTER the Second Vienna Award and the Dalmatian
   transfers - the partial-ownership and friendly-versus-owned test;
4. the realised home share against 0.15 / 0.10, plus FIN's stacked areadef share. At or above
   70 % areadef is the failure signature the `minors_home_first` lesson names: a minor held at
   home rather than under-asked.

### What it replaced (all deleted 2026-08-25, `[allied-total-commitment]`)

Per-tag releases: `ALLIES_pacific_quiet_release_garrison` (AST/NZL/RAJ), `CAN_FRONT_release_home_garrison`
(never armed - its `num_divisions > 11` bar sat above Canada's 4-9 division army, MEASURED campaign
`8f9b5653`: 100 % areadef home garrison in 4 of 5 saves), and the verdict
`pacific_commonwealth_garrison_releasable`. Kept: `RAJ_core_front_requests`' own `-5000` (the
OPPOSITE case - garrison stays released while RAJ fronts against Japan at home).
Legacy deletions in the same pass: `CAN_focus_on_europe` (flag+date gate),
`CAN_sync_invasions_on_europe` (dated no-ops; the five `country_owns_front_control_area_*` ownership triggers it
owned are now `always = no`), both `canada_is_a_special_snowflake` blocks, `ALLIES_allied_minors_make_way`
(tag-listed, date-gated suppression of the African fronts - the opposite of this rule),
`SAF_help_in_africa_1_DIPLOMACY`, two zero-payload COMMONWEALTH.txt blocks, four empty country files.
`AST_defend_home` / `NZL_defend_home` were re-gated from `always = yes` onto `home_theatre_threatened`.

### Behaviour by scenario (the setup-agnostic walk)

| Scenario | Verdict | Result |
| --- | --- | --- |
| CAN/AST/NZL/RAJ/SAF at war, home safe, fit | commitment ON | garrison released, Africa areas at net +100, +60 African requests, Europe demand after foothold |
| Japan enters (or prepares) the war | Pacific Commonwealth (AST/NZL/RAJ) flip to threatened | release OFF in one pass; `minors_home_first +50` and the Japan-war buffer blocks take over; RAJ's own `-5000` keeps its army on the Asian fronts |
| Enemy lands on a dominion core / hostile border war (any setup) | threatened | same stand-down, no tag involved |
| Any minor before it builds past 10 military factories (NZL/SAF for years; ETH at its 8) | not fit | home-bound - the owner's uniform fitness rule (floor raised 5 → 10 on 2026-08-27), not an oversight |
| Committed minor of ANY other faction (e.g. an Axis minor at war only with distant enemies) | commitment ON | garrison released; direction pulls are Allies-only, so movement depends on that faction's own pulls - stated, accepted residual |

### Known limits

- The `garrison` type has NO engine documentation; `-5000` = force-off is WA convention. **Owner
  imgui 2026-08-27 (campaign `24933fb9` resumed, CAN): the entry is armed, held, and summed with
  `minors_home_first` into ONE row at -4950 — yet the home engine areadef orders kept their
  divisions.** So the value reaches the engine but does NOT empty existing engine area-defense
  orders; emptying the mainland needs a catcher (`put_unit_buffers`), which is what
  `..._empty_mainland` does. The same read is the first direct proof that same-type/same-target
  `ai_strategy` entries SUM (the cross-AREA variant of the question stays open).
- Two `put_unit_buffers` blocks on the same area become TWO separate orders (lessons-measured on
  the USA `unit_buffer_for_europe_*` 1→N split); how the engine arbitrates when their combined
  requests exceed the army is UNKNOWN. `..._empty_mainland`'s 0.75 is therefore sized as its own
  order ("most of a committed army stages in Britain"), not as pool arithmetic with
  `defend_britain`'s 0.25. Also ASSUMED: continental (Europe/Africa) fronts drawing divisions
  out of a britain-area buffer — the feed mechanism has never been measured; the next campaign's
  probe (zero CAN divisions in Canada AND CAN divisions appearing on continental fronts) tests
  both at once. If ~25 % still parks home while committed, the two-order arbitration is the
  first suspect.
- Divisions under NO order (the H3 buffer/no-order ceiling of `minor-expeditionary-fitness`) are
  beyond every lever here; the campaign probe measures whether the released areadef divisions
  actually convert into front/buffer orders abroad.
- `home_theatre_threatened` arms on presence/preparation, not on capability projection: a surprise
  naval invasion by a non-Pacific power (no wargoal visible) is caught only at the
  enemy-on-a-core term, i.e. after the landing. Bounded by the same `abort_when_not_enabled`
  stand-down.
- **Stand-down cadence is ASSUMED, not measured.** How often the engine re-evaluates `ai_strategy`
  `enable`/`abort` blocks is not documented anywhere WA has read; every "in one pass" above means
  "at the next engine strategy re-evaluation", whose interval is unknown (believed sub-weekly from
  how fast gated blocks appear/disappear in `imgui show ai-strategy`, never timed). The worst-case
  window between the threat flipping and the garrison actually standing back up is that interval
  plus the engine's own areadef re-staffing time - unquantified; the campaign probe (b) bounds it
  empirically at 3 months.
- **The non-Allied population that passes `total_commitment_active`** (minor + at war + faction/subject
  + >10 mil factories + home safe): historically, Axis Balkan minors in the window where they are at
  war with distant Allies only (HUN/ROM/BUL before Barbarossa; the SOV border war then flips them to
  threatened), plus symmetric ahistorical cases. MAN/SIA-class Co-Prosperity minors border their
  enemies and stay threatened. These release their areadef garrison but receive NO direction pull
  (the pulls are Allies Faction blocks) - stated, accepted residual; their own faction files own any
  movement.

## 24. The bulwark guest gate - no Commonwealth army on French soil before France is ready ([bulwark-guest-gate], 2026-08-27)

Owner rule (feedback save, Battle of France): on the **historical AI difficulty**, Commonwealth
deployment onto FRENCH territory (metropole AND French North Africa) waits until France has shed its
`FRA_disjointed_government*` idea family. Symptoms it removes: RAJ piling divisions into a standing
France, and ~14 Commonwealth divisions lined up on the French side of North Africa before the fall.

- Control panel: `WA_AI_MILITARY_western_bulwark_accepts_guests` (`WA_AI_MILITARY_triggers.txt`).
  Open when ANY of: not `WA_AI_DIFFICULTY_is_historical` (the difficulty axis, owner's explicit
  choice over `is_historical_focus_on`); `fall_of_france` global flag; no living, non-capitulated,
  in-faction bulwark (`WA_AI_CONFIG_MILITARY_is_western_european_bulwark`) still holding a
  disjointed-government idea (`doesnt_have_disjointed_government`, FRA_scripted_triggers.txt - now
  covers all FOUR variants incl. `_bloc_path`).
- Consumers (positives gate in `enable`, never a compensating bid against a live positive - the RAJ
  -100 was already E2-saturated at a net +50): `ALLIES_europe_first` (its SE-Asia sink split out to
  `ALLIES_southeast_asia_sink`, NOT gated), `ALLIES_committed_minor_theatre_boost_europe`,
  `ALLIES_committed_minor_join_north_africa` (split from `join_africa`; the East-Africa +60 is not
  gated), and the ENG BEF pair `ENG_bef_in_europe_FRONT`/`_THEATRE`.
- **The brake half (2026-08-27, owner report: RAJ divisions in BEL/HOL mid-Battle of France).**
  Gating the positives is not enough: a total-commitment released army (§23) still reaches the only
  live European fronts through engine default assignment on the flat area_priority baseline, with no
  CAPS veto applying to a fit, home-safe member. `WA_AI_MILITARY_ALLIES_overseas_guests_wait_for_bulwark`
  (`FACTION_ALLIES_FRONT.txt`) puts `front_unit_request -100` on European ground — one
  `state_trigger = { WA_AI_MILITARY_is_european_ground_barred_to_guests }` since 2026-08-31,
  replacing the five french area keys it shipped with — for the audience trigger
  `WA_AI_MILITARY_is_overseas_guest_refused_by_bulwark` (allies member, at war, capital outside
  Europe, gate closed). **The colonial leg ([bof-commonwealth-posture], 2026-08-31):** a sixth
  entry in the same block, `state_trigger = { WA_AI_MILITARY_is_western_bulwark_colonial_ground
  = yes }` at -100 - non-European states the bulwark's BLOC controls - because `north_africa` is
  one ai_area Morocco->Egypt and an area key cannot brake the French side without braking Egypt.
  Controller-keyed, so Vichy/Torch ground leaves the set by itself, and the whole block still
  stands down when the gate opens. The RAJ Country veto also gained its missing `benelux` entry
  (`COUNTRY_RAJ_FRONT.txt`).
  **BLOC, not the bulwark tag - the correction campaign `a2ad5f20` forced (2026-08-31).** The
  first version read `CONTROLLER = { _is_western_european_bulwark }`, i.e. `original_tag = FRA`,
  and covered essentially nothing: MEASURED over the ten Maghreb states in five Battle-of-France
  saves, the split is **FRM 4 / FRN 3 / FRT 2 / FRA 1** - the empire is held by FRA's SUBJECTS,
  and Gabès (665, the one state the dominions actually concentrated on, 5-7 divisions in every
  pre-fall save) is FRT. The Levant mandate is FRS, same shape. `_is_western_european_bulwark_bloc`
  (CONFIG) adds `OVERLORD = { _is_western_european_bulwark }` so the test follows the archetype
  rather than naming a second tag, and the state term became `NOT = { is_on_continent = europe }`
  so the Levant is covered too and no metropolitan state is vetoed twice by area AND state key.
  **The general rule: a colonial-ground test must ask about the BLOC. Naming the metropole's tag
  is the French twin of the Italy-flip lesson.** This is NOT the counter-bid the 2026-08-25 ruling forbids: during the brake
  window every positive on those five areas is enable-gated off by the same trigger (or off by
  date/flag), so the -100 never nets against a live bid - it suppresses the engine default only. The
  European-capital exclusion is the ECONOMY.md 2.4 escape hatch: no member defending its own or a
  neighbour's homeland (BEL/HOL/FRA/ENG/POL) can be vetoed. **A second exclusion was required by
  the colonial leg (2026-08-31):** the bulwark's own colonial subjects have NON-European capitals
  (FRM 461, FRT 458, FRS 554 — MEASURED) and sit in the Allies through their overlord, so they
  passed the audience and the colonial leg would have vetoed them off their own soil — the exact
  starvation shape ECONOMY.md 2.4 rule 4 names. `_is_overseas_guest_refused_by_bulwark` therefore
  also excludes `WA_AI_CONFIG_MILITARY_is_western_european_bulwark_bloc`.
- Residual, stated: while the gate is closed, the whole `europe_first` block is down, so its
  `north_africa +75` does not reach EGYPT either; the Egypt cover in that window is the anglo-major
  `ALLIES_war_against_ITA_north_africa_THEATRE` +100 and `ALLIES_theatre_boost_north_africa` (id
  447), both untouched. Ahistorical difficulty: gate always open, brake never arms, behaviour
  unchanged - if the owner's reported game ran non-historical difficulty, the symptom persists there
  by the standing owner ruling (non-historical never waits); flag to the owner if it recurs.
- **Why the leg is one CONTINENT key and not a list of areas, and why the probe below must count
  FRONTS, not divisions (2026-08-31, campaign `a2ad5f20`).** Seven dominion sightings on
  French/Belgian soil during the Battle of France decompose into exactly three kinds, and only one
  is a posture problem: **a front** — RAJ's Army 10 held a Rhine front whose path runs
  Alsace-Lorraine (area `france`) + Moselland/Baden/Württemberg (area `germany`), an area the brake
  did not name; **transit** — three divisions standing in France or Belgium whose army orders point
  at Norway or Tunisia, two of them on German-controlled ground, which no `ai_strategy` type can
  forbid (nothing stops a division crossing a province); and **a garrison elsewhere** — one division
  on the Egyptian tripwire order (9618, states {452, 960}) sitting at the Marseille port en route,
  i.e. §20 working. Divisions of the last two kinds appear in any monthly save and are not evidence
  the brake failed. An enumerated area list is always one theatre short — `germany` here, Norway
  (`scandinavia`) next, the Winter-War expedition to Finland after that — so the five french keys
  were replaced by `is_on_continent = europe`, which also settles per state and so removes the
  straddling-front question entirely. **Prevented is not evacuated (ASSUMED):** the sibling rule for
  a negative `garrison` is that it stops new assignment without emptying an existing order, and
  nothing measures `front_unit_request` either way — so the claim is "no new dominion front in
  Europe", not "the existing one vanishes". If a campaign shows the order surviving, the remaining
  lever is a `put_unit_buffers` catcher (the §23 mechanism).
  **The Sea Lion carve-out is what makes a continent key safe.** The British Isles are European
  ground, so without it the leg would veto the entire Commonwealth off the defence of Britain — the
  §2.4 starvation shape, and the compound of the accepted risk below. The trigger therefore excludes
  soil the mission owner **OWNS** — its islands plus Malta, Gibraltar and Cyprus, not the Isles
  alone. Owner and never controller: an invader flips the controller and a landing is exactly when
  the dominions must be free to fight there, while ground the owner merely OCCUPIES (a liberated
  bridgehead, an occupied Norway) must stay barred — a controller-based carve-out un-bars precisely
  the continental soil the gate exists to protect. On the historical path
  `fall_of_france` has already opened the gate before any landing, so this is insurance for the
  ahistorical branch, not the common case.
  Accepted risk, recorded and now narrower: on an ahistorical branch where France survives and keeps
  a disjointed-government idea indefinitely, guests stay barred from CONTINENTAL European ground
  with no bound — British soil excepted, which is the case that would have starved a real defence.
- Probe: pre-fall saves show zero RAJ/dominion divisions holding a FRONT ORDER whose path lies in
  France, the Benelux or the Rhine (`plans.py --fronts` + `--armies`, not a `--where` headcount);
  zero Commonwealth divisions on bulwark-bloc-controlled North-African states while FRA still holds
  the idea; the BEF deploys only after the idea is gone; post-fall behaviour identical to pre-gate
  campaigns.

## 25. France fights the Battle of France, not the empire ([fra-battle-of-france], 2026-08-27)

Owner report: ~20 FRA divisions in North Africa / Corsica during the Battle of France, Italian
border wide open. Three levers, all Country-layer FRA, all gated on dynamic state:

- `WA_AI_MILITARY_FRA_homeland_invaded_recall_colonials_THEATRE`: `area_priority -90` on
  `north_africa`, `mediterranean` (Corsica sits in region 373 of that area) and `middle_east` while
  `WA_AI_MILITARY_home_threatened` (defend_core or surrender_progress > 0.05) and at war.
- `WA_AI_MILITARY_FRA_alpine_front_FRONT`/`_THEATRE`: `front_unit_request +100` and `area_priority
  +100` on `south_france` while an enemy is an Italian homeland power (geographic gate, armistice-flip
  safe - never `tag = ITA`) and FRA is not capitulated - the Armee des Alpes.
- `WA_AI_MILITARY_FRA_defense_of_the_colonies_FRONT` re-armed: the economy pass had zeroed its 13
  colonial `garrison` entries (no-op); they are back at the -5000 negative-garrison release
  convention (§4/§16; the pre-economy value was -200) and GATED on `home_threatened`, so
  peacetime/phoney-war colonial policing is untouched. The all-zero
  `FRA_ignore_garrisons_until_invasion_start` no-op block was deleted.
- Probe: a Battle-of-France save shows FRA North-Africa+Corsica division count falling once
  surrender_progress > 0.05, and >= 2 FRA divisions on the south_france fronts while an Italian
  homeland power is an enemy.

## 26. Gulf garrisons are Indian - the Kuwait standing watch and the Aden delegation ([raj-gulf-garrisons], 2026-08-27)

Extends the §16 delegated-mission family (identity CONFIG trigger + availability verdict + exclusive
ENG fallback). Owner rule: RAJ garrisons Kuwait and Aden to relieve British divisions.

- Kuwait: the threat-gated mission (§16) is UNCHANGED ("a guard needs something to guard against" -
  kept, not refuted). New STANDING watch on top: `RAJ_kuwait_standing_watch_available` (same
  availability terms, no division-count bar, `ENG at war`, explicitly `NOT ENG_kuwait_guard_active`)
  drives `COUNTRY_RAJ_THEATRE_kuwait_standing_watch` (`put_unit_buffers` 656 ratio 0.02, order 9209).
  The moment the Gulf approach is threatened the sized mission tiers take over.
  **`gulf_approach_massed` gained an intent term ([bof-commonwealth-posture], 2026-08-31)**: the
  masser must also be at war with ENG, hold a wargoal, be justifying one, **or sit in an enemy's
  ideological camp** (`WA_AI_MILITARY_is_in_an_enemy_ideological_camp`). Without any such term a
  NEUTRAL Iraq's peacetime home army (IRQ 3 divisions in Dhi Qar, no wargoal) armed the 0.15 surge
  tier from May 1940 and put ~7 scheduled RAJ divisions on Kuwait during the Battle of France. The
  0.05 watch tier and `_imminent` (unchanged, massing still counts there) keep the pre-war floor.

  **Why the wargoal limbs cannot carry this alone — MEASURED, and it is a general lesson about
  client states.** Iraq can never hold a wargoal against Britain: `IRQ_anglo_iraq_treaty`
  (`common/ideas/iraq.txt`) carries `rule = { can_not_declare_war = yes }`, and the focus
  `IRQ_the_habbaniya_incident` fires `irq_armor.805`, which removes the idea and calls
  `declare_war_on` with `generator = { 656 }` **in the same tick**. Kuwait is not coveted; the war
  is fabricated around it. So `has_wargoal_against` / `is_justifying_wargoal_against` are
  structurally unreachable — not merely late — and every "did it lose the guarantee / join a
  faction / lose the treaty idea" tell changes on the war day itself, at zero lead.
  The ideological camp is the only signal with real lead: on campaign `a2ad5f20` Iraq's fascism
  popularity ran 33 % (1940.9) → 43.15 % (1941.1) → 55.15 % (1941.3), the government flipped
  ~1941.3.20, and the war came 1941.4.24 — so the 0.45 bar (the same bar `IRQ_seize_power` is
  gated on) arms the surge roughly two months ahead, against ~35 days for the government flip.
  **Neutrality is not enumerated in that trigger**: it is the absence of a camp, and including it
  would read every neutral neighbour's home army as hostile — the original false positive.
- Aden: was a flat ENG buffer (0.075, order 6 inside `ENG_protect_home_THEATRE`). Now a delegated
  mission: `ENG_aden_guard_active` (at war + 659 in friendly hands, no threat term - the Red Sea
  watch is continuous), delegate verdict `RAJ_aden_guard_available` (Kuwait-shaped) + wrapper
  `commonwealth_aden_guard_available`; RAJ writer `COUNTRY_RAJ_THEATRE_guard_aden` (0.04, order
  9210); ENG pair `defense_of_aden_delegated` (0.02, order 18) / `_fallback` (0.075, order 19).
- All three RAJ verdicts (Kuwait mission, standing watch, Aden) read `delegate_force_floor`, NOT
  `army_still_operational`: the latter's collapse-calibrated bars (41 divisions, eq 0.9) sit above a
  healthy reserve-quality colonial army (RAJ measured ~30 divisions in 1941 on `8f9b5653`) and would
  keep the missions permanently disarmed. Owner order 2026-08-27; same ruling as the East-Africa
  dual verdict - the floor's eq 0.45 term still keeps a hollow delegate from releasing ENG.
- Probe: with RAJ available - INCLUDING while JAP is still neutral, the window where RAJ's engine
  areadef park competes hardest - saves show RAJ divisions physically standing in 656/659 and ENG's
  contingent there at or below its 0.02 floors; with RAJ dead/unavailable, ENG back at 0.075 on Aden.

## 24. Couches techniques x echelons de portee (layers refactor 2026-08-29)

Two four-part models coexist and are ORTHOGONAL; never conflate their vocabulary:

- **Echelons de portee** (this document): Default / Region / Faction / Country - WHO a strategy
  file speaks for. Unchanged by the layers refactor.
- **Couches techniques** (`documentation/WA_AI_LAYERS.md`): declaration / observation / decision /
  consumption - WHERE a fact lives. Every `allowed`/`enable` block of every echelon now names a
  layer-3 gate trigger instead of carrying raw engine terms; the gate bodies moved VERBATIM to
  `common/scripted_triggers/WA_AI_MILITARY_<DOMAIN>_gate_triggers.txt` (FRONT / INVASION /
  THEATRE / DIPLOMACY / MISC), one trigger per strategy, named for the strategy's intent.

A Country file (echelon) contains consumption-layer blocks (couche) whose `allowed = { tag = X }`
addressing stays in place; only the arming conditions moved. The control panel
(`WA_AI_MILITARY_triggers.txt`) keeps the behavioural SWITCHES; the `_gate_triggers` files hold
1:1 gates - do not merge the two roles. Diagnosis: `event wa_explain_naval.1` shows the pattern;
`python tools/check_ai_layers.py` holds the discipline (ratchet).

---

## 27. Organic invasion discipline and naval posture (`[naval-invasion-discipline]`, 2026-09-25)

Design source: `documentation/AI_INVASION_COEXISTENCE_PROPOSAL_2026-09-25.md` (audit of Sheep's
Kaiserreich Japan AI: `documentation/AI_NAVAL_KR_JAPAN_AUDIT_2026-09-25.md`). The scripted landing
calendar and ENGINE-planned ("organic") invasions coexist under one rule: **a scripted landing is
never braked by an organic rule** (it does not pass through the engine - `create_unit` on the beach),
and **while the calendar claims a country's invasion planning** (a reservation it holds, §22, or a
scripted freeze, §10 - `WA_AI_LANDING_has_scripted_claim`) **every organic rule steps aside**: the
calendar's own brakes govern, unchanged. Outside such a claim, organic invasions obey:

| Rule | What | Where |
| --- | --- | --- |
| R1 | Per macro-theatre (WEST = europe + africa + middle_east, EAST = asia + australia): while a MAINLAND state (not an island) changed hands between this major and an enemy in the last 60 days, organic invasions in that theatre get -200 - except against an enemy already past 50 % capitulation | `WA_AI_MILITARY_INV_organic_hold_west/_east`; marker in `on_state_control_changed` (`WA_AI_misc_on_actions.txt`) |
| R2 | One organic beachhead at a time per theatre: 90-day per-country freeze after an organic landing | `WA_AI_MILITARY_INV_organic_freeze_west/_east`; marker `on_naval_invasion` → `WA_AI_LANDING_register_organic_landing` (skips scripted spawns via the `WA_AI_scripted_invasion_fix` idea) |
| R3 | Leash: -200 beyond 3000 km of a coast held by us / a co-belligerent / faction / subjects, -100 beyond 800 km; targets < 50k population wait for their owner's 70 % capitulation | `WA_AI_MILITARY_INV_organic_leash` |
| R4 | Every landing - scripted or organic - flags its state a beachhead for 45 days, **renewed monthly while it is still cut off and contested** (no neighbour outside the beachhead held by its controller / a subject / faction member / co-belligerent, and at least one enemy-held neighbour - an island lapses); `front_control rush_weak` priority **360** (8 days in 14, state_trigger only) + `front_unit_request` +50 on it and its neighbours. A FRONT order: the §10 freeze does not block it | `WA_AI_MILITARY_DEFAULT_FRONT_beachhead.txt`; markers in `WA_AI_DIVISION_spawn_invasion` and `on_naval_invasion`; renewal `WA_AI_LANDING_beachhead_monthly_tick` |
| R5 | Permission open 90 days, no organic landing, no scripted claim, **no live named plan** → -9999 on every organic plan for 7 days in 90 (switch `WA_AI_LANDING_stall_reset_enabled`) | `WA_AI_MILITARY_INV_organic_stall_reset`; named plans: `WA_AI_MILITARY_country_owns_invasion_named_plan` (ownership file - add a line with every new block that names targets) |
| T1 | The Japanese southern-expansion windows' INVASION halves stay off while the calendar reserves that phase's target for Japan (a target held by another controller falls back to the old behaviour - accepted debt: the three target tags are the blocks' own payload) | `WA_AI_MILITARY_should_jap_southern_expansion_*_invasion` |

Fleet side:

| Rule | What | Where |
| --- | --- | --- |
| N1 | Naval goal `naval_invasion_support` 4-15 → **12-24**: an important invasion outranks routine escort and training; critical convoy lanes keep the top | `common/ai_navy/goals/goals_generic.txt` |
| N3-A | Monthly fair-share ratio: each enemy splits its fleet over its own enemies by strength; `ratio = Σ_E S(E) / S(enemies of E)`; S weights in `common/script_constants/wa_ai_naval.txt`; posture flags with hysteresis (inferior > 1.5 / < 1.3, superior < 0.8 / > 0.9) | `WA_AI_NAVAL_posture_effects.txt` (one global sweep per month) |
| N3-B | Per sea region, the engine's `has_enemy_naval_control`: B1 avoid a lost sea while inferior (`naval_avoid_region` +500, one GENERATED block per region); B2 no organic invasion of a coast whose controller holds the adjacent sea | GENERATED by `tools/gen/gen_naval_sea_control.py` (reads the flag lifetime `@WA_AI_NAVAL_SEA_FLAG_DAYS` from the posture file); B2 `WA_AI_MILITARY_INV_organic_contested_sea` |
| N4 | `naval_invasion_dominance_weight` +50 on top of the base 50 while organic invasions are permitted | `WA_AI_NAVAL_DEFAULT_invasion_path_supremacy_organic` |
| N6 | `MAX_FULLY_TRAINED_SHIP_RATIO_FOR_TRAINING` 0.8 → 0.99 (owner decision) | `05_defines.lua` |
| N7 | Mediterranean Fleet `naval_dominance` normalised to the documented 100 ceiling | §21 |

**Strait of Sicily supply exception [libya-sea-access].** The N3-B avoidance decision for 29
and the Axis Royal Navy precaution for 29 (+100) both yield to
`WA_AI_NAVAL_should_keep_libya_route_open`. An Italian homeland power (§11) qualifies when
it or a subject controls any province in Libya or Cyrenaica (regions 215 and 328). The
generator reads states 448–451 and 661–663. Province control covers a contested state's last
tile. An ally alone, legal ownership without control and impassable desert 273 do not qualify.
The decisions check current control when evaluated. Monthly lost-sea flags, the Ionian Basin
(269) and all other seas retain their existing rules.

The Axis precaution for 29 lives in `WA_AI_NAVAL_FACTION_AXIS.txt` and reuses the original
German faction decision. Home defense and landing support read both updated decisions. A lost
strait can therefore become a home-defense target off Sicily. **ASSUMED** Removing avoidance
can expose ships to attack. It cannot establish that supplies reach a port. Use the Libya
line of `event wa_nid.1 ITA` to check the decisions and inspect actual traffic separately.

**Italian submarine passage [italian-sub-raiding].** Both Gibraltar crossings use
`GIBRALTAR_STRAIT` in `map/adjacency_rules.txt`. With enemy-held Gibraltar (118), the enemy
and contested rules already bar surface fleets, troops and trade. The extra disable condition
closes the remaining submarine passage for a wartime Italian homeland AI (§11). The existing
`GIBRALTER_BLOCKED_FOR_COUNTRY` flag remains independent.

| State control at evaluation | Extra Italian restriction |
| --- | --- |
| Enemy Gibraltar, Suez (923) outside our side | On |
| Either exit controlled by us, a subject, faction ally or country fighting alongside us | Off |
| Both lost again to enemies | On |
| Neutral Gibraltar, human Italy, peace or another homeland | Off |

This decision is independent of Libya. State control releases the extra restriction even if
the canal itself is damaged. Ordinary access rules still apply. Both directions share a rule,
so submarines already outside may be unable to return. Neutral routes remain open for trade
and may also carry submarines. This does not cancel missions or relocate existing fleets.

**MEASURED** In 1.20.2.1, the convoy raid objective's importance calculation at
`1420864a0.c:32–50` reads `convoy_raiding_target` (0x6c). The strategy table at
`142a51cb0` maps `naval_convoy_raid_region` to 0x59. **ASSUMED** The effect of that regional
weight on mission assignment remains unverified. The passage rule does not depend on it.
Use `event wa_nid.1 ITA` to inspect the two controllers and the decision, then verify actual
passage and missions in observer mode.

**Accepted coarseness.** WEST lumps the Eastern Front with the Channel and the Mediterranean: a
Germany advancing in Russia holds organic landings against Britain too, unless a named plan
(Sealion, Norway, Denmark) is live. That is the owner's "no dispersion" rule, not a defect.

**Maintenance of the named-plan mirror.** `WA_AI_MILITARY_country_owns_invasion_named_plan` mirrors
by hand every block with `invade` ≥ 1000, `invasion_unit_request` ≥ 300 or a positive
`naval_invasion_focus`. A block added without its line is wiped by R5 for 7 days in 90. Probe after
any change to an invasion file: list those blocks (the census script in the design doc's session,
or `grep -n "invade\|invasion_unit_request\|naval_invasion_focus"`) and check each enable appears
in the mirror.

**Not taken** (owner decisions / reviews): taskforce templates, naval production changes, the other
training/XP defines, `AREA_DEFENSE_SETTING_COASTLINES = false`, dominance lists for the Pacific, and
a posture garrison release (a negative `garrison` does not empty existing area-defence orders
without a catcher buffer - lessons log).

**Brake stack against a named plan** (a Faction/Country block that writes +1000 on its own beach -
D-Day 15/1016, the Japanese phases, Torch). Worst case, all brakes on the same state; that same-type
entries sum is MEASURED for `garrison`, ASSUMED here; that the country and state forms of
`invasion_unit_request` add together is ASSUMED:

| Calendar | This change | Pre-existing | Net on the named beach |
| --- | --- | --- | --- |
| On (claim live) | 0 - every organic rule steps aside | reservation -200, freeze -200, home -200, Allied foothold cap -100 | as before this change |
| Off | R1 -200, R2 -200, B2 -200, R3 small-target -100 (R3 distance 0: named beaches sit < 800 km from a held coast - ASSUMED for every Japanese phase state) = -700 | home -200, foothold cap -100 | worst 0, typical +300 to +800; R5 never (yields to the named plan) |

**Cadence, t0/t1/t2.** How often the engine re-reads an `ai_strategy` `enable` is not documented
(interval I, ASSUMED). R5's window is 7 days in 90; R4's pulse is 8 on / 6 off:

| I | R5 (7 / 90) | R4 pulse (8 / 14) |
| --- | --- | --- |
| 1 day | fires every stuck quarter, lasts 7 days | pulses as designed |
| 7 days | fires every stuck quarter, lasts ~7 days | aliasing: on or off for a week at a time |
| 14 days | fires in ~half the stuck quarters | on for 14 days with p = 8/14, then re-drawn |
| 30 days | fires in ~1 stuck quarter in 4 | effectively always on or always off for a month |

R4 renewal: the beachhead flag lives 45 days and the renewal runs once per month (claim flag 20 days):

| t | Event | Flag left |
| --- | --- | --- |
| 0 | landing, flag set | 45 d |
| ≤ 31 | first monthly renewal, still cut off → re-set | 45 d |
| ≤ 62 | second renewal | 45 d |
| breakout at t_b | next renewal skips it | expires by t_b + 45 at the latest |

A month is at most 31 days, so a cut-off beachhead is renewed before its flag can lapse.

The harness prints `pulse` so one console read settles the live state; if I turns out to be long,
widen R5's ON and drop R4's pulse (`@...PULSE_ON` in `WA_AI_LANDING_triggers.txt`).

**ENGINE FACTS ASSUMED** (the harness `event wa_nid.2` prints what it can): `on_naval_invasion`
fires for engine landings (the scripted guard makes a scripted firing harmless); `distance_to`
reads kilometres; inside an `invasion_unit_request` `state_trigger`, FROM is the enemy and FROM.FROM
our country (install doc, section `front_unit_request` / `invasion_unit_request`);
`num_ships_with_type@<carrier|capital|screen|submarine>` partition the fleet (the harness checks sum
= `num_ships`); `has_enemy_naval_control` / `has_naval_control` take a literal region id in script
(vanilla uses them only in faction goals); -200 floors an `invasion_unit_request` (§10's standing
assumption); -9999 cancels an existing plan.

**Probe**: `WA_TLM_nid_*` (TLM doc §6j); harness `events/wa_test_naval_discipline.txt`.

## 28. Scripted-landing support (`[scripted-landing-support]`, 2026-12-10)

From 28 days before each scripted invasion of the KDE calendar, every AI country that lands a wave asks
`naval_dominance` 100 on the sea regions touching its beaches and `strategic_air_importance` +100 000 on
the strategic regions of its targets; the request ends when the attempt executes, fails without retry or
expires. Everything is GENERATED by `tools/gen/gen_ai_landing_support.py` (strategy files
`WA_AI_NAVAL_DEFAULT_landing_support_generated.txt`, `WA_AI_MILITARY_DEFAULT_AIR_landing_support_generated.txt`);
the air file also cancels, for the beneficiary only, every negative air writer on those regions
(`home_only` excepted). Spec, NET table and per-operation IDs:
`documentation/WA_AI_SCRIPTED_LANDING_SUPPORT_SPEC.md` §7 and `WA_AI_SCRIPTED_LANDING_SUPPORT_CATALOGUE.md`.
**Probe**: `events/wa_test_explain_landing_support.txt` (`--interpret landing`).

## 29. Home supply hub defence (`[sov-hub-defense]`)

**MEASURED** The three `WA_AI_CONFIG_uses_<profile>_hub_defense` switches in
`WA_AI_CONFIG.txt` select the current country independently of construction or
doctrine. Change the corresponding `always = yes` to `always = no` to disable one.
The three plans require an AI that has not capitulated and war with any major.
SOV and CHI require surrender progress strictly above 1%. France arms on an OR of
three conditions: (1) own surrender progress strictly above 2% (`fra_hubs.surrender`),
(2) its Belgian glacis (`WA_AI_CONFIG_is_fra_hub_glacis` = `BEL`) fighting a common
enemy with surrender progress strictly above 20% (`fra_hubs.bel_surrender`) and
enemy-controlled Belgian core soil (`WA_AI_MILITARY_is_fra_glacis_collapsing` — live
surrender and territory control, never `has_capitulated`, so post-liberation recovery
disarms it), or (3) historical setup in calendar year 1940
(`WA_AI_CONFIG_is_fra_hub_historical_1940`: `is_historical_focus_on = yes`,
`1940.1.1`–`1940.12.31`). The two dynamic branches keep ahistorical coverage intact.

**MEASURED** The maps in `tools/gen/gen_sov_hub_defense.py` and the groups
`sov_hubs`, `fra_hubs` and `chi_hubs` in `common/script_constants/wa_ai_theatre.txt`
define the following requests. Depth counts state borders behind contact.

| Profile | Eligible geography | Rear depth | Per held land node | Total request ceiling | Nodes per state |
|---|---|---:|---:|---:|---:|
| SOV | 123 states from the western approaches through the Volga to Perm, Sverdlovsk, Chelyabinsk and Magnitogorsk. Excludes Tyumen and the Far East | 2 | 3% | 150% | 4 |
| FRA | 24 mainland states including Paris (32 starting nodes; state 28 Alsace-Lorraine is transit-only and excluded from hub funding), excluding Corsica (no land links) and colonies | 1 | 4.5% | 150% | 3 |
| CHI | 74 states in north, central, southern and inland China (23 starting nodes). Excludes Manchuria, Xinjiang, Hainan and Taiwan | 2 | 5.5% | 150% | 2 |

**DERIVED / ASSUMED** France's 4.5% (`45/1000`) share is calibrated on four May 1940
BHU saves (102–105 FRA divisions) and June 1940 campaigns (98–101 divisions) so the
engine's initial minimum request `int(N × 0.045 × 0.5)` stays `>= 2` divisions per hub
down to 89 divisions (2/4/6–7 divs for 1/2/3-hub states). `budget_permille = 1500`
(33 hubs > 29 fundable mainland nodes) removes any artificial budget cutoff across the
mainland states; state `28` (Alsace-Lorraine, 3 nodes) stays in `is_fra_hub_state` for
Ring-0 contact and traversal into `17`/`18` but is skipped unconditionally by
`WA_AI_MILITARY_should_keep_fra_reserve` so hub buffers do not stack on top of active
Maginot front divisions. `rear_depth = 1` keeps orders focused on the active contact
ring plus one state behind (5 hubs / 22.5% in Phoney War → 10–11 hubs / 45–49.5% during
Fall Gelb → 16 hubs / 72% if Italy joins). **ASSUMED** Where the 6 buffer divisions
freed from `28` reallocate, actual assigned divisions per hub, and front-line drain
under GER+ITA remain unmeasured until verified with `plans.py` on a live May–June 1940
campaign save. China's 5.5% (`55/1000`) share and `budget_permille = 1500` (27 hubs >
23 starting nodes) are calibrated on BHU `753b1a53` (125–164 CHI divisions in 1937–1938,
73–79 divisions in 1939–1944) so the engine initial minimum `int(N × 0.055 × 0.5)` stays
`>= 2` divisions per hub down to 73 divisions; actual assigned placement and front-line
drain after warlord absorption remain **ASSUMED** until measured in `plans.py`.

**MEASURED** In `WA_AI_misc_on_actions.txt`, the weekly `WA_AI_MILITARY_refresh_hubs`
runs after `WA_AI_MILITARY_update_posture`. Its cleanup stays outside the AI and
capitulation checks. It clears each country's saved state references and its own
profile's state markers, including lost states. A current or former participant
with markers is revisited even after peace, disablement or player takeover.

**MEASURED** In `WA_AI_MILITARY_THEATRE_gate_triggers.txt` and
`WA_AI_MILITARY_sov_hubs.txt`, depth zero starts at a passable controlled state
in the map bordering a passable enemy-controlled state, even beyond the map.
The walk extends through directly controlled states, including transit states
without hubs. Allied or warlord control does not count. A breakthrough entirely
within one state can escape detection. Each depth is visited before the next,
with first discovery breaking ties. Only held land nodes count, including new
construction. A port alone does not count.

**MEASURED** France, China and pre-1942 SOV accept all such contacts. Starting
on 1 January 1942, `WA_AI_MILITARY_is_defensive_hub_contact` accepts a Soviet
contact only against a non-capitulated enemy with a published hold (0). For
a major or an enemy controlling more than four states it reads the rating
against that controller. Smaller minors use the overall rating because the
writer can leave old individual ratings behind. An absent rating fails. Keep
`unrated_max_states` aligned with the filter in `WA_AI_MILITARY_posture_effects.txt`.
The planner remains eligible with an empty list. After 1941, suspension of the
old national reserves also requires a funded list from the weekly walk.

**DERIVED** From the weekly writer and the contact filter, a change from hold to
levels 1–4 removes that enemy's starting states on the next refresh. A second
defensive front can still cover shared states. Returning to hold can restart
from zero. A Soviet push against Japan alone cannot cancel a hold against a
rated European opponent. A minor without an individual rating does inherit
the effect of offensives elsewhere. The rating represents WA's decision,
not proof of a counterattack or the direction the front actually moved.

**MEASURED** Existing French and Chinese orders take priority during allocation
and live checks when active. For France, once `WA_AI_MILITARY_should_defend_fra_hubs`
is true, metropolitan buffer reserves (`WA_AI_MILITARY_FRA_garrison_the_maginot` on
17/18/28 and `WA_AI_MILITARY_FRA_pre_fall_rot_THEATRE` on 785 via
`WA_AI_MILITARY_should_fra_pre_fall_rot_reserve`, leaving `pre_fall_rot_FRONT`
untouched) cancel immediately (`abort_when_not_enabled = yes`), and
`WA_AI_MILITARY_COUNTRY_FRA_FRONT_hub_defense_release_garrison` writes `garrison = -5000`
(bare and `id = "FRA"`) so metropolitan area-defence divisions release into active
fronts and the hub `put_unit_buffers` (which serve as catcher buffers). The civil-war
Commune enclave (`855`/`16`) stays independent. **DERIVED** Real-cadence timeline for France on the historical 1940 path (`t0`/`t1`/`t2`):

| Step | Cadence | Active reserves & garrison release | Hub markers (`rear_depth = 1`) |
|---|---|---|---|
| `t0` (`1940.1.1`) | Immediate (`enable`) | Maginot (17/18/28) and Picardy (785) buffers cancel; `garrison = -5000` arms | 0 markers until next `on_weekly` (0–6 days); live fronts hold |
| `t1` (`1940.1.2`–`.8`) | First `on_weekly` | Same; Picardy (785) stays unbuffered while BEL is neutral (by owner design); `28` transit-only | 17 (2), 18 (3) = **5 hubs** (22.5% requested; ~10 min divs at N=105) |
| `t2` (Fall Gelb `1940.5.10+`) | Weekly after GER takes BEL/LUX states | Same; `bel_glacis` (> 20%) and `surrender > 2%` reinforce the gate | 10 hubs (45%, covers 855 Paris & 1016 Normandy) → 11 hubs (49.5%) on `1940.6` → 16 hubs (72%) with ITA war |

**MEASURED** For China, once `WA_AI_MILITARY_should_defend_chi_hubs` is true, all seven
inland city garrison orders (`kunming` 325, `nanning` 594, `wuhan` 620,
`changde_changsha` 750/602, `chonqing` 605/928, `chengdu` 929, `sichuan` 1076) cancel
immediately (`abort_when_not_enabled = yes`), and `WA_AI_MILITARY_CHI_garrison`
(`garrison = -5000`) is already always-on. The coastal anti-landing port guard
(`WA_AI_MILITARY_CHI_guard_ports` at 3% across `596`/`613`/`595`/`593`/`592`), Hainan
(`591`) and Taiwan (`524`) stay independent: while `guard_ports` is active, coastal hub
states `596`/`613`/`592` remain yielded to `guard_ports` (0.03 shared across 5 states,
accepted trade-off to keep coastal anti-landing cover). **DERIVED** Real-cadence
timeline for China (`t0`/`t1`/`t2`):

| Step | Cadence | Active reserves & limits | Hub markers (`rear_depth = 2`, 5.5%/hub) |
|---|---|---|---|
| `t0` (`surrender > 1 %`) | Immediate (`enable`) | 7 inland city reserves cancel (`594`/`750`/`602`/`928`/`1076` have 0 starting hubs and rely on fronts); `guard_ports` stays on | 0 markers until next `on_weekly` (0–6 days); inland city triggers have not armed yet at 1% surrender |
| `t1` (1938, N≈153) | Weekly `on_weekly` | Warlord-controlled states (`SHX`/`YUN`/`XSM`/`PRC`) cannot be crossed by `every_controlled_state` | Directly held hubs in depth 0..2 (e.g. `743`, `620`, `605`, `929`: 2–4 hubs = 11%–22% requested; ~8–16 min divs, **ASSUMED**) |
| `t2` (1939–1944, N≈73–79) | Weekly after interior retreat / warlord absorption | Same; if CHI absorbs more warlord hubs, `budget_permille = 1500` lets requests grow uncapped | 3 held hubs (`620`, `605`, `929` = 16.5% requested; ~6 min divs = 2/hub at N=73, **ASSUMED**) |

The walk can continue past a reserved state.
Each profile keeps its own `WA_AI_<profile>_hub_states` and
`WA_AI_<profile>_hub_count`, retaining the Soviet save keys.

**DERIVED** — In campaign `6a16d58d-c4ea-4c01-9f51-31fa7386ce3b`, the SOV
deployed divisions in `1940.9_Sep.hoi4` and `1941.9_Sep.hoi4` numbered 235
and 379. Summing their manpower with `tools/campaign_report/extract.py` gives
3,943,150 and 5,959,499 men, excluding training. At 4M men,
`0.02 × divisions × 4,000,000 / deployed manpower` gives 4.77 and 5.09
divisions per hub for those compositions. The owner then chose 1% per hub
(about 2.5 divisions) so that every eligible hub is garrisoned, then raised it to 2% and 3%
after the engine assigned only about the minimum (half the request) per state.

**DERIVED** — From `wa_ai_theatre.sov_hubs`, each funded hub costs 30/1000
of the army, regardless of current army size. `budget_permille = 1500` only
stops the request at 50 hubs, above the army on purpose; the old western-map trial saw up to 36 held hubs at once. The wider map can exhaust this budget. A replay of the weekly walk on the
1941.8.1 autosave found 32 hubs on the front and two rear states: a requested
ratio sum of 0.96 at 3% on top of the surviving city and Stalin Line orders. What the
engine assigns when buffers and fronts compete is unmeasured. Two funded hubs
share one 6% state order. A state counts at most
`max_hubs_per_state` (4) nodes; extra nodes share that order.
Each state has one mutually exclusive variant per feasible funded count,
limited by that cap and the number of provinces (`supply_node` has
`province_max = 1` in `00_buildings.txt`). This includes future construction.

**MEASURED** — In `WA_AI_MILITARY_THEATRE_gate_triggers.txt`,
`WA_AI_MILITARY_should_sov_defense_of_stalingrad` suspends the old 14% city
reserve (order 2) whenever `WA_AI_MILITARY_should_defend_sov_hubs` is true.
Through 1941 this includes a war against any major even when no western hub qualifies.
State 217 can still qualify for the ordinary hub order 10217. Outside the
window the original pre-October 1942 and Leningrad conditions apply again.
If the front is far away, Stalingrad can lose its dedicated cover.
The same suspension applies to Moscow (order 17, 12%) and to the single-state
reserves of Mozyr (20), Luga (36), Zaporozhe (41) and Krasnodar (43): outside
the front + 2 ring they kept about half their ratio (80 of 378 divisions in a
1941.8.1 save) while the hub orders received their minimum.

**MEASURED** In `WA_AI_MILITARY_COUNTRY_SOV_THEATRE.txt`, Leningrad keeps order 6
at 5% with `subtract_fronts_from_need = no` (dedicated city reserve so the Finnish front cannot zero it out). The city gate requires control of province 3151
and keeps its existing war and calendar conditions independently of the Soviet
custom build. While that gate is true, `WA_AI_MILITARY_should_keep_city_reserve`
excludes state 195 from both weekly funding and live hub orders. The weekly walk
still visits neighbours through 195. Check `event wa_sov_hubs.1 SOV` after the
weekly refresh and compare the two Leningrad gates with orders 6 and 10195.
**ASSUMED** Actual troop placement requires a separate check at the city.

**MEASURED** — The Country THEATRE file yields other city and Stalin Line
orders only where the state has a current plan and the window is open. Remaining
states of orders 18 and 24 retain their original pool and ratio. The northern
screen and the Sevastopol FRONT rule remain independent. Orders 9630/9631
already exclude major wars via `WA_AI_MILITARY_is_sov_preparing_finland_war`.
The generated orders use `10000 + state ID` and set `subtract_fronts_from_need = no`.
The Stalin Line remainders
keep their original `yes`. Orders abort when disabled. Loss of state control closes the gate.
Individual province changes in a still-controlled state are re-counted weekly.
Run `python tools/gen/gen_sov_hub_defense.py --check` after changes to the map,
reserves, share or cap. Use `--write` to refresh the orders and gates together.

**DERIVED** — The 1.20.2.0 reader stores the ratio and states when parsing the order.
The effect appends entries and the reserve consumer reads a separate data record.
There is no verified inverse for that operation. Keep the switchable static orders
until a replacement can retire them. See `wa-engine-decompile`, known entry points,
“AI state reserves”. Each generated gate tests the funded count before the live
checks shared with the old reserves in `WA_AI_MILITARY_can_hold_sov_hub` for SOV.

**DERIVED** — The 1.20.2.0 pool calculation checks the two subtraction flags
inside a loop over declared AI areas. The generated hub variants declare none. The
front subtraction switch alone therefore cannot recover missing hub divisions
in that pass. The allocator processes minimum, desired and maximum requests
per accessible pool. See the "Buffer requests and distribution" entry in
`wa-engine-decompile/references/known-entry-points.md`.

**MEASURED** — The same engine's province scorer tests the railway flag before
both the supply node and junction bonuses. `05_defines.lua` now enables
`AREA_DEFENSE_SETTING_RAILWAYS` for all AI countries. The original `test_hub`
save predates the change. All 27 SOV area orders there carried settings 102.
**DERIVED** — With other flags unchanged, expect 230 after the AI updates
those orders. Check actual node coverage and port coverage in other countries.
See "Area defence and hub placement" in the same reference.

**MEASURED** (Ghidra) — The engine spreads an area order's divisions round-robin
over every province of its states scoring above 0; the score only gates
candidacy and breaks ties. Two `NMilitary` defines therefore apply to every AI
country: `PLAN_AREA_DEFENSE_HAS_RAIL_IMPORTANCE = 0` keeps rail junctions out
of the candidates, and `MIN_VP_NEEDED_FOR_DEFENSE_ORDER_ASSIGNMENTS = 500`
(equal to vanilla `VP_MAX_PROVINCE_WORTH`; raising that key undoes it) stops
victory points making a candidate. **ASSUMED** — Every other country's buffer
and area orders lose city targeting; a city-only state with no fort, coast,
port or supply node may leave an order with no candidate. Unmeasured outside SOV.

**ASSUMED** — Actual assignment, time to arrive and distribution between hub
provinces require a campaign check. The main risks are weaker city defence,
front thinning, and the cost of evaluating the generated orders. From another
country fire `event wa_sov_hubs.1 SOV` after a weekly tick and repeat for FRA and CHI.
Use `event wa_sov_hubs.2 SOV` (or FRA or CHI) to rebuild from the last published
posture and distinguish old markers from an allocation error. Read
`python tools/read_harness_log.py --marker "HOME HUBS" --errors`. During the
Soviet window require `city_gate=0` regardless of `hub_217_eligible`. These fields
test script conditions only. Compare the province IDs on the map with the
state totals, which include ordinary front units.
