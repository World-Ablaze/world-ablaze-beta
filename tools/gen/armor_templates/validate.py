"""[armor-template-generator] Static checks over the compiled selections.

A check that cannot be evaluated reports UNRESOLVED; it never passes by assumption. The width
check in particular refuses to publish a number while the installed doctrine disagrees with the
registry (A9), and names the structural cause when a target misses the target width (A13).
"""

from __future__ import annotations

import re

from .resolve import reserved_pair

ERROR, WARN, INFO = "ERROR", "WARN", "INFO"

HEAVY_PREFIXES = ("heavy_tank_chassis", "heavy_tank_destroyer_chassis",
                  "heavy_tank_support_chassis", "heavy_tank_artillery_chassis",
                  "heavy_tank_anti_air_chassis")

# A6: the one heavy component admitted outside a heavy division, and where.
A6_UNIT = "heavy_armor_battalion_divisional"
A6_FAMILIES = ("medium", "modern")


class Finding(tuple):
    def __new__(cls, level, code, message):
        return super().__new__(cls, (level, code, message))

    level = property(lambda self: self[0])
    code = property(lambda self: self[1])
    message = property(lambda self: self[2])

    def __str__(self):
        return "%-5s %-22s %s" % (self[0], self[1], self[2])


# The engine keywords the generated script is allowed to use. Every one of these was checked
# against the install's own documentation (effects_documentation.md / triggers_documentation.md,
# 1.19.2) or, for `else` and `else_if`, against a boot log that accepted them. A name that is
# NOT in this set and NOT defined in common/scripted_effects or common/scripted_triggers is an
# invented effect: `clear_temp_variable` shipped that way and cost four boot errors.
ENGINE_VOCABULARY = {
    # control flow
    "if", "else", "else_if", "limit", "NOT", "OR", "AND",
    # variables
    "set_temp_variable", "add_to_temp_variable", "multiply_temp_variable",
    "check_variable", "clear_variable",
    # triggers the generated files read
    "has_country_flag", "num_of_military_factories", "has_template", "always",
}


def rendered_scripts(files, game):
    """Every statement name in the generated .txt files must resolve to something real."""
    out = []
    scripts = [(p, t) for p, t in sorted(files.items())
               if "/scripted_effects/" in p or "/scripted_triggers/" in p]
    # The definitions of THIS generation, across every rendered file: the effects file calls
    # triggers the triggers file defines in the same run, so a name new to both is real.
    # Scoping `top` to one file made the checker refuse the FIRST generation of any new
    # trigger - a chicken-and-egg in the checker, not a finding about the script.
    top = set()
    for _path, _text in scripts:
        top |= set(re.findall(r"^([A-Za-z_][A-Za-z_0-9]*)\s*=\s*\{", _text, re.M))
    for path, text in scripts:
        names = set(re.findall(r"\n\t+([A-Za-z_][A-Za-z_0-9]*)\s*=\s*\{", text))
        names |= set(re.findall(r"\n\t+([A-Za-z_][A-Za-z_0-9]*)\s*=\s*yes", text))
        names |= set(re.findall(r"\n\t+([A-Za-z_][A-Za-z_0-9]*)\s*=\s*[A-Za-z_]", text))
        for name in sorted(names - top):
            if name in ENGINE_VOCABULARY:
                continue
            if name in game.triggers or name in game.effects:
                continue
            out.append(Finding(ERROR, "UNKNOWN-NAME",
                               "%s uses `%s`, which is neither a declared engine keyword nor a "
                               "scripted effect or trigger defined in this repo" % (path, name)))
    return out


def run(registry, game, per_family_selections, stats, declared_by_family=None):
    findings = []
    findings += _inputs(registry, game)
    for family_id, sels in sorted(per_family_selections.items()):
        findings += _family(registry, game, family_id, sels)
        if "reserved_pair" in registry.families[family_id]:
            findings += _reserved_pair(registry, game, family_id, sels)
    for family_id, sels in sorted((declared_by_family or {}).items()):
        findings += _declared(registry, game, family_id, sels)
    findings += _handoff(registry, per_family_selections, declared_by_family or {})
    findings += _codes(per_family_selections)
    findings += _doctrine(registry, game, per_family_selections)
    findings += _growth(registry, stats)
    return findings


def _reserved_pair(registry, game, family_id, sels):
    """Require a direct contradiction in the live triggers before disabling a route."""
    fam = registry.families[family_id]
    pair = fam["reserved_pair"]
    codes = {s.code for s in sels if reserved_pair(fam, s.facts.variant, s.facts.arty)}
    if not codes or not set(pair["legacy_codes"]) <= codes:
        return [Finding(ERROR, "RESERVED-PAIR", "Review the saved codes for " + family_id)]

    def gate(slot):
        name = registry.candidate(pair[slot])["eligibility"]
        if name in game.triggers:
            return game.pdx.parse_file(game.root / game.triggers[name]).get_block(name)

    line, arty = gate("line"), gate("artillery")
    required = (pair["unlock"], "=", "yes")
    if (line and arty and required in line.entries and
            any(key == "NOT" and block.entries == [required] for key, block in arty.named_blocks())):
        return []
    return [Finding(ERROR, "RESERVED-PAIR", "Opposite unlocks no longer proven for " + family_id)]


def _inputs(registry, game):
    out = []
    for unit in sorted(game.missing_units(registry.referenced_units())):
        out.append(Finding(ERROR, "UNIT-MISSING",
                           "registry names %s, no sub_unit defines it" % unit))
    for trigger in sorted(game.missing_triggers(registry.referenced_triggers())):
        out.append(Finding(ERROR, "TRIGGER-MISSING",
                           "registry names %s, no scripted trigger defines it" % trigger))
    # The heavy chassis contract the upstream bugfix restored: a heavy sub-unit that demands a
    # lighter chassis is a regression, never an authorised exception.
    for uid, unit in sorted(game.units.items()):
        if not uid.startswith("heavy_") or not unit.need:
            continue
        wrong = [k for k in unit.need if k.startswith(("light_", "medium_", "modern_"))]
        if wrong and "fighter" not in uid:
            out.append(Finding(ERROR, "HEAVY-DEMAND",
                               "%s (%s) demands %s" % (uid, unit.source, ", ".join(wrong))))
    return out


def _family(registry, game, family_id, sels):
    out = []
    fam = registry.families[family_id]
    comp = registry.composition
    budget = comp["line_budget"]
    names, gap_reported = set(), False
    mobile_units = set(f["unit"] for f in registry.mobile_infantry.values())

    for sel in sels:
        if sel.name in names:
            out.append(Finding(ERROR, "NAME-COLLISION", "duplicate target name %s" % sel.name))
        names.add(sel.name)

        # slot legality, read from the unit definition rather than from the name
        for section, expected in (("line", "line"), ("regimental", "regimental"),
                                  ("support", "divisional")):
            for unit in getattr(sel, section):
                u = game.unit(unit)
                if u is None:
                    out.append(Finding(ERROR, "UNIT-MISSING",
                                       "%s uses undefined %s" % (sel.name, unit)))
                    continue
                if u.slot != expected:
                    out.append(Finding(ERROR, "SLOT-ILLEGAL",
                                       "%s puts %s (%s) in %s"
                                       % (sel.name, unit, u.slot, section)))

        # A4/A6: heavy equipment only inside the heavy family, one named exception
        if fam["chassis"] != "heavy":
            for unit in sorted(sel.units()):
                u = game.unit(unit)
                if u is None or not u.need:
                    continue
                if any(k.startswith(HEAVY_PREFIXES) for k in u.need):
                    if unit == A6_UNIT and family_id in A6_FAMILIES:
                        continue
                    out.append(Finding(ERROR, "HEAVY-IN-NON-HEAVY",
                                       "%s fields %s, which demands %s"
                                       % (sel.name, unit, sorted(u.need))))
        if A6_UNIT in sel.support and family_id not in A6_FAMILIES:
            out.append(Finding(ERROR, "A6-SCOPE",
                               "%s fields %s outside medium/modern" % (sel.name, A6_UNIT)))

        # counts
        armoured = sum(v for k, v in sel.line.items() if k not in mobile_units)
        expected_line = budget + (comp["waves"]["main_tank_delta"] if sel.facts.waves else 0)
        if armoured != expected_line:
            out.append(Finding(ERROR, "LINE-BUDGET",
                               "%s has %d armoured line battalions, expected %d"
                               % (sel.name, armoured, expected_line)))
        if any(v < 0 for v in sel.line.values()):
            out.append(Finding(ERROR, "NEGATIVE-COUNT", sel.name))

        arty = registry.chains["regimental_artillery"]
        rocket_unit = registry.unit_of(arty["rocket_candidate"], "regimental")
        if sel.regimental.get(rocket_unit, 0) > arty["block_size"]:
            out.append(Finding(ERROR, "ROCKET-CAP", sel.name))
        # The block is as wide as the columns the line can form, never wider: a company the
        # designer cannot place is a company the division never gets.
        for family, units, count, fit in regimental_fit(sel, game, registry):
            if count != fit:
                out.append(Finding(ERROR, "REGIMENTAL-BLOCK",
                                   "%s fills %d %s slots with %s; the line opens %d columns "
                                   "they can attach to" % (sel.name, count, family,
                                                           "/".join(sorted(units)), fit)))
        if sum(sel.support.values()) > game.divisional_capacity(comp["divisional_slots"]):
            out.append(Finding(ERROR, "DIVISIONAL-OVERFLOW", sel.name))
        if sum(sel.regimental.values()) > game.regimental_capacity(comp["regimental_slots"] * 2):
            out.append(Finding(ERROR, "REGIMENTAL-OVERFLOW", sel.name))

        if sel.notes and not gap_reported:
            out.append(Finding(INFO, "CAPABILITY-GAP", "%s: %s" % (sel.name, "; ".join(sel.notes))))
            gap_reported = True
    return out


def _declared(registry, game, family_id, sels):
    """A declared profile is not a composition, so only the structural rules apply to it:
    the units exist, they sit in the slot their definition allows, the slots do not overflow,
    and its width is either the target or a declared exception."""
    out = []
    comp = registry.composition
    target = comp["target_width"]
    for sel in sels:
        for section, expected in (("line", "line"), ("regimental", "regimental"),
                                  ("support", "divisional")):
            for unit in getattr(sel, section):
                u = game.unit(unit)
                if u is None:
                    out.append(Finding(ERROR, "UNIT-MISSING",
                                       "%s uses undefined %s" % (sel.name, unit)))
                elif u.slot != expected:
                    out.append(Finding(ERROR, "SLOT-ILLEGAL",
                                       "%s puts %s (%s) in %s"
                                       % (sel.name, unit, u.slot, section)))
        if sum(sel.support.values()) > game.divisional_capacity(comp["divisional_slots"]):
            out.append(Finding(ERROR, "DIVISIONAL-OVERFLOW", sel.name))
        if sum(sel.regimental.values()) > game.regimental_capacity(comp["regimental_slots"] * 2):
            out.append(Finding(ERROR, "REGIMENTAL-OVERFLOW", sel.name))
        for family, units, count, fit in regimental_fit(sel, game, registry):
            if count > fit:
                out.append(Finding(ERROR, "REGIMENTAL-UNPLACEABLE",
                                   "%s asks %d %s companies (%s); the line opens only %d "
                                   "columns they can attach to" % (sel.name, count, family,
                                                                   "/".join(sorted(units)), fit)))
        exception = (sel.profile or {}).get("width_exception")
        if abs(sel.width - target) > 1e-6 and not exception:
            out.append(Finding(ERROR, "WIDTH",
                               "%s is %g wide instead of %s and declares no width_exception"
                               % (sel.name, round(sel.width, 2), target)))
        elif exception:
            out.append(Finding(INFO, "WIDTH-EXCEPTION",
                               "%s: %g wide - %s" % (sel.name, round(sel.width, 2), exception)))
    return out


def _handoff(registry, per_family_selections, declared_by_family):
    """[armor-class-handoff] A declared `*_FINAL` profile hands a converting division to another
    role by best-match capture, so its line AND regimental block must equal a target that role
    actually emits. A FINAL left on an older shape stalls the conversion (match 0.8125 measured
    live); a comment saying "same as the medium target" did not hold when the composition moved.
    """
    out = []
    shapes = {}
    for family_id, sels in per_family_selections.items():
        main = registry.families[family_id]["main_tank"]
        for sel in sels:
            shapes.setdefault(main, set()).add(
                (tuple(sorted(sel.line.items())), tuple(sorted(sel.regimental.items()))))
    for family_id, sels in sorted(declared_by_family.items()):
        for sel in sels:
            if not sel.name.endswith("_FINAL"):
                continue
            mains = [u for u in sel.line if u in shapes]
            if not mains:
                continue
            shape = (tuple(sorted(sel.line.items())), tuple(sorted(sel.regimental.items())))
            if not any(shape in shapes[u] for u in mains):
                out.append(Finding(ERROR, "FINAL-DRIFT",
                                   "%s fields %s / %s, which no %s target emits - the converting "
                                   "division would never be captured by the destination role"
                                   % (sel.name, dict(sel.line), dict(sel.regimental),
                                      "/".join(mains))))
    return out


def _codes(per_family_selections):
    out, seen = [], {}
    for family_id, sels in sorted(per_family_selections.items()):
        for sel in sels:
            if sel.code in seen:
                out.append(Finding(ERROR, "CODE-COLLISION",
                                   "%d used by %s and %s" % (sel.code, seen[sel.code], sel.name)))
            seen[sel.code] = sel.name
    return out


def _doctrine(registry, game, per_family_selections):
    out = []
    want = registry.composition["waves"]["width_modifier"]
    installed = game.waves_modifiers
    if not installed:
        return [Finding(ERROR, "WAVES-UNRESOLVED",
                        "no combat_width modifier parsed out of the armoured_waves sub-doctrine")]
    wrong = sorted(set(v for v in installed.values() if v != want))
    if wrong:
        out.append(Finding(ERROR, "WAVES-VALUE",
                           "armoured_waves declares %s, the registry requires %+0.1f (A9) - "
                           "run --doctrine-patch in the same commit as --apply; the templates "
                           "cannot ship before it and it cannot ship before them"
                           % (", ".join("%+0.1f" % v for v in wrong), want)))
    needed = set()
    for sels in per_family_selections.values():
        for sel in sels:
            if sel.facts.waves:
                needed.update(sel.line)
    uncovered = sorted(u for u in needed if u not in installed)
    if uncovered:
        out.append(Finding(ERROR, "WAVES-COVERAGE",
                           "the sub-doctrine does not modify %s, so a wave target that fields "
                           "it misses the target width (A14) - run --doctrine-patch"
                           % ", ".join(uncovered)))

    target = registry.composition["target_width"]
    mode = registry.composition.get("variant_block_mode")
    for family_id, sels in sorted(per_family_selections.items()):
        bad = [s for s in sels if abs(s.width - target) > 1e-6]
        if not bad:
            continue
        widths = sorted(set(round(s.width, 2) for s in bad))
        culprits = sorted(set(
            u for s in bad for u in s.line
            if game.unit(u) is not None and game.unit(u).combat_width != 2.0))
        hint = ""
        if mode == "count" and culprits:
            hint = (" - %s is width 3, so a 3-battalion block is 9 width instead of 6; "
                    'composition.variant_block_mode = "width" sizes the block by width and lands '
                    "every target on %s (A13)" % (", ".join(culprits), target))
        out.append(Finding(ERROR, "WIDTH",
                           "%s: %d of %d targets are %s wide instead of %s%s"
                           % (family_id, len(bad), len(sels),
                              "/".join("%g" % w for w in widths), target, hint)))
    return out


def _growth(registry, stats):
    out = []
    for family_id, fam in sorted(registry.families.items()):
        if "code_range" not in fam:
            continue      # a declared family pins its own codes; there is no range to exhaust
        used = stats["per_family"].get(family_id, 0) - stats.get("declared", {}).get(family_id, 0)
        lo, hi = fam["code_range"]
        room = hi - lo + 1
        if used > room:
            out.append(Finding(ERROR, "CODE-BUDGET",
                               "%s needs %d codes, range holds %d" % (family_id, used, room)))
        elif used > room * 0.8:
            out.append(Finding(WARN, "CODE-BUDGET",
                               "%s uses %d of %d codes" % (family_id, used, room)))
    return out


def regimental_fit(sel, game, registry):
    """[regimental-group-fit] Per same_support_type family: (family, units, asked, placeable).

    A family's companies share one row slot per regiment, so the family fits in the columns its
    companies may attach to (allowed_battalion_groups vs the line's battalion groups)."""
    from . import resolve as _R
    families = {}
    for uid, n in sel.regimental.items():
        unit = game.unit(uid)
        key = (unit.same_support_type if unit is not None else None) or uid
        units, count = families.get(key, ((), 0))
        families[key] = (units + (uid,), count + n)
    return [(key, units, count, _R.regimental_columns(sel.line, game, registry, units))
            for key, (units, count) in sorted(families.items())]
