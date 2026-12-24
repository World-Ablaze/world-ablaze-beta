"""[sov-preparation-1941] Semantic tests for the land-support profile lift in the ai_will_do generator.

Run: python -m unittest discover -s tools/tests -p test_research_profile_lift.py

What must hold:
- without the profile hooks the generated block is byte-identical to the legacy block, so no
  other support tech and no other ai_will_do replacer changes;
- inside the profile the base factor, the bonus exemptions and the unused-slots branch stay
  intact, and the date door is waived only through named triggers (no literal date emitted);
- the nine 1941 support techs (camo1 and HQ included) and their 1939 prerequisites land on
  their weight floors, and the replacer is idempotent over the real support.txt.
"""

from __future__ import annotations

import re
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "tools" / "migrations" / "ai_will_do"))

from ai_replacer_base import generate_ai_will_do_block  # noqa: E402
from ai_will_do_replacer_support import (  # noqa: E402
    FINAL_STAGE_OPEN_TRIGGER,
    PROFILE_LIFT_TRIGGER,
    SupportFileProcessor,
    get_support_tech_files,
)

SIGNAL = "WA_AI_RESEARCH_needs_signal_company"
SUPPORT = "WA_AI_RESEARCH_needs_support"
SIGNAL_CATS = ["support_tech", "signal_company_tech", "electronics"]
SUPPORT_CATS = ["support_tech"]
FINAL_STAGE = FINAL_STAGE_OPEN_TRIGGER


def legacy(trigger=SIGNAL, year=1941, factor=6):
    return generate_ai_will_do_block(
        [trigger], year, indent="\t\t", factor=factor,
        tech_name="tech_probe", categories=SIGNAL_CATS)


class LegacyShape(unittest.TestCase):
    """No hook -> the old block, byte for byte."""

    def test_no_hooks_is_legacy(self):
        block = generate_ai_will_do_block(
            [SIGNAL], 1941, indent="\t\t", factor=6,
            tech_name="tech_probe", categories=SIGNAL_CATS)
        self.assertNotIn(PROFILE_LIFT_TRIGGER, block)
        self.assertNotIn("land_preparation", block)
        self.assertEqual(block, legacy())


class ProfileHooks(unittest.TestCase):
    """Each hook adds exactly its own modifier and leaves the rest of the block intact."""

    def test_boost_only(self):
        block = generate_ai_will_do_block(
            [SIGNAL], 1941, indent="\t\t", factor=6, tech_name="tech_probe",
            categories=SIGNAL_CATS, profile_boost=(PROFILE_LIFT_TRIGGER, 2))
        boost = ("\n\n\t\t\tmodifier = {\n\t\t\t\tfactor = 2\n"
                 f"\t\t\t\t{PROFILE_LIFT_TRIGGER} = yes\n\t\t\t}}")
        self.assertIn(boost, block)
        self.assertIn("factor = 6", block)
        # the date gate is untouched: the trigger appears once, in the boost modifier only
        self.assertEqual(block.count(PROFILE_LIFT_TRIGGER), 1)
        self.assertEqual(block.replace(boost, ""), legacy())

    def test_open_without_stage(self):
        block = generate_ai_will_do_block(
            [SIGNAL], 1941, indent="\t\t", factor=6, tech_name="p",
            categories=SIGNAL_CATS, profile_boost=(PROFILE_LIFT_TRIGGER, 2),
            profile_open=(PROFILE_LIFT_TRIGGER, None))
        self.assertIn(f"\t\t\t\tNOT = {{\n\t\t\t\t\t{PROFILE_LIFT_TRIGGER} = yes\n\t\t\t\t}}", block)
        # bonus exemptions and the unused-slots branch survive
        self.assertIn("check_variable = { WA_rb_uses_signal_company_tech > 0 }", block)
        self.assertIn("WA_AI_unused_research_slots", block)
        # no literal date was added for the profile (the only dates are the legacy gates)
        self.assertEqual(sorted(set(re.findall(r"date [<>] \d{4}\.\d+\.\d+", block))),
                         ["date < 1939.1.1", "date < 1940.1.1", "date < 1941.1.1"])

    def test_open_with_stage(self):
        block = generate_ai_will_do_block(
            [SUPPORT], 1941, indent="\t\t", factor=8, tech_name="p",
            categories=SUPPORT_CATS, profile_boost=(PROFILE_LIFT_TRIGGER, 2),
            profile_open=(PROFILE_LIFT_TRIGGER, FINAL_STAGE))
        self.assertIn(
            f"\t\t\t\tNOT = {{\n\t\t\t\t\tAND = {{\n"
            f"\t\t\t\t\t\t{PROFILE_LIFT_TRIGGER} = yes\n"
            f"\t\t\t\t\t\t{FINAL_STAGE} = yes\n"
            f"\t\t\t\t\t}}\n\t\t\t\t}}", block)
        self.assertEqual(block.count(FINAL_STAGE), 1)
        self.assertIn("factor = 8", block)
        self.assertIn("WA_AI_unused_research_slots", block)

    def test_open_trigger_is_layer3_not_config_or_date(self):
        for lift in SupportFileProcessor.LAND_SUPPORT_PROFILE_LIFT.values():
            if lift.open_trigger:
                self.assertRegex(lift.open_trigger, r"^WA_AI_RESEARCH_should_[a-z0-9_]+$")
        script = (REPO / "common/scripted_triggers/WA_AI_RESEARCH_support.txt").read_text(encoding="utf-8-sig")
        self.assertIn(f"{FINAL_STAGE_OPEN_TRIGGER} = {{", script)
        self.assertIn("WA_AI_CONFIG_land_preparation_final_stage = yes", script)


class ProfileTable(unittest.TestCase):
    """The nine 1941 support techs and their 1939 prerequisites, at or above their floors."""

    COLUMN_1941 = {
        "tech_engineers3", "tech_recon3", "tech_military_police3",
        "tech_maintenance_company3", "tech_field_hospital3",
        "tech_logistics_company3", "tech_signal_company3",
        "tech_headquarters1", "camo1",
    }
    PREREQS_1939 = {
        "tech_engineers2", "tech_recon2", "tech_military_police2",
        "tech_maintenance_company2", "tech_field_hospital2",
        "tech_logistics_company2", "tech_signal_company2",
    }

    def setUp(self):
        self.p = SupportFileProcessor()
        self.lift = self.p.LAND_SUPPORT_PROFILE_LIFT

    def test_column_and_prereqs_complete(self):
        self.assertEqual(set(self.lift), self.COLUMN_1941 | self.PREREQS_1939)

    def test_completion_gate_and_console_check_the_same_column(self):
        root = REPO / "common"
        script = (root / "scripted_triggers/WA_AI_RESEARCH_support.txt").read_text(encoding="utf-8-sig")
        backlog = script.split("WA_AI_RESEARCH_has_land_support_backlog = {", 1)[1].split("\n}", 1)[0]
        self.assertCountEqual(re.findall(r"has_tech = (\w+)", backlog), self.COLUMN_1941)
        report = (root / "scripted_effects/WA_TEST_land_preparation.txt").read_text(encoding="utf-8-sig")
        self.assertCountEqual(re.findall(r'log = "  tech  : (\w+)', report), self.COLUMN_1941)

    def test_openers_and_order(self):
        # signal III opens mid-1940 (no extra stage); the other eight wait for October via Layer-3 trigger
        self.assertTrue(self.lift["tech_signal_company3"].lift_date)
        self.assertIsNone(self.lift["tech_signal_company3"].open_trigger)
        for name in self.COLUMN_1941 - {"tech_signal_company3"}:
            self.assertTrue(self.lift[name].lift_date, name)
            self.assertEqual(self.lift[name].open_trigger, FINAL_STAGE, name)
        # 1939 prerequisites are already past their date door: weight lift only
        for name in self.PREREQS_1939:
            self.assertFalse(self.lift[name].lift_date, name)

    def test_weight_floors(self):
        for name, lift in self.lift.items():
            base = base_for(name)
            weighted = base * lift.multiplier
            if "signal" in name or "headquarters" in name:
                self.assertGreaterEqual(weighted, 10, name)
            else:
                self.assertGreaterEqual(weighted, 6, name)


def base_for(name):
    """The tech's ordinary base factor from the processor's own category table."""
    cats = {
        "tech_signal_company3": SIGNAL_CATS, "tech_signal_company2": SIGNAL_CATS,
        "tech_headquarters1": ["support_tech", "headquarters_tech", "electronics"],
        "tech_logistics_company3": ["support_tech", "logistics_tech"],
        "tech_logistics_company2": ["support_tech", "logistics_tech"],
        "tech_field_hospital3": ["support_tech", "hospital_tech"],
        "tech_field_hospital2": ["support_tech", "hospital_tech"],
    }.get(name, SUPPORT_CATS)
    return SupportFileProcessor().get_priority_factor(name, cats)


class ReplacerShape(unittest.TestCase):
    """The replacer only touches the lifted techs, and is idempotent."""

    def test_real_file_is_current(self):
        for path in get_support_tech_files(REPO):
            if path.name != "support.txt":
                continue
            proc = SupportFileProcessor(dry_run=True)
            stats = proc.process_file(path)
            self.assertEqual(stats.updated, 0, "support.txt drifted from the generator")
            self.assertEqual(stats.errors, [])

    def test_only_lifted_techs_carry_the_trigger(self):
        content = (REPO / "common" / "technologies" / "support.txt").read_text(encoding="utf-8-sig")
        for name in SupportFileProcessor.LAND_SUPPORT_PROFILE_LIFT:
            block = tech_block(content, name)
            self.assertIsNotNone(block, name)
            self.assertIn(PROFILE_LIFT_TRIGGER, block, name)
        # Layer-4 support.txt must not read Layer-1 WA_AI_CONFIG_* calendar triggers directly
        self.assertNotIn("WA_AI_CONFIG_land_preparation_", content)
        # a 1943 sibling keeps its ordinary block
        self.assertNotIn(PROFILE_LIFT_TRIGGER, tech_block(content, "tech_signal_company4"))
        self.assertNotIn(FINAL_STAGE, tech_block(content, "tech_signal_company4"))

    def test_idempotent_on_fixture(self):
        camo_legacy = generate_ai_will_do_block(
            ["WA_AI_RESEARCH_needs_camo"], 1941, indent="\t\t", factor=1,
            tech_name="camo1", categories=["cat_camo"])
        probe_legacy = generate_ai_will_do_block(
            [SUPPORT], 1941, indent="\t\t", factor=1,
            tech_name="tech_other", categories=SUPPORT_CATS)
        content = (
            "technologies = {\n"
            "\tcamo1 = {\n\t\tstart_year = 1941\n\n"
            + camo_legacy + "\n\t}\n"
            "\ttech_other = {\n\t\tstart_year = 1941\n\n"
            + probe_legacy + "\n\t}\n"
            "}\n")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "support.txt"
            path.write_text(content, encoding="utf-8")
            proc = SupportFileProcessor(dry_run=False)
            first = proc.process_file(path)
            self.assertEqual(first.updated, 1)
            self.assertEqual(first.errors, [])
            updated = path.read_text(encoding="utf-8")
            self.assertIn(PROFILE_LIFT_TRIGGER, tech_block(updated, "camo1"))
            self.assertIn(FINAL_STAGE, tech_block(updated, "camo1"))
            self.assertNotIn(PROFILE_LIFT_TRIGGER, tech_block(updated, "tech_other"))
            second = SupportFileProcessor(dry_run=False).process_file(path)
            self.assertEqual(second.updated, 0)
            self.assertEqual(path.read_text(encoding="utf-8"), updated)
            # A multiplier change alone must be detected even when both trigger names match.
            wrong = updated.replace("factor = 6\n", "factor = 3\n", 1)
            self.assertNotEqual(wrong, updated)
            path.write_text(wrong, encoding="utf-8")
            self.assertEqual(SupportFileProcessor(dry_run=False).process_file(path).updated, 1)
            self.assertEqual(path.read_text(encoding="utf-8"), updated)


def tech_block(content, name):
    """Return the text of one top-level tech block, or None."""
    marker = f"\t{name} = {{"
    start = content.find(marker)
    if start < 0:
        return None
    i = content.index("{", start)
    depth = 0
    for j in range(i, len(content)):
        if content[j] == "{":
            depth += 1
        elif content[j] == "}":
            depth -= 1
            if depth == 0:
                return content[start:j + 1]
    return None


if __name__ == "__main__":
    unittest.main()
