"""Exercise the shipped Strait of Sicily decisions with synthetic country facts."""
import unittest
from pathlib import Path

from tools.equipment_evaluator.pdx import parse_file

ROOT = Path(__file__).resolve().parents[2]
NAVAL = "WA_AI_NAVAL_"
AXIS = NAVAL + "should_ger_axis_stay_away_from_the_royal_navy"


class LibyaSeaAccess(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rules = {}
        for suffix in ("triggers", "sea_control_generated"):
            path = ROOT / "common/scripted_triggers" / f"{NAVAL}{suffix}.txt"
            cls.rules.update(parse_file(path).named_blocks())

    def test_map_coverage(self):
        # Compare the state-derived list against the independent strategic region map.
        provinces = set()
        for region in (215, 328):
            path = next((ROOT / "map/strategicregions").glob(f"{region}-*.txt"))
            provinces.update(parse_file(path).get_block("strategic_region").get_block("provinces").scalars())
        block = self.rules[NAVAL + "has_libyan_province"].get_block("OR")
        self.assertCountEqual([v for _, _, v in block.all("controls_province")], provinces)

    def test_both_avoidance_orders_use_the_exception(self):
        orders = []
        for suffix in ("DEFAULT_sea_control_generated", "COUNTRY_GER", "FACTION_AXIS"):
            path = ROOT / "common/ai_strategy" / f"{NAVAL}{suffix}.txt"
            for _, block in parse_file(path).named_blocks():
                if block.get_block("allowed"):
                    continue  # Exclude country-only orders, e.g. Germany's own Mediterranean ban.
                for _, _, order in block.all("ai_strategy"):
                    if order.get_str("type") == "naval_avoid_region" and order.get_str("id") == "29":
                        self.assertEqual(block.get_str("abort_when_not_enabled"), "yes")
                        orders.append((order.get_str("value"), block.get_block("enable").scalar_map()))
        self.assertCountEqual(orders, [
            ("500", {NAVAL + "should_avoid_lost_sea_29": "yes"}),
            ("100", {NAVAL + "should_avoid_sicily_strait": "yes"}),
        ])

    def decisions(self, own=(), subjects=(), italian=True, inferior=True, lost=True, axis=True):
        facts = {"WA_AI_MILITARY_is_italian_homeland_power": italian,
                 NAVAL + "is_navally_inferior": inferior, AXIS: axis}

        def match(node, held):
            return all(term(k, v, held) for k, _, v in node.entries)

        def term(key, value, held):
            if key == "OR":
                return any(term(k, v, held) for k, _, v in value.entries)
            if key == "NOT":
                return not match(value, held)
            if key == "any_subject_country":
                return any(match(value, s) for s in subjects)
            if key == "controls_province":
                return int(value) in held
            if key == "has_country_flag":
                return lost and value in (NAVAL + "lost_sea_29", NAVAL + "lost_sea_269")
            self.assertEqual(value, "yes")
            return facts[key] if key in facts else match(self.rules[key], held)

        return tuple(match(self.rules[NAVAL + "should_avoid_" + name], own)
                     for name in ("lost_sea_29", "sicily_strait", "lost_sea_269"))

    def test_only_strait_yields_to_last_province(self):
        for province in (1149, 4051, 13509):
            self.assertEqual(self.decisions(own={province}), (False, False, True))
            self.assertEqual(self.decisions(subjects=[set(), {province}]), (False, False, True))

    def test_original_conditions_resume(self):
        self.assertEqual(self.decisions(), (True, True, True))
        self.assertEqual(self.decisions(own={1057}), (True, True, True))  # impassable desert
        self.assertEqual(self.decisions(own={1149}, italian=False), (True, True, True))
        self.assertEqual(self.decisions(inferior=False), (False, True, False))
        self.assertEqual(self.decisions(lost=False), (False, True, False))
        self.assertEqual(self.decisions(axis=False), (True, False, True))
