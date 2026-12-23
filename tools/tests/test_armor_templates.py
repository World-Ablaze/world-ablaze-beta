"""[armor-template-generator] Semantic tests for the armour template generator.

Run: python -m unittest discover -s tools/tests -p test_armor_templates.py

The fixtures are hand-authored: they state what each owner decision must produce, so a change to
the resolver that quietly breaks A6, A8 or A11 fails here rather than in a campaign. Tests that
need the real unit definitions read them once; tests of the pure resolver do not.
"""

from __future__ import annotations

import sys
import io
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "tools" / "gen"))

from armor_templates import emit, inputs, model, resolve, validate  # noqa: E402

REGISTRY = model.load(REPO)
GAME = inputs.GameFiles(REPO)
E = resolve.EMPTY

# A declared family (light, light_support) has no axes to enumerate: its targets are written out
# one by one because it is a conversion state machine, and its phase codes are written by the
# hand-written calculator that owns that machine.
ENUMERATED = [f for f, fam in REGISTRY.families.items()
              if fam.get("mode", "enumerated") != "declared"]
DECLARED = [f for f, fam in REGISTRY.families.items()
            if fam.get("mode", "enumerated") == "declared"]


def facts(family, **kw):
    base = dict(mobile_infantry="mechanized", variant=E, td=E, spaa=E, rockets=False,
                quota=0, waves=False, heavy_company=False)
    base.update(kw)
    # A21: `arty` is its own chain winner. Left unstated it takes the pre-A21 derivation - the
    # line winner when that owns a regimental company - so a test that says nothing about the
    # artillery block still describes the composition it always described.
    variant = base["variant"]
    default_arty = (variant if variant != E and REGISTRY.unit_of(variant, "regimental") else E)
    return resolve.Facts(family, base["mobile_infantry"], variant, base["td"],
                         base["spaa"], base["rockets"], base["quota"], base["waves"],
                         base["heavy_company"], arty=base.get("arty", default_arty))


def sel(family, **kw):
    return resolve.resolve(family, facts(family, **kw), REGISTRY, GAME)


class LineAllocation(unittest.TestCase):
    """A11: the variant block replaces medium support first, then main tanks.

    [armor-12-3] owner ruling: 12 armour + 3 mobile infantry battalions per division."""

    MAIN = "medium_armor_battalion_line"
    SUP = "medium_support_armor_battalion_line"
    SPG = "medium_self_propelled_gun_battalion_line"

    def test_quota_six_no_variant(self):
        s = sel("medium", quota=6)
        self.assertEqual(s.line[self.MAIN], 6)
        self.assertEqual(s.line[self.SUP], 6)

    def test_quota_three_no_variant(self):
        s = sel("medium", quota=3)
        self.assertEqual(s.line[self.MAIN], 9)
        self.assertEqual(s.line[self.SUP], 3)

    def test_quota_zero_no_variant(self):
        s = sel("medium", quota=0)
        self.assertEqual(s.line[self.MAIN], 12)
        self.assertNotIn(self.SUP, s.line)

    def test_quota_six_with_variant(self):
        s = sel("medium", quota=6, variant="medium_inf_support")
        self.assertEqual(s.line[self.MAIN], 6)
        self.assertEqual(s.line[self.SUP], 3)
        self.assertEqual(s.line["medium_infantry_support_armor_battalion_line"], 3)

    def test_quota_three_with_variant_keeps_nine_tanks(self):
        s = sel("medium", quota=3, variant="medium_inf_support")
        self.assertEqual(s.line[self.MAIN], 9)
        self.assertNotIn(self.SUP, s.line)

    def test_budget_is_twelve_before_waves(self):
        for quota in (6, 3, 0):
            for variant in (E, "medium_assault", "medium_inf_support"):
                s = sel("medium", quota=quota, variant=variant)
                armoured = sum(v for k, v in s.line.items()
                               if not k.startswith("infantry_heavy_"))
                self.assertEqual(armoured, 12, (quota, variant))

    def test_mobile_infantry_is_three(self):
        s = sel("medium", quota=6)
        self.assertEqual(s.line["infantry_heavy_mechanized_battalion_line"], 3)


class Waves(unittest.TestCase):
    """A9 under [armor-12-3]: -3 main tanks, no infantry change, applied once."""

    def test_deltas(self):
        base = sel("medium", quota=0)
        wave = sel("medium", quota=0, waves=True)
        self.assertEqual(wave.line["medium_armor_battalion_line"],
                         base.line["medium_armor_battalion_line"] - 3)
        self.assertEqual(wave.line["infantry_heavy_mechanized_battalion_line"],
                         base.line["infantry_heavy_mechanized_battalion_line"])

    def test_twelve_battalions_reach_thirty(self):
        wave = sel("medium", quota=0, waves=True)
        self.assertEqual(sum(wave.line.values()), 12)
        self.assertAlmostEqual(wave.width, 30.0)

    def test_motorized_has_a_wave_plane(self):
        # A14 closed by [armor-12-3]: the motorized twin takes -3 armour and lands on 30 too.
        values = resolve.axis_values(REGISTRY, "medium", "waves", "motorized")
        self.assertEqual(values, [False, True])
        wave = sel("medium", quota=0, waves=True, mobile_infantry="motorized")
        self.assertAlmostEqual(wave.width, 30.0)


class Width(unittest.TestCase):
    """The 30-width target, including the sub-doctrines the registry assumes the AI holds."""

    ASSUMED = ("pre_assault_bombardment",)

    def test_registry_assumes_pre_assault_bombardment(self):
        self.assertEqual(
            tuple(REGISTRY.composition["width_assumptions"]["subdoctrines"]), self.ASSUMED)

    def test_that_subdoctrine_takes_one_off_every_spg_line(self):
        for unit in ("light_self_propelled_gun_battalion_line",
                     "medium_self_propelled_gun_battalion_line",
                     "modern_self_propelled_gun_battalion_line",
                     "heavy_self_propelled_gun_battalion_line"):
            self.assertEqual(GAME.assumed_width_delta(unit, self.ASSUMED), -1.0, unit)

    def test_spg_block_is_six_wide_like_the_others(self):
        spg = sel("medium", variant="medium_spg")
        assault = sel("medium", variant="medium_assault")
        self.assertAlmostEqual(spg.width, assault.width)
        self.assertAlmostEqual(spg.width, 30.0)

    def test_every_target_is_thirty_wide(self):
        for family_id in ENUMERATED:
            sels, _e, _p = resolve.enumerate_family(family_id, REGISTRY, GAME)
            for s in sels:
                self.assertAlmostEqual(s.width, 30.0, msg=s.name)

    def test_dropping_the_assumption_breaks_the_spg_block(self):
        """The assumption is load-bearing: without it the SPG block is 9 wide, not 6."""
        comp = REGISTRY.composition
        saved = comp["width_assumptions"]["subdoctrines"]
        comp["width_assumptions"]["subdoctrines"] = []
        try:
            self.assertAlmostEqual(sel("medium", variant="medium_spg").width, 33.0)
        finally:
            comp["width_assumptions"]["subdoctrines"] = saved

    def test_uncovered_wave_units_are_reported_not_assumed(self):
        """The doctrine prerequisite is not applied yet, so the gap must be a finding."""
        needed = set()
        per_family = {}
        for family_id in ENUMERATED:
            sels, _e, _p = resolve.enumerate_family(family_id, REGISTRY, GAME)
            per_family[family_id] = sels
            for s in sels:
                if s.facts.waves:
                    needed.update(s.line)
        uncovered = sorted(u for u in needed if u not in GAME.waves_modifiers)
        findings = validate._doctrine(REGISTRY, GAME, per_family)
        codes = [f.code for f in findings]
        want = REGISTRY.composition["waves"]["width_modifier"]
        installed = set(GAME.waves_modifiers.values())
        if uncovered:
            self.assertIn("WAVES-COVERAGE", codes)
        if installed - {want}:
            self.assertIn("WAVES-VALUE", codes)
        if not uncovered and not (installed - {want}):
            self.assertEqual(codes, [])


class HeavyRestriction(unittest.TestCase):
    """A4/A6."""

    def test_heavy_candidate_rejected_in_medium(self):
        with self.assertRaises(resolve.ResolveError):
            sel("medium", variant="heavy_spg")

    def test_heavy_company_rejected_in_heavy(self):
        with self.assertRaises(resolve.ResolveError):
            sel("heavy", heavy_company=True)

    def test_heavy_company_admitted_in_medium_and_modern(self):
        for family in ("medium", "modern"):
            s = sel(family, heavy_company=True)
            self.assertIn("heavy_armor_battalion_divisional", s.support)

    def test_heavy_company_replaces_the_towed_artillery_company(self):
        plain = sel("medium")
        twin = sel("medium", heavy_company=True)
        self.assertIn("heavy_artillery_mot_company_divisional", plain.support)
        self.assertNotIn("heavy_artillery_mot_company_divisional", twin.support)
        self.assertEqual(sum(plain.support.values()), sum(twin.support.values()))

    def test_no_heavy_equipment_in_a_medium_target(self):
        s = sel("medium", variant="medium_spg", td="medium_td", spaa="medium_spaa")
        for unit in s.units():
            demand = GAME.unit(unit).need if GAME.unit(unit) else {}
            self.assertFalse(any(k.startswith("heavy_tank") for k in demand), unit)


class RegimentalSupport(unittest.TestCase):
    """A8: five tank-destroyer slots, five artillery slots, rockets capped at two."""

    def test_towed_fallbacks(self):
        s = sel("medium")
        self.assertEqual(s.regimental["anti_tank_mot_company_regimental"], 5)
        self.assertEqual(s.regimental["pack_artillery_mot_company_regimental"], 5)

    def test_rockets_alone_fill_five(self):
        s = sel("medium", rockets=True)
        self.assertEqual(s.regimental["mechanized_sp_rocket_artillery_company_regimental"], 5)

    def test_spg_line_column_takes_no_regimental_company(self):
        # [regimental-group-fit] the SPG line is mobile_combat_support, a group no regimental
        # company attaches to: its column is lost to both blocks, five becomes four.
        s = sel("medium", variant="medium_spg")
        self.assertEqual(s.regimental["medium_self_propelled_gun_company_regimental"], 4)
        self.assertEqual(s.regimental["mechanized_anti_tank_company_regimental"
                                      if "mechanized_anti_tank_company_regimental" in s.regimental
                                      else "anti_tank_mot_company_regimental"], 4)

    def test_two_rockets_plus_two_spg(self):
        s = sel("medium", variant="medium_spg", rockets=True)
        self.assertEqual(s.regimental["mechanized_sp_rocket_artillery_company_regimental"], 2)
        self.assertEqual(s.regimental["medium_self_propelled_gun_company_regimental"], 2)

    def test_heavy_spg_owns_no_regimental_company_so_the_chain_never_offers_it(self):
        # A21: the registry can no longer list a candidate in a chain whose slot it does not
        # own, so the old "fell back" note has nothing to report - the case is structural.
        self.assertIsNone(REGISTRY.unit_of("heavy_spg", "regimental"))
        self.assertNotIn("heavy_spg", REGISTRY.chains["regimental_artillery"]["order"])
        s = sel("heavy", variant="heavy_spg")
        self.assertNotIn("heavy_self_propelled_gun_company_regimental", s.regimental)
        # the heavy SPG line column (mobile_combat_support) takes no regimental company
        self.assertEqual(s.regimental["pack_artillery_mot_company_regimental"], 4)

    def test_a_line_variant_without_a_regimental_company_leaves_the_block_to_the_assault_gun(self):
        """A21, the defect this axis exists to close.

        Infantry support is a LINE battalion and owns no regimental company; the assault gun
        owns both. Before the split, winning the line chain with infantry support took the
        artillery block away from the assault gun and handed it to towed pack artillery.
        """
        s = sel("medium", variant="medium_inf_support", arty="medium_assault")
        self.assertEqual(s.line["medium_infantry_support_armor_battalion_line"], 3)
        self.assertEqual(s.regimental["medium_assault_gun_company_regimental"], 5)
        self.assertNotIn("pack_artillery_mot_company_regimental", s.regimental)

    def test_tank_destroyer_block(self):
        s = sel("medium", td="medium_td")
        self.assertEqual(s.regimental["medium_tank_destroyer_company_regimental"], 5)
        self.assertNotIn("anti_tank_mot_company_regimental", s.regimental)


class DivisionalSupport(unittest.TestCase):
    def test_capacity(self):
        s = sel("medium", variant="medium_spg", spaa="medium_spaa", heavy_company=True)
        self.assertLessEqual(sum(s.support.values()), REGISTRY.composition["divisional_slots"])

    def test_spaa_replaces_the_towed_anti_air(self):
        plain = sel("medium")
        spaa = sel("medium", spaa="medium_spaa")
        self.assertIn("heavy_anti_air_mot_company_divisional", plain.support)
        self.assertIn("medium_self_propelled_anti_air_company_divisional", spaa.support)
        self.assertNotIn("heavy_anti_air_mot_company_divisional", spaa.support)

    def test_chassis_tiered_engineer(self):
        self.assertIn("engineer_med_tank_battalion_divisional", sel("medium").support)
        self.assertIn("engineer_mod_tank_battalion_divisional", sel("modern").support)
        self.assertIn("engineer_mot_battalion_divisional", sel("light").support)


class Codes(unittest.TestCase):
    def test_codes_are_dense_and_unique_inside_the_declared_range(self):
        seen = set()
        for family_id in ENUMERATED:
            fam = REGISTRY.families[family_id]
            sels, errors, planes = resolve.enumerate_family(family_id, REGISTRY, GAME)
            self.assertEqual(errors, [], family_id)
            codes = [s.code for s in sels]
            self.assertEqual(len(codes), len(set(codes)), family_id)
            self.assertEqual(sorted(codes), list(range(min(codes), max(codes) + 1)), family_id)
            lo, hi = fam["code_range"]
            self.assertGreaterEqual(min(codes), lo)
            self.assertLessEqual(max(codes), hi)
            self.assertFalse(seen & set(codes), family_id)
            seen |= set(codes)

    def test_plane_arithmetic_matches_the_enumerated_code(self):
        for family_id in ENUMERATED:
            planes = resolve.build_planes(REGISTRY, family_id)
            base = planes[0].base
            self.assertEqual(base, REGISTRY.families[family_id]["code_range"][0])
            for plane in planes:
                self.assertEqual(plane.size,
                                 _product(len(v) for _n, v in plane.axes))

    def test_every_target_name_is_unique(self):
        names = set()
        for family_id in ENUMERATED:
            sels, _e, _p = resolve.enumerate_family(family_id, REGISTRY, GAME)
            for s in sels:
                self.assertNotIn(s.name, names)
                names.add(s.name)


class HeavyAAAntiTank(unittest.TestCase):
    """[heavy-aa-at-company] One support substitution, including every industrial alias."""

    def test_exact_medium_twins_and_code_stability(self):
        import copy
        data = copy.deepcopy(REGISTRY.raw)
        del data["families"]["medium"]["heavy_aa_at"]
        original = model.Registry(data, REGISTRY.path)
        base, _, _ = resolve.enumerate_family("medium", original, GAME)
        current, errors, planes = resolve.enumerate_family("medium", REGISTRY, GAME)
        self.assertEqual(errors, [])
        self.assertEqual([(p.base, p.size) for p in planes],
                         [(20000, 2112), (22112, 240), (22352, 432)])
        self.assertEqual([(s.code, s.name, s.signature) for s in base],
                         [(s.code, s.name, s.signature) for s in current if not s.facts.heavy_aa_at])
        eligible = {s.facts.key(): s for s in base
                    if s.facts.mobile_infantry == "mechanized"
                    and s.facts.variant == "medium_inf_support"
                    and s.facts.td in (E, "mechanized_td", "light_td")}
        twins = [s for s in current if s.facts.heavy_aa_at]
        self.assertEqual(len(twins), 432)
        self.assertEqual(len({s.signature for s in twins}), 324)
        for twin in twins:
            old = eligible.pop(twin.facts.key()[:-1])
            self.assertEqual((twin.line, twin.regimental, twin.width),
                             (old.line, old.regimental, old.width))
            expected = old.support.copy()
            self.assertEqual(expected.pop("medium_infantry_support_company_divisional"), 1)
            expected["heavy_anti_air_mot_at_company_divisional"] = 1
            self.assertEqual(twin.support, expected)
            self.assertEqual(sum(twin.support.values()), 10)
        self.assertFalse(eligible)

    def test_reject_ineligible_overrides(self):
        for family, form, variant, td in (
                ("modern", "mechanized", "medium_inf_support", E),
                ("medium", "motorized", "medium_inf_support", E),
                ("medium", "mechanized", "medium_spg", E),
                ("medium", "mechanized", "medium_inf_support", "medium_td")):
            f = resolve.Facts(family, form, variant, td, E, False, 0, False, False,
                              heavy_aa_at=True)
            with self.assertRaises(resolve.ResolveError):
                resolve.resolve(family, f, REGISTRY, GAME)

    def test_calculator_prefers_override_only_inside_medium_branch(self):
        sels, _, planes = resolve.enumerate_family("medium", REGISTRY, GAME)
        branch = emit._family_branch(REGISTRY, "medium", planes)
        self.assertLess(branch.index("NOT = { WA_AI_TEMPLATES_modern_chassis_owns_medium_role"),
                        branch.index(emit.HEAVY_AA_AT_GATE))
        self.assertLess(branch.index("_template_value = 22352"), branch.index("_template_value = 20000"))
        trigger = emit.triggers_file(REGISTRY, {"medium": sels}).split(
            emit.HEAVY_AA_AT_GATE + " = {", 1)[1].split("\n}", 1)[0]
        for term in ("WA_AI_TEMPLATES_can_use_heavy_aa_at", "WA_AI_TEMPLATES_use_mechanized_templates",
                     "wins_line_variant_medium_inf_support", "wins_tank_destroyer_none",
                     "wins_tank_destroyer_mechanized_td", "wins_tank_destroyer_light_td"):
            self.assertIn(term + " = yes", trigger)
        self.assertNotIn("wins_tank_destroyer_medium_td", trigger)
        modern = emit._family_branch(REGISTRY, "modern", resolve.build_planes(REGISTRY, "modern"))
        self.assertNotIn(emit.HEAVY_AA_AT_GATE, modern)


class Rendering(unittest.TestCase):
    def test_reservation_needs_opposite_conditions_in_live_scripts(self):
        from copy import deepcopy
        registry = deepcopy(REGISTRY)
        sels = resolve.enumerate_family("heavy", registry, GAME)[0]
        registry.families["heavy"]["reserved_pair"]["unlock"] = "changed_unlock"
        errors = validate._reserved_pair(registry, GAME, "heavy", sels)
        self.assertEqual([err.code for err in errors], ["RESERVED-PAIR"])

    def test_heavy_conflict_preserves_old_saves_and_following_plane(self):
        sels, _, planes = resolve.enumerate_family("heavy", REGISTRY, GAME)
        self.assertEqual(validate._reserved_pair(REGISTRY, GAME, "heavy", sels), [])
        text = emit.family_file(REGISTRY, "heavy", sels, GAME)
        for s in sels:
            commented = 28200 <= s.code <= 28215
            prefix = "\t# " if commented else "\t"
            self.assertIn("\n%s%s = {" % (prefix, s.name), text)
        self.assertEqual(planes[-1].base, 28216)

    def test_output_is_deterministic(self):
        sels, _e, planes = resolve.enumerate_family("heavy", REGISTRY, GAME)
        first = emit.family_file(REGISTRY, "heavy", sels, GAME)
        second = emit.family_file(REGISTRY, "heavy", sels, GAME)
        self.assertEqual(first, second)

    def test_no_bom_and_lf_only(self):
        sels, _e, planes = resolve.enumerate_family("heavy", REGISTRY, GAME)
        text = emit.family_file(REGISTRY, "heavy", sels, GAME)
        self.assertFalse(text.startswith("﻿"))
        self.assertNotIn("\r", text)

    def test_braces_balance(self):
        sels, _e, planes = resolve.enumerate_family("heavy", REGISTRY, GAME)
        for text in (emit.family_file(REGISTRY, "heavy", sels, GAME),
                     emit.effects_file(REGISTRY, [("WA_TEST_effect", ["heavy"])],
                                       {"heavy": planes}),
                     emit.triggers_file(REGISTRY, {"heavy": sels})):
            self.assertEqual(text.count("{"), text.count("}"))

    def test_every_role_group_keeps_its_front_role_override(self):
        """Without it the engine distributes armour like infantry and every
        front_armor_score entry in the mod goes inert."""
        for family_id, fam in REGISTRY.families.items():
            sels = (resolve.enumerate_family(family_id, REGISTRY, GAME)[0]
                    if family_id in ENUMERATED else [])
            text = emit.family_file(REGISTRY, family_id, sels, GAME,
                                    declared=resolve.declared_profiles(
                                        REGISTRY, family_id, GAME))
            self.assertIn("front_role_override = %s" % fam["front_role_override"], text,
                          family_id)

    def test_every_emitted_unit_exists(self):
        for family_id in ENUMERATED:
            sels, _e, _p = resolve.enumerate_family(family_id, REGISTRY, GAME)
            for s in sels:
                for unit in s.units():
                    self.assertIsNotNone(GAME.unit(unit), unit)


class ShippedLadder(unittest.TestCase):
    """The join key between the ladder and the templates, re-derived from the SHIPPED script.

    A checker that only reads the generator's own manifest vouches for the generator with the
    generator; this reads the arithmetic out of the emitted effect instead.
    """

    def setUp(self):
        sys.path.insert(0, str(REPO / "tools"))
        import check_templates
        self.ct = check_templates

    def test_derivation_matches_the_manifest(self):
        import json
        derived, complaints = self.ct.derive_generated_values(REPO)
        self.assertEqual(complaints, [])
        manifest = json.loads((REPO / "tools" / "generated"
                               / "armor_templates_manifest.json").read_text(encoding="utf-8"))
        declared = {}
        for family in manifest["families"].values():
            if not family.get("emitted", True) or family.get("mode") == "declared":
                continue
            declared.setdefault(family["flag"], set()).update(
                x["code"] for x in family["targets"])
        self.assertEqual({k: sorted(v) for k, v in sorted(derived.items())},
                         {k: sorted(v) for k, v in sorted(declared.items())})

    def test_derivation_reads_the_script_and_not_the_manifest(self):
        """Mutating one stride in a copy of the ladder must change the derived set."""
        import re, shutil, tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "common" / "scripted_effects").mkdir(parents=True)
            src = REPO.joinpath(*self.ct.GENERATED_EFFECTS)
            text = src.read_text(encoding="utf-8")
            mutated = re.sub(r"multiply_temp_variable = \{ _wa_ag_digit = 24 \}",
                             "multiply_temp_variable = { _wa_ag_digit = 25 }", text, count=1)
            self.assertNotEqual(mutated, text, "fixture found no stride to mutate")
            (root.joinpath(*self.ct.GENERATED_EFFECTS)).write_text(mutated, encoding="utf-8")
            derived, _ = self.ct.derive_generated_values(root)
            original, _ = self.ct.derive_generated_values(REPO)
            self.assertNotEqual(derived, original)


class IndustrialAxis(unittest.TestCase):
    """One axis for the industrial state. The quota and the heavy company never cross - the
    company exists only at the top band - so a 3 x 2 rectangle would spend a third of its points
    on combinations the ladder can never write."""

    def test_four_states_on_the_mechanized_plane(self):
        self.assertEqual(resolve.axis_values(REGISTRY, "medium", "industrial", "mechanized"),
                         [(6, False), (3, False), (0, False), (0, True)])

    def test_three_on_the_motorized_plane(self):
        self.assertEqual(resolve.axis_values(REGISTRY, "medium", "industrial", "motorized"),
                         [(6, False), (3, False), (0, False)])

    def test_one_for_a_family_without_quota_or_company(self):
        self.assertEqual(resolve.axis_values(REGISTRY, "heavy", "industrial", "mechanized"),
                         [(0, False)])

    def test_the_company_state_is_the_only_one_that_mounts_it(self):
        for quota, company in resolve.axis_values(REGISTRY, "medium", "industrial", "mechanized"):
            s = sel("medium", quota=quota, heavy_company=company)
            self.assertEqual("heavy_armor_battalion_divisional" in s.support, company,
                             "(%s, %s)" % (quota, company))

    def test_the_emitted_digit_resolves_every_country_state_to_its_index(self):
        """The four `if` blocks are independent, so the LAST match wins. A reorder would break
        the override silently, which is what this walks."""
        import re
        text = (REPO / "common/scripted_effects/WA_AI_TEMPLATES_ARMOR_generated.txt").read_text(
            encoding="utf-8")
        start = text.index("# industrial")
        block = text[start:text.index("# waves", start)]
        cases = re.findall(
            r"limit = \{(.*?)\}\s*set_temp_variable = \{ _wa_ag_digit = (\d+) \}",
            block, re.S)
        FIRST = "WA_AI_TEMPLATES_is_below_medium_support_first_cut"
        SECOND = "WA_AI_TEMPLATES_is_below_medium_support_second_cut"
        LATCH = "WA_AI_TEMPLATES_use_heavy_armor_support_templates"
        CUT = "WA_AI_TEMPLATES_is_below_heavy_company_cut"

        def digit(state):
            out = 0
            for body, index in cases:
                ok = True
                for line in (l.strip() for l in body.splitlines() if l.strip()):
                    negated = line.startswith("NOT = {")
                    name = re.search(r"([A-Za-z_][A-Za-z_0-9]*) = yes", line).group(1)
                    if state[name] == negated:
                        ok = False
                        break
                if ok:
                    out = int(index)
            return out

        # 200 factories, 400 factories, 600 without the latch, 600 with it
        self.assertEqual(digit({FIRST: True, SECOND: True, LATCH: False, CUT: True}), 0)
        self.assertEqual(digit({FIRST: False, SECOND: True, LATCH: False, CUT: True}), 1)
        self.assertEqual(digit({FIRST: False, SECOND: False, LATCH: False, CUT: False}), 2)
        self.assertEqual(digit({FIRST: False, SECOND: False, LATCH: True, CUT: False}), 3)
        # the latch alone, below the threshold, must NOT reach the company state
        self.assertEqual(digit({FIRST: False, SECOND: True, LATCH: True, CUT: True}), 1)


class HeavyCompanyGate(unittest.TestCase):
    """A19: the heavy tank company in divisional support opens at 500 military factories and
    only on a mechanized composition. It costs 12 heavy chassis per division on top of the line,
    so it is an optimisation a rich mechanized army buys, not a default."""

    UNIT = "heavy_armor_battalion_divisional"

    def test_mounted_at_the_top_industrial_band_on_mechanized(self):
        self.assertIn(self.UNIT, sel("medium", quota=0, heavy_company=True).support)

    def test_not_mounted_below_the_threshold(self):
        for quota in (6, 3):
            s = sel("medium", quota=quota, heavy_company=True)
            self.assertNotIn(self.UNIT, s.support, "quota %d" % quota)
            self.assertIn("heavy_artillery_mot_company_divisional", s.support)

    def test_not_mounted_on_a_motorized_composition(self):
        s = sel("medium", quota=0, heavy_company=True, mobile_infantry="motorized")
        self.assertNotIn(self.UNIT, s.support)

    def test_the_motorized_plane_does_not_carry_the_company_state(self):
        mot = resolve.axis_values(REGISTRY, "medium", "industrial", "motorized")
        mec = resolve.axis_values(REGISTRY, "medium", "industrial", "mechanized")
        self.assertFalse(any(company for _quota, company in mot))
        self.assertTrue(any(company for _quota, company in mec))

    def test_the_ladder_digit_carries_both_terms(self):
        text = (REPO / "common/scripted_effects/WA_AI_TEMPLATES_ARMOR_generated.txt").read_text(
            encoding="utf-8")
        self.assertIn("NOT = { WA_AI_TEMPLATES_is_below_heavy_company_cut = yes }", text)

    def test_the_threshold_has_its_own_trigger(self):
        """Equal to the medium-support second cut today, and not the same decision."""
        text = (REPO / "common/scripted_triggers/WA_AI_TEMPLATES_ARMOR_generated.txt").read_text(
            encoding="utf-8")
        self.assertIn("WA_AI_TEMPLATES_is_below_heavy_company_cut = {", text)
        gate = REGISTRY.composition["heavy_company"]
        self.assertEqual(gate["min_military_factories"], 500)
        self.assertTrue(gate["mechanized_only"])


class EmittedVocabulary(unittest.TestCase):
    """Every name the generated script uses must exist. `clear_temp_variable` did not, and only
    the boot log said so - four "Unknown effect-type" errors from a file that had passed every
    offline check."""

    def _rendered(self):
        import gen_ai_armor_templates as cli
        pf, planes, decl, groups, stats, _errs = cli.compile_all(REGISTRY, GAME)
        return cli.render(REGISTRY, GAME, pf, planes, decl, groups, stats)

    def test_no_invented_name_in_the_emitted_script(self):
        self.assertEqual(validate.rendered_scripts(self._rendered(), GAME), [])

    def test_the_gate_catches_the_effect_that_shipped_broken(self):
        body = "\n".join(["X = {", "\tclear_temp_variable = _wa_ag_digit", "}", ""])
        fake = {"common/scripted_effects/FAKE.txt": body}
        codes = [f.code for f in validate.rendered_scripts(fake, GAME)]
        self.assertIn("UNKNOWN-NAME", codes)

    def test_the_generated_files_no_longer_use_it(self):
        for path in ("common/scripted_effects/WA_AI_TEMPLATES_ARMOR_generated.txt",
                     "common/scripted_triggers/WA_AI_TEMPLATES_ARMOR_generated.txt"):
            self.assertNotIn("clear_temp_variable",
                             (REPO / path).read_text(encoding="utf-8"))


class RegimentalGeometry(unittest.TestCase):
    """The regimental block must fit the columns the battalion count can form.

    MEASURED (common/defines/05_defines.lua): 5 columns, 2 rows, 3 battalions required per row,
    and AI_BATTALION_BUILD_ORDER fills a column three deep before opening the next. So N
    battalions open floor(N/3) columns and carry 2 companies each. A wider block has companies
    the division designer can never place.
    """

    def test_fifteen_battalions_carry_five_plus_five(self):
        s = sel("medium", quota=0)
        self.assertEqual(sum(s.line.values()), 15)
        self.assertEqual(sorted(s.regimental.values()), [5, 5])

    def test_twelve_battalions_carry_four_plus_four(self):
        s = sel("medium", quota=0, waves=True)
        self.assertEqual(sum(s.line.values()), 12)
        self.assertEqual(sorted(s.regimental.values()), [4, 4])

    def test_the_rocket_cap_still_holds_in_a_three_slot_block(self):
        # 12 battalions, 3 of them an SPG line (mobile_combat_support): 3 attachable columns.
        s = sel("medium", quota=0, waves=True, rockets=True, variant="medium_spg")
        rockets = s.regimental["mechanized_sp_rocket_artillery_company_regimental"]
        self.assertEqual(rockets, 2)
        self.assertEqual(sum(s.regimental.values()), 6)

    def test_no_emitted_target_asks_for_more_than_it_can_place(self):
        for family_id in ENUMERATED:
            for s in resolve.enumerate_family(family_id, REGISTRY, GAME)[0]:
                for family, units, count, fit in validate.regimental_fit(s, GAME, REGISTRY):
                    self.assertEqual(count, fit, (s.name, family))

    def test_no_declared_target_asks_for_more_than_it_can_place(self):
        for family_id in DECLARED:
            for s in resolve.declared_profiles(REGISTRY, family_id, GAME):
                for family, units, count, fit in validate.regimental_fit(s, GAME, REGISTRY):
                    self.assertLessEqual(count, fit, (s.name, family))

    def test_columns_count_only_the_groups_the_company_attaches_to(self):
        # [regimental-group-fit] 9 tanks + 3 TD line + 3 mechanized = 5 columns, but the TD
        # line column is mobile_combat_support, which the regimental AT company does not list.
        line = {"medium_armor_battalion_line": 9, "medium_tank_destroyer_battalion_line": 3,
                "infantry_heavy_mechanized_battalion_line": 3}
        self.assertEqual(GAME.unit("medium_tank_destroyer_battalion_line").group,
                         "mobile_combat_support")
        self.assertEqual(resolve.regimental_columns(
            line, GAME, REGISTRY, ("anti_tank_mot_company_regimental",)), 4)
        self.assertEqual(resolve.regimental_columns(15, GAME, REGISTRY), 5)


class DeclaredFamilies(unittest.TestCase):
    """light and light_support: a conversion state machine, declared target by target."""

    def test_both_families_are_declared(self):
        self.assertEqual(sorted(DECLARED), ["light", "light_support"])

    def test_every_declared_profile_resolves(self):
        for family_id in DECLARED:
            sels = resolve.declared_profiles(REGISTRY, family_id, GAME)
            expected = [p for p in REGISTRY.families[family_id]["profiles"]
                        if p.get("emit", True)]
            self.assertEqual(len(sels), len(expected))
            for s in sels:
                for unit in s.units():
                    self.assertIsNotNone(GAME.unit(unit), "%s: %s" % (s.name, unit))

    def test_the_soviet_park_survives_regeneration(self):
        """The COUNTRY_SOV_* profiles reproduce a real 1941 corps; they are the one place in this
        generator where a country tag is the point, and they must come through verbatim."""
        sels = {s.name: s for s in resolve.declared_profiles(REGISTRY, "light_support", GAME)}
        corps = sels["WA_AI_TEMPLATES_COUNTRY_SOV_LIGHT_SUPPORT_ARMOR_44_TEMPORARY"]
        self.assertEqual(corps.line, {"light_support_armor_battalion_line": 12,
                                      "light_armor_battalion_line": 6,
                                      "infantry_heavy_motorized_battalion_line": 4})
        self.assertAlmostEqual(corps.width, 44.0)
        self.assertIn("44", corps.profile["width_exception"])
        self.assertEqual(len([n for n in sels if "COUNTRY_SOV" in n]), 6)

    def test_declared_width_exceptions_are_named(self):
        for family_id in DECLARED:
            for s in resolve.declared_profiles(REGISTRY, family_id, GAME):
                if abs(s.width - 30.0) > 1e-6:
                    self.assertTrue((s.profile or {}).get("width_exception"),
                                    "%s is %g wide and declares no exception" % (s.name, s.width))

    def test_the_finals_mirror_the_medium_role_current_target(self):
        """A FINAL whose composition is not the destination role's CURRENT target makes the
        converting division land on a class nobody chose."""
        base = sel("medium", quota=0)
        for family_id in DECLARED:
            for s in resolve.declared_profiles(REGISTRY, family_id, GAME):
                if s.name.endswith(("TRANSITION_MOT_FINAL", "TRANSITION_MEC_FINAL")):
                    self.assertEqual(s.line["medium_armor_battalion_line"],
                                     base.line["medium_armor_battalion_line"], s.name)

    def test_every_replace_with_resolves_inside_its_own_group(self):
        """A cross-group replace_with pointer is the stall the owner measured live."""
        for family_id in DECLARED:
            ids = set(p["id"] for p in REGISTRY.families[family_id]["profiles"])
            for prof in REGISTRY.families[family_id]["profiles"]:
                if prof.get("replace_with"):
                    self.assertIn(prof["replace_with"], ids, prof["id"])

    def test_declared_families_emit_no_ladder(self):
        """Their phase codes are written by the hand-written calculator that owns the machine."""
        import gen_ai_armor_templates as cli
        _pf, _pl, _decl, groups, _stats, _errs = cli.compile_all(REGISTRY, GAME)
        for _name, families in groups:
            for family_id in families:
                self.assertNotIn(family_id, DECLARED)

    def test_retired_ordinary_light_finals_do_not_emit(self):
        sels = {s.name for s in resolve.declared_profiles(REGISTRY, "light", GAME)}
        retired = {p["id"] for p in REGISTRY.families["light"]["profiles"]
                   if not p.get("emit", True)}
        self.assertEqual(len(retired), 3)
        self.assertTrue(retired.isdisjoint(sels))


class Inputs(unittest.TestCase):
    def test_registry_references_resolve(self):
        self.assertEqual(GAME.missing_units(REGISTRY.referenced_units()), [])
        self.assertEqual(GAME.missing_triggers(REGISTRY.referenced_triggers()), [])

    def test_heavy_subunits_demand_heavy_chassis(self):
        findings = validate._inputs(REGISTRY, GAME)
        self.assertEqual([f for f in findings if f.code == "HEAVY-DEMAND"], [])

    def test_measured_widths(self):
        self.assertEqual(GAME.unit("medium_armor_battalion_line").combat_width, 2.0)
        self.assertEqual(GAME.unit("infantry_heavy_mechanized_battalion_line").combat_width, 2.0)
        self.assertEqual(GAME.unit("medium_self_propelled_gun_battalion_line").combat_width, 3.0)


class ReinforcePriority(unittest.TestCase):
    """Armour reinforces first. The engine default is 1 - the MIDDLE of the range - so an
    armoured target that declares nothing is not neutral, it is deprioritised against itself."""

    def test_the_registry_declares_the_top_of_the_observed_range(self):
        self.assertEqual(REGISTRY.composition["reinforce_prio"], 2)

    def test_every_emitted_armour_target_carries_it(self):
        import gen_ai_armor_templates as cli
        pf, planes, decl, groups, stats, _errs = cli.compile_all(REGISTRY, GAME)
        rendered = cli.render(REGISTRY, GAME, pf, planes, decl, groups, stats)
        seen = 0
        for path, body in rendered.items():
            if "ai_templates" not in path:
                continue
            for line in body.split("\n"):
                if "reinforce_prio" in line and not line.lstrip().startswith("#"):
                    seen += 1
                    self.assertEqual(line.split("=")[1].strip(), "2", path)
        # Count follows the emitted target set, so it moves whenever a family's axes move.
        # 1634 -> 1502 when the modern family dropped its medium_support quota (registry
        # `medium_support_unit: null`), which removed 132 modern targets with the industrial axis.
        # 1502 -> 2286 with A21: the regimental-artillery chain became an axis of its own, and
        # the joint (line winner, artillery winner) digit carries 11 medium / 5 modern / 9 heavy
        # reachable pairs where the line winner alone carried 7 / 4 / 4.
        # 2286 -> 4482 with [modern-tier-ladder] (every modern composition emitted once per tier)
        # and [armor-12-3] (motorized wave twins, tier ceiling 12).
        # [heavy-aa-at-company] 432 additional codes share 324 distinct targets.
        # [armor-reachability] Eight of 24 reserved codes still serve older saves.
        self.assertEqual(seen, 4482 + 324 - 16)

    def test_a21_every_chain_candidate_owns_the_slot_it_fills(self):
        """The mechanism, not the instance.

        The defect was a chain offering a candidate that cannot fill the slot the chain fills:
        infantry support has no regimental company, so a regimental chain must not list it.
        model.py refuses such a registry outright; this asserts the property holds today.
        """
        for chain_id, chain in REGISTRY.chains.items():
            slot = chain["slot"]
            for cid in chain["order"]:
                self.assertTrue(REGISTRY.unit_of(cid, slot),
                                "%s fills %s but %s owns no %s unit" % (chain_id, slot, cid, slot))

    def test_a21_the_joint_axis_carries_only_reachable_pairs(self):
        """A pair is reachable only if one eligibility set produces both winners.

        The two chains read the same candidates under one rank order, so an artillery winner
        that outranks the line winner is arithmetically impossible - it would have won the line.
        Emitting the rectangle instead of the reachable pairs would multiply medium by 35/11.
        """
        rank = lambda cid: REGISTRY.candidate(cid).get("chain_rank", 0)   # noqa: E731
        for family_id in ENUMERATED:
            enum = REGISTRY.families[family_id]["enumerate"]
            line = list(enum.get("line_variant", []))
            for variant, arty in resolve.variant_arty_pairs(REGISTRY, family_id, "mechanized"):
                if arty == E or arty not in line:
                    continue
                self.assertNotEqual(variant, E,
                                    "%s: %s wins the artillery block while the line chain has "
                                    "no winner" % (family_id, arty))
                self.assertLessEqual(rank(arty), rank(variant),
                                     "%s: %s outranks the line winner %s and still lost the "
                                     "line" % (family_id, arty, variant))

    def test_a21_the_line_winner_keeps_the_block_when_it_owns_a_company(self):
        for family_id in ENUMERATED:
            for variant, arty in resolve.variant_arty_pairs(REGISTRY, family_id, "mechanized"):
                if variant != E and REGISTRY.unit_of(variant, "regimental"):
                    self.assertEqual(arty, variant, "%s/%s" % (family_id, variant))

    def test_a21_the_motorized_plane_does_not_name_the_dropped_line_winner(self):
        """A dropped axis is a modelling choice, not a claim that nothing is eligible.

        Naming `wins_line_variant_none` on a plane that drops the variant makes every
        artillery value unreachable the moment a line candidate is eligible: the rungs become
        dead codes and the division silently keeps towed artillery.
        """
        from armor_templates import emit
        for family_id in ENUMERATED:
            for plane in resolve.build_planes(REGISTRY, family_id):
                if plane.form == "mechanized":
                    continue
                for value in dict(plane.axes)["variant_arty"]:
                    names = [n for _p, n in emit._axis_terms(
                        REGISTRY, family_id, "variant_arty", value, plane.form)]
                    self.assertFalse([n for n in names if "wins_line_variant" in n],
                                     "%s/%s names the dropped line winner" % (family_id, value))

    def test_a21_the_medium_family_emits_the_coexistence_target(self):
        sels = resolve.enumerate_family("medium", REGISTRY, GAME)[0]
        both = [s for s in sels
                if "medium_infantry_support_armor_battalion_line" in s.line
                and "medium_assault_gun_company_regimental" in s.regimental]
        self.assertTrue(both, "no medium target fields the support tank in the line and the "
                              "assault gun in regimental support")

    def test_the_declared_families_no_longer_pin_their_own(self):
        # light and light_support mirrored a per-profile 1 from the hand-written files. Left in
        # place it would override the family default and silently exempt 51 targets.
        for fam in REGISTRY.families.values():
            for profile in fam.get("profiles", []):
                self.assertNotIn("reinforce_prio", profile, profile["id"])

    def test_the_shipped_files_agree(self):
        import glob
        for path in glob.glob(str(REPO / "common/ai_templates/WA_AI_TEMPLATES_armored_*.txt")):
            with io.open(path, encoding="utf-8") as fh:
                text = fh.read()
            self.assertNotIn("reinforce_prio = 1", text, path)
            self.assertNotIn("reinforce_prio = 0", text, path)


def _product(values):
    out = 1
    for v in values:
        out *= v
    return out


if __name__ == "__main__":
    unittest.main()
