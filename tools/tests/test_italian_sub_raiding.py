"""Evaluate the actual Gibraltar rule with synthetic control and war relationships."""
import unittest
from pathlib import Path

from tools.equipment_evaluator.pdx import parse_file

ROOT = Path(__file__).resolve().parents[2]


class ItalianSubRaiding(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rules = parse_file(ROOT / "map/adjacency_rules.txt")
        cls.strait, = (r for _, _, r in rules.all("adjacency_rule")
                       if r.get_str("name") == "GIBRALTAR_STRAIT")
        cls.triggers = dict(parse_file(
            ROOT / "common/scripted_triggers/WA_AI_NAVAL_triggers.txt").named_blocks())

    def blocked(self, gibraltar="enemy", suez="enemy", *, italian=True, ai=True, war=True, flag=False):
        controllers = {"118": gibraltar, "923": suez}
        facts = {"WA_AI_MILITARY_is_italian_homeland_power": italian, "is_ai": ai, "has_war": war}
        relations = {"has_war_with": "enemy", "is_subject_of": "subject",
                     "is_in_faction_with": "ally", "has_war_together_with": "partner"}

        def match(node, scope="country"):
            return all(term(k, v, scope) for k, _, v in node.entries)

        def term(key, value, scope):
            if key == "OR":
                return any(term(k, v, scope) for k, _, v in value.entries)
            if key == "NOT":
                return not match(value, scope)
            if key in controllers:
                self.assertEqual(scope, "country")
                return match(value, key)
            if key == "is_controlled_by":
                self.assertEqual(value, "PREV")
                return controllers[scope] == "self"
            if key == "CONTROLLER":
                return match(value, controllers[scope])
            if key in relations:
                self.assertEqual(value, "PREV.PREV")
                return scope == relations[key]
            if key == "has_country_flag":
                self.assertEqual(value, "GIBRALTER_BLOCKED_FOR_COUNTRY")
                return flag
            self.assertEqual(value, "yes")
            return facts[key] if key in facts else match(self.triggers[key], scope)

        return match(self.strait.get_block("is_disabled"))

    def test_only_submarines_have_enemy_or_contested_passage(self):
        for relation in ("enemy", "contested"):
            self.assertEqual(self.strait.get_block(relation).scalar_map(),
                             dict(army="no", navy="no", submarine="yes", trade="no"))
        self.assertTrue(self.blocked())
        self.assertTrue(self.blocked(suez="neutral"))

    def test_capture_either_exit_and_lose_both(self):
        for side in ("self", "subject", "ally", "partner"):
            with self.subTest(side=side):
                self.assertFalse(self.blocked(gibraltar=side))
                self.assertFalse(self.blocked(suez=side))
                self.assertFalse(self.blocked(gibraltar=side, suez=side))
                self.assertTrue(self.blocked())

    def test_other_access_rules(self):
        self.assertFalse(self.blocked(ai=False))
        self.assertFalse(self.blocked(italian=False))
        self.assertFalse(self.blocked(war=False))
        self.assertFalse(self.blocked(gibraltar="neutral"))
        self.assertTrue(self.blocked(italian=False, flag=True))
        self.assertTrue(self.blocked(suez="self", flag=True))
