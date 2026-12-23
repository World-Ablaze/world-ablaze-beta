"""[armor-template-generator] Rendering: ai_template files, the selection ladders, the
generated decision predicates and the manifest.

Everything here is a pure function of the compiled selections, so `--check` can compare bytes.
Output is tab-indented, LF, UTF-8 without BOM (editing rule 16).
"""

from __future__ import annotations

import json

from . import resolve as R

MARKER = "[armor-template-generator]"
TAB = "\t"
HEAVY_AA_AT_GATE = "WA_AI_TEMPLATES_ARMOR_should_use_medium_heavy_aa_at"


def _header(source_note):
    return (
        "############################################################################################################\n"
        "# GENERATED FILE - DO NOT EDIT. %s\n"
        "# Source : tools/armor_templates_registry.json\n"
        "# Writer : tools/gen/gen_ai_armor_templates.py\n"
        "# %s\n"
        "############################################################################################################\n"
        % (MARKER, source_note)
    )


# --------------------------------------------------------------------- templates

def family_file(registry, family_id, selections, game=None, declared=()):
    fam = registry.families[family_id]
    out = [_header("Composition targets for the %s armour family." % family_id)]
    out.append("\n%s = {\n" % fam["role_group"])
    out.append("%srole = %s\n" % (TAB, fam["role"]))
    override = fam.get("front_role_override")
    if override:
        # The engine keys front assignment on `role = armor` or this override (defines
        # ASSIGN_TANKS_TO_WAR_FRONT). WA uses granular role tokens, so a role group without the
        # line has every front_armor_score entry go inert and its divisions distributed like
        # infantry. Declared per family in the registry, never inferred from the role name.
        out.append("%sfront_role_override = %s\n" % (TAB, override))
    out.append("%supgrade_prio = {\n" % TAB)
    out.append("%sbase = 100\n" % (TAB * 2))
    out.append("%s# [dead-role-entry] A role entry whose targets are all disabled still wins the\n"
               % (TAB * 2))
    out.append("%s# engine's role lottery and becomes an army-XP sink; both modifiers below take\n"
               % (TAB * 2))
    out.append("%s# its weight to zero when no target of this file can be selected.\n"
               % (TAB * 2))
    out.append("%smodifier = {\n%sfactor = 0\n%sNOT = { has_country_flag = %s }\n%s}\n"
               % (TAB * 2, TAB * 3, TAB * 3, fam["flag"], TAB * 2))
    extra = fam.get("extra_admission")
    if extra:
        out.append("%smodifier = {\n%sfactor = 0\n%sNOT = { %s = yes }\n%s}\n"
                   % (TAB * 2, TAB * 3, TAB * 3, extra, TAB * 2))
    else:
        for other in registry.families.values():
            if other.get("mirror_of") == family_id and other.get("extra_admission"):
                out.append("%smodifier = {\n%sfactor = 0\n%s%s = yes\n%s}\n"
                           % (TAB * 2, TAB * 3, TAB * 3, other["extra_admission"], TAB * 2))
    out.append("%s}\n" % TAB)

    # One block per distinct COMPOSITION, not per code. The code space stays a rectangle so the
    # ladder can compute it with one multiply per axis; two points of that rectangle can still
    # resolve to the same battalions - MEASURED, every such pair differs only in the industrial
    # quota, because `S = max(0, quota - variant_block)` flattens the two upper cuts once a
    # variant occupies the block. Those share one block and enable on either value.
    groups, index = [], {}
    for sel in selections:
        if sel.signature in index:
            groups[index[sel.signature]][1].append(sel)
            continue
        index[sel.signature] = len(groups)
        groups.append((sel, [sel]))
    ladder = fam.get("tier_ladder")
    legacy = fam.get("reserved_pair", {}).get("legacy_codes", ())
    for first, members in groups:
        codes = [m.code for m in members]
        # [armor-reachability] A shared composition stays active if any alias can still select it.
        if all(R.reserved_pair(fam, m.facts.variant, m.facts.arty) and m.code not in legacy
               for m in members):
            block = _target_block(registry, fam, first, codes)
            out.append("\n\t# [armor-reachability] Opposite requirements on %s. Keep the code reserved.\n"
                       % fam["reserved_pair"]["unlock"])
            out.extend("\t# " + line.removeprefix(TAB)
                       for line in block.lstrip("\n").splitlines(keepends=True))
            continue
        if ladder:
            out.append(_tier_blocks(registry, fam, first, codes, ladder))
        else:
            out.append(_target_block(registry, fam, first, codes))
    # Declared profiles keep their own codes, their own order and their replace_with links: they
    # are a conversion state machine, and the order a role group declares its targets in is what
    # breaks a tie between two targets at equal upgrade_prio.
    for sel in declared:
        out.append(_target_block(registry, fam, sel, sel.codes, profile=sel.profile))
    out.append("}\n")
    return "".join(out)


def _tier_blocks(registry, fam, sel, codes, ladder):
    """[modern-tier-ladder] One target per TIER of the main line unit.

    A composition with N main-line battalions becomes N targets: tier k mounts k of `unit` and
    N-k of `fallback_unit`, enabled by the composition's own value(s) AND the ladder flag at
    k - tier 1 also while the flag is absent, the top tier (the composition itself) at every
    value from N to max_value. The flag is stepped one-way by the templates latch while the
    fielded tier is filled and adopted, so the park climbs one battalion at a time and stays
    full while the engine moves factories to the new chassis (MEASURED, a quarter). A
    composition with fewer than two main-line battalions has no ladder to climb.
    """
    unit, fallback, flag = ladder["unit"], ladder["fallback_unit"], ladder["flag"]
    n = sel.line.get(unit, 0)
    if n < 2:
        return _target_block(registry, fam, sel, codes)
    if n > ladder["max_value"]:
        raise ValueError("%s: %d %s battalions exceed tier_ladder.max_value %d"
                         % (sel.name, n, unit, ladder["max_value"]))
    out = []
    for k in range(1, n + 1):
        tier = R.Selection(sel.family, sel.facts)
        tier.line = dict(sel.line)
        tier.line[unit] = k
        if n - k:
            tier.line[fallback] = tier.line.get(fallback, 0) + (n - k)
        tier.regimental, tier.support, tier.width = sel.regimental, sel.support, sel.width
        tier.code, tier.codes = sel.code, codes
        tier.name = "%s__TIER_%d" % (sel.name, k)
        if k == 1:
            term = ("OR = { NOT = { has_country_flag = %s } "
                    "has_country_flag = { flag = %s value = 1 } }" % (flag, flag))
        elif k < n:
            term = "has_country_flag = { flag = %s value = %d }" % (flag, k)
        else:
            term = "OR = { %s }" % " ".join(
                "has_country_flag = { flag = %s value = %d }" % (flag, v)
                for v in range(n, ladder["max_value"] + 1))
        out.append(_target_block(registry, fam, tier, codes, profile={"enable_raw": [term]}))
    return "".join(out)


def _enable_block(fam, codes, extra, depth, raw=None):
    """`enable` for one target: one value, or an OR of the values that share it.

    A target with NO value enables on its trigger terms alone - that is how the conversion
    FINALs are reached, by the destination role capturing a division on composition match
    rather than by a flag the calculator wrote.

    `extra` holds trigger NAMES, rendered `name = yes`; `raw` holds complete terms, rendered
    exactly as declared - a has_template on a named starter, for instance. Dropping one
    silently opens a target the engine was meant to gate.
    """
    terms = ['%s = yes' % name for name in (extra or [])] + list(raw or [])
    lines = []
    if not codes:
        if not terms:
            return ['%senable = { always = yes }\n' % (TAB * depth)]
        lines.append('%senable = {\n' % (TAB * depth))
        for term in terms:
            lines.append('%s%s\n' % (TAB * (depth + 1), term))
        lines.append('%s}\n' % (TAB * depth))
        return lines
    if not terms:
        if len(codes) == 1:
            return ['%senable = { has_country_flag = { flag = %s value = %d } }\n'
                    % (TAB * depth, fam['flag'], codes[0])]
        lines.append('%senable = {\n%sOR = {\n' % (TAB * depth, TAB * (depth + 1)))
        for code in sorted(codes):
            lines.append('%shas_country_flag = { flag = %s value = %d }\n'
                         % (TAB * (depth + 2), fam['flag'], code))
        lines.append('%s}\n%s}\n' % (TAB * (depth + 1), TAB * depth))
        return lines
    lines.append('%senable = {\n' % (TAB * depth))
    if len(codes) == 1:
        lines.append('%shas_country_flag = { flag = %s value = %d }\n'
                     % (TAB * (depth + 1), fam['flag'], codes[0]))
    else:
        lines.append('%sOR = {\n' % (TAB * (depth + 1)))
        for code in sorted(codes):
            lines.append('%shas_country_flag = { flag = %s value = %d }\n'
                         % (TAB * (depth + 2), fam['flag'], code))
        lines.append('%s}\n' % (TAB * (depth + 1)))
    for term in terms:
        lines.append('%s%s\n' % (TAB * (depth + 1), term))
    lines.append('%s}\n' % (TAB * depth))
    return lines


def _target_block(registry, fam, sel, codes=None, profile=None):
    profile = profile or {}
    # An empty list is not "no codes given": it means this target answers no flag VALUE at all.
    codes = list(codes) if codes is not None else [sel.code]
    lines = []
    if profile.get("_comment"):
        lines.append("\n")
        for line in profile["_comment"].split("\n"):
            lines.append("%s# %s\n" % (TAB, line))
        lines.append("%s%s = {\n" % (TAB, sel.name))
    else:
        lines.append("\n%s%s = {\n" % (TAB, sel.name))
    # `enable_raw` carries terms that are not `name = yes` - a has_template on a named starter,
    # for instance. Dropping one silently opens a target the engine was meant to gate.
    extra_terms = list(profile.get("enable_extra") or []) or None
    lines.extend(_enable_block(fam, codes, extra_terms, 2,
                               raw=profile.get("enable_raw")))
    # Declared once for the whole registry, overridable per family then per profile. The
    # engine default is 1, so a missing key is not "no opinion" - it is the middle of the
    # range, which is what every armoured target silently sat at before.
    prio = profile.get("reinforce_prio",
                       fam.get("reinforce_prio",
                               registry.composition.get("reinforce_prio", 1)))
    lines.append("%sreinforce_prio = %d\n" % (TAB * 2, prio))
    lines.append("%scustom_icon = %d\n"
                 % (TAB * 2, profile.get("custom_icon", fam.get("custom_icon", 140))))
    # [modern-switch-amorce] Same three-level override as reinforce_prio above. The engine
    # consults this when deciding whether to re-cut ALREADY FIELDED divisions toward this
    # target (install common/ai_templates/_documentation.md), so a family that must not
    # retarget its park the day it opens declares a trigger here. Default keeps "always = yes".
    cuif = profile.get("can_upgrade_in_field",
                       fam.get("can_upgrade_in_field",
                               registry.composition.get("can_upgrade_in_field",
                                                        "always = yes")))
    lines.append("%scan_upgrade_in_field = { %s }\n" % (TAB * 2, cuif))
    lines.append("%supgrade_prio = { base = %d }\n"
                 % (TAB * 2, profile.get("upgrade_prio_base", 10)))
    lines.append("%starget_template = {\n" % (TAB * 2))
    for section, mapping in (("regiments", sel.line),
                             ("regimental_support", sel.regimental),
                             ("support", sel.support)):
        # A declared profile that fields nothing in a slot omits it, the way the hand-written
        # target did. An enumerated target always fills all three.
        if not mapping and profile:
            continue
        lines.append("%s%s = {\n" % (TAB * 3, section))
        for unit, count in sorted(mapping.items()):
            lines.append("%s%s = %d\n" % (TAB * 4, unit, count))
        lines.append("%s}\n" % (TAB * 3))
    lines.append("%s}\n" % (TAB * 2))
    for key in ("replace_at_match", "replace_with", "target_min_match"):
        if profile.get(key) is not None:
            lines.append("%s%s = %s\n" % (TAB * 2, key, profile[key]))
    lines.append("%s}\n" % TAB)
    return "".join(lines)


# ----------------------------------------------------------------------- ladders

SCRATCH = "_wa_ag_digit"


def effects_file(registry, groups, planes_by_family):
    """One calculation effect per template flag.

    The value is COMPUTED, not looked up: each declared axis contributes one digit of a
    mixed-radix code, so a family costs one test per axis value instead of one conjunction per
    target. A flat ladder of every target would be thousands of trigger evaluations per country
    per monthly pulse.
    """
    out = [_header("Selection ladders. The template value is a mixed-radix code: one digit per "
                   "declared axis, dense inside each family's range.")]
    for group_name, families in groups:
        out.append("\n%s = {\n" % group_name)
        first = registry.families[families[0]]
        out.append("%sset_temp_variable = { _template_type_code = %d }\n"
                   % (TAB, first["type_code"]))
        out.append("%sset_temp_variable = { _template_value = 0 }\n" % TAB)
        out.append("%sset_temp_variable = { _template_claimed = 0 }\n" % TAB)
        out.append("%sset_temp_variable = { %s = 0 }\n" % (TAB, SCRATCH))
        for family_id in families:
            out.append(_family_branch(registry, family_id, planes_by_family[family_id]))
        # `clear_variable`, not `clear_temp_variable`: the second one is NOT an engine effect and
        # cost four boot errors from this file (2026-09-19, and the same finding sits in
        # WA_TEST_research_bonus.txt from 2026-09-08). `clear_variable` is documented "Supported
        # Scopes: any" and the repo already clears temps with it (WA_TEST_explain_naval.txt:93).
        out.append("%sclear_variable = %s\n" % (TAB, SCRATCH))
        out.append("%sWA_AI_TEMPLATES_update_target_template = yes\n" % TAB)
        out.append("}\n")
    return "".join(out)


def _family_gate(registry, family_id):
    fam = registry.families[family_id]
    terms = [("yes", fam["admission"])]
    if fam.get("extra_admission"):
        terms.append(("yes", fam["extra_admission"]))
    else:
        for other in registry.families.values():
            if other.get("mirror_of") == family_id and other.get("extra_admission"):
                terms.append(("no", other["extra_admission"]))
    return terms


def _terms(terms, depth):
    out = []
    for polarity, trigger in terms:
        if polarity == "yes":
            out.append("%s%s = yes\n" % (TAB * depth, trigger))
        else:
            out.append("%sNOT = { %s = yes }\n" % (TAB * depth, trigger))
    return "".join(out)


def _family_branch(registry, family_id, planes):
    fam = registry.families[family_id]
    lines = ["\n%s# %s: codes %d-%d\n"
             % (TAB, family_id, planes[0].base, planes[-1].base + planes[-1].size - 1)]
    lines.append("%sif = {\n%slimit = {\n" % (TAB, TAB * 2))
    lines.append("%scheck_variable = { _template_claimed = 0 }\n" % (TAB * 3))
    lines.append(_terms(_family_gate(registry, family_id), 3))
    lines.append("%s}\n" % (TAB * 2))
    mech = registry.mobile_infantry["mechanized"]["eligibility"]
    # [heavy-aa-at-company] Test the narrower choice before the ordinary mechanized
    # fallback, but only inside the admitted medium family. Code order stays unchanged.
    for index, plane in enumerate(sorted(planes, key=lambda p: not p.heavy_aa_at)):
        opener = "if" if index == 0 else "else_if" if index < len(planes) - 1 else "else"
        if opener == "else":
            lines.append("%selse = {\n" % (TAB * 2))
        else:
            gate = HEAVY_AA_AT_GATE if plane.heavy_aa_at else mech
            polarity = "yes" if plane.form == "mechanized" else "no"
            lines.append("%s%s = {\n%slimit = {\n%s%s}\n"
                         % (TAB * 2, opener, TAB * 3, _terms([(polarity, gate)], 4), TAB * 3))
        lines.append("%s# %s plane, %d codes\n" % (TAB * 3, plane.form, plane.size))
        lines.append("%sset_temp_variable = { _template_value = %d }\n" % (TAB * 3, plane.base))
        for axis, values in plane.axes:
            lines.append(_digit_block(registry, family_id, axis, values,
                                      plane.strides[axis], 3, plane.form))
        lines.append("%s}\n" % (TAB * 2))
    lines.append("%sset_temp_variable = { _template_claimed = 1 }\n" % (TAB * 2))
    lines.append("%s}\n" % TAB)
    return "".join(lines)


def _digit_block(registry, family_id, axis, values, stride, depth, form="mechanized"):
    if len(values) < 2:
        return ""
    lines = ["%s# %s\n" % (TAB * depth, axis)]
    lines.append("%sset_temp_variable = { %s = 0 }\n" % (TAB * depth, SCRATCH))
    for index, value in enumerate(values):
        if index == 0:
            continue
        if axis == "variant_arty" and R.reserved_pair(registry.families[family_id], *value):
            lines.append("%s# [armor-reachability] Digit %d reserved for mutually exclusive unlocks.\n"
                         % (TAB * depth, index))
            continue
        terms = _axis_terms(registry, family_id, axis, value, form)
        lines.append("%sif = {\n%slimit = {\n" % (TAB * depth, TAB * (depth + 1)))
        lines.append(_terms(terms, depth + 2))
        lines.append("%s}\n" % (TAB * (depth + 1)))
        lines.append("%sset_temp_variable = { %s = %d }\n" % (TAB * (depth + 1), SCRATCH, index))
        lines.append("%s}\n" % (TAB * depth))
    if stride != 1:
        lines.append("%smultiply_temp_variable = { %s = %d }\n" % (TAB * depth, SCRATCH, stride))
    lines.append("%sadd_to_temp_variable = { _template_value = %s }\n" % (TAB * depth, SCRATCH))
    return "".join(lines)


def _axis_terms(registry, family_id, axis, value, form="mechanized"):
    """The trigger terms that select one value of one axis. Values are mutually exclusive."""
    if axis == "variant_arty":
        # A21: one digit, two chain winners. Both terms are named, so the ladder tests exactly
        # the pair the resolver built - and an unreachable pair has no code to land on.
        variant, arty = value
        terms = []
        # A plane that DROPS the line variant is not claiming no candidate is eligible: it
        # chose not to model the block. Naming wins_line_variant_none there would make every
        # artillery value unreachable the moment a line candidate is eligible - the motorized
        # rungs would be dead code and the division would silently keep towed artillery.
        dropped = (form != "mechanized"
                   and "variant" in registry.composition.get("motorized_plane", {})
                   .get("drop_axes", []))
        if not dropped:
            terms.append(("yes", R.wins_trigger_name(family_id, "line_variant", variant)))
        terms.append(("yes", R.wins_trigger_name(family_id, "regimental_artillery", arty)))
        return terms
    if axis in ("td", "spaa"):
        chain = {"td": "tank_destroyer", "spaa": "spaa"}[axis]
        return [("yes", R.wins_trigger_name(family_id, chain, value))]
    if axis == "rockets":
        return [("yes", registry.candidate("mechanized_rockets")["eligibility"])]
    if axis == "industrial":
        quota, company = value
        terms = []
        fam = registry.families[family_id]
        if fam.get("medium_support_unit"):
            terms.extend(R.quota_conditions(registry, quota))
        if company:
            gate = registry.composition.get("heavy_company", {})
            terms.append(("yes", registry.candidate("heavy_divisional_company")["eligibility"]))
            if gate.get("trigger"):
                terms.append(("no", gate["trigger"]))
        return terms
    if axis == "waves":
        return [("yes", "WA_AI_TEMPLATES_use_armoured_waves_templates")]
    raise ValueError("unknown axis %s" % axis)


# ---------------------------------------------------------------------- triggers

def triggers_file(registry, per_family_selections, max_or_terms=64):
    out = [_header("Decision predicates: which candidate wins its chain, the industrial cuts, "
                   "and the semantic code sets.")]

    quota = registry.composition
    cuts = quota["medium_support_quota"]
    trig = quota["quota_triggers"]
    out.append("\n# Industrial cuts of the medium-support quota (%s).\n"
               % ", ".join("%s below %s factories" % (c["count"], c["below_military_factories"])
                           for c in cuts if c["below_military_factories"]))
    for key, cut in (("6", cuts[0]), ("3", cuts[1])):
        out.append("%s = {\n%snum_of_military_factories < %d\n}\n"
                   % (trig[key], TAB, cut["below_military_factories"]))

    gate = quota.get("heavy_company", {})
    if gate.get("trigger") and gate.get("min_military_factories") is not None:
        out.append("\n# [armor-template-generator] A19: the heavy tank company in divisional "
                   "support opens at\n# %d military factories and only on a mechanized "
                   "composition. Its own threshold, not the\n# medium-support cut: the two "
                   "numbers are equal today and are not the same decision.\n"
                   % gate["min_military_factories"])
        out.append("%s = {\n%snum_of_military_factories < %d\n}\n"
                   % (gate["trigger"], TAB, gate["min_military_factories"]))

    for family_id in sorted(per_family_selections):
        fam = registry.families[family_id]
        if "enumerate" not in fam:
            continue      # a declared family has no chains to resolve winners for
        tiered = R._tiered(registry, family_id)
        out.append("\n########## %s\n" % family_id)
        rule = fam.get("heavy_aa_at")
        if rule:
            out.append("# [heavy-aa-at-company] Within the medium family, keep the AA slot and swap divisional infantry support.\n")
            out.append("%s = {\n" % HEAVY_AA_AT_GATE)
            out.append(_terms([("yes", rule["eligibility"]),
                               ("yes", registry.mobile_infantry["mechanized"]["eligibility"]),
                               ("yes", R.wins_trigger_name(family_id, "line_variant", rule["variant"]))], 1))
            out.append("\tOR = {\n")
            out.append(_terms([("yes", R.wins_trigger_name(family_id, "tank_destroyer", td))
                               for td in rule["tank_destroyer"]], 2))
            out.append("\t}\n}\n")
        for chain_id, allowed in sorted(fam["enumerate"].items()):
            if chain_id == "rockets":
                continue
            order = [c for c in registry.chains[chain_id]["order"] if c in allowed]
            for index, cid in enumerate(order):
                name = R.wins_trigger_name(family_id, chain_id, cid)
                own = registry.eligibility_of(cid, tiered)
                out.append("%s = {\n" % name)
                out.append("%s%s = yes\n" % (TAB, own))
                for higher in order[index + 1:]:
                    out.append("%sNOT = { %s = yes }\n"
                               % (TAB, registry.eligibility_of(higher, tiered)))
                out.append("}\n")
            name = R.wins_trigger_name(family_id, chain_id, R.EMPTY)
            out.append("%s = {\n" % name)
            for cid in order:
                out.append("%sNOT = { %s = yes }\n" % (TAB, registry.eligibility_of(cid, tiered)))
            out.append("}\n")

    out.append("\n########## Semantic code sets (read by tests and telemetry, never by the AI)\n")
    for family_id in sorted(per_family_selections):
        fam = registry.families[family_id]
        sels = per_family_selections[family_id]
        for label, predicate in (("waves", lambda s: s.facts.waves),
                                 ("heavy_support", lambda s: s.facts.heavy_company)):
            codes = [s.code for s in sels if predicate(s)]
            if not codes:
                continue
            name = "WA_AI_TEMPLATES_ARMOR_%s_is_%s_code" % (family_id, label)
            if len(codes) > max_or_terms:
                out.append("# %s: %d codes, contiguous %d-%d - see the manifest; an OR of that "
                           "size is a parser cost, not a predicate.\n"
                           % (name, len(codes), min(codes), max(codes)))
                continue
            out.append("%s = {\n%sOR = {\n" % (name, TAB))
            for code in codes:
                out.append("%shas_country_flag = { flag = %s value = %d }\n"
                           % (TAB * 2, fam["flag"], code))
            out.append("%s}\n}\n" % TAB)
    return "".join(out)


# ---------------------------------------------------------------------- manifest

def _manifest_row(sel):
    return {
        "code": sel.code,
        "name": sel.name,
        "facts": list(sel.facts.key()),
        "regiments": dict(sorted(sel.line.items())),
        "regimental_support": dict(sorted(sel.regimental.items())),
        "support": dict(sorted(sel.support.items())),
        "width": round(sel.width, 3),
    }


def manifest(registry, per_family_selections, stats, extra=None, declared=None):
    data = {
        "marker": MARKER,
        "schema_version": registry.raw["schema_version"],
        "families": {},
        "stats": stats,
        "transitions": registry.transitions,
    }
    data.update(extra or {})
    for family_id, sels in sorted(per_family_selections.items()):
        fam = registry.families[family_id]
        data["families"][family_id] = {
            # emitted=false: modelled and code-assigned, but its ai_template file and ladder are
            # NOT written, so its codes are not reachable in game. Readers must filter on this.
            "emitted": fam.get("emit") is not False,
            "flag": fam["flag"],
            "type_code": fam["type_code"],
            "role": fam["role"],
            "file": fam["file"],
            "code_range": fam.get("code_range"),
            "mode": fam.get("mode", "enumerated"),
            "codes_used": [min(s.code for s in sels), max(s.code for s in sels)] if sels else [],
            # [modern-tier-ladder] Declared once here so a reader knows every code of this family
            # is answered by several targets (one per tier) that share the value.
            "tier_ladder": fam.get("tier_ladder"),
            # One row per code: what the engine will field, and which categorical point produced
            # it. The ladder computes the code arithmetically, so the per-target trigger
            # conjunction is not part of the contract and is not carried here.
            "targets": [_manifest_row(s) for s in sels
                        if not R.reserved_pair(fam, s.facts.variant, s.facts.arty)],
            # Declared targets carry their own pinned codes; they are listed apart so a reader
            # can tell an enumerated composition from a conversion phase at a glance.
            "declared_targets": [_manifest_row(s)
                                 for s in (declared or {}).get(family_id, [])],
        }
        if "reserved_pair" in fam:
            data["families"][family_id]["legacy_codes"] = fam["reserved_pair"]["legacy_codes"]
    # One target per LINE. The manifest is committed and check_templates.py reads it, so an
    # indented dump of 2016 targets would put 75k lines of diff noise in every axis change.
    rows = {}
    for family_id, family in data["families"].items():
        rows[family_id] = family["targets"]
        family["targets"] = "@@%s@@" % family_id
    text = json.dumps(data, indent=1, sort_keys=False)
    for family_id, targets in rows.items():
        body = ",\n  ".join(json.dumps(row, sort_keys=True) for row in targets)
        text = text.replace('"@@%s@@"' % family_id,
                            "[\n  %s\n ]" % body if targets else "[]")
    return text + "\n"
