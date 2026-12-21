"""Exercise the actual generated branches with synthetic facts, without running HOI4."""
import re
import unittest
from pathlib import Path

from tools.equipment_evaluator.pdx import parse_file

COMMON = Path(__file__).resolve().parents[2] / "common"
PICK = "WA_AI_NAVAL_HOME_region"
BASE = "WA_AI_NAVAL_HOME_"


class HomeDefense(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.defs = {}
        for folder in ("scripted_effects", "scripted_triggers"):
            for path in (COMMON / folder).glob(BASE + "*.txt"):
                cls.defs.update(parse_file(path).named_blocks())
        strategies = parse_file(COMMON / "ai_strategy/WA_AI_NAVAL_DEFAULT_home_defense_generated.txt")
        cls.strategies = list(strategies.named_blocks())

    def setUp(self):
        self.vars = {"num_ships_with_type@screen": 5}
        self.temps = {}
        self.facts = {"exists": "yes", "is_ai": "yes", "has_war": "yes", "has_capitulated": "no"}
        self.lost, self.home, self.incoming, self.veto = set(), set(), set(), set()

    def _read_var(self, name):
        if name in self.temps:
            return self.temps[name]
        return self.vars[name]

    def condition(self, key, value):
        if key in self.defs:
            return self.match(self.defs[key])
        if key in self.facts:
            return self.facts[key] == value
        if key == "has_enemy_naval_control":
            return int(value) in self.lost
        if key.isdigit():
            self.assertEqual(value.scalar_map(), dict(is_owned_by="PREV", is_core_of="PREV",
                                                     is_controlled_by="PREV"))
            return int(key) in self.home
        if key == "any_enemy_country":
            order = value.get_block("has_naval_invasion_against_state")
            self.assertEqual(order.get_str("activated"), "yes")
            return int(order.get_str("state")) in self.incoming
        if key == "has_variable":
            return value in self.vars or value in self.temps
        if key == "check_variable":
            (name, op, rhs), = value.entries
            self.assertIn(op, ("=", ">"))
            val = self._read_var(name)
            return val == int(rhs) if op == "=" else val > int(rhs)
        if key == "OR":
            return any(self.condition(k, v) for k, _, v in value.entries)
        if key in ("AND", "NOT"):
            return self.match(value) == (key == "AND")
        # Existing country/faction rules are external inputs, never simulated as engine decisions.
        if key.startswith("WA_AI_") and not key.startswith(BASE):
            return key in self.veto
        self.fail(f"Unknown condition {key}")

    def match(self, node):
        return all(self.condition(k, v) for k, _, v in node.entries)

    def apply(self, node):
        taken = False
        for k, _, v in node.entries:
            if k in ("if", "else_if"):
                if k == "if":
                    taken = False
                if not taken and self.match(v.get_block("limit")):
                    self.apply(v)
                    taken = True
            elif k == "limit":
                continue
            elif k in self.defs:
                self.apply(self.defs[k])
            elif k == "set_temp_variable":
                (name, _, rhs), = v.entries
                self.temps[name] = int(rhs) if rhs.isdigit() else self._read_var(rhs)
            elif k == "set_variable":
                (name, _, rhs), = v.entries
                self.vars[name] = int(rhs) if rhs.isdigit() else self._read_var(rhs)
            elif k == "clear_variable":
                # Permanent namespace only: fail loudly if called on a temp-only variable.
                self.assertNotIn(v, self.temps, f"clear_variable called on temp {v}")
                self.vars.pop(v, None)
            else:
                self.fail(f"Unknown effect {k}")

    def requests(self):
        return [int(b.get_block("ai_strategy").get_str("id")) for _, b in self.strategies
                if self.match(b.get_block("enable"))]

    def pulse(self, expected):
        self.temps.clear()
        self.apply(self.defs[BASE + "update"])
        self.temps.clear()
        self.assertEqual(self.vars.get(PICK), expected)
        self.assertEqual(self.requests(), [] if expected is None else [expected])
        self.assertFalse(any(k.startswith("_nhd") for k in self.vars))

    def test_map_and_landing_guards(self):
        actual = set()
        landing = (COMMON / "scripted_triggers/WA_AI_LANDING_support_generated.txt").read_text()
        for _, b in self.strategies:
            self.assertEqual(b.get_str("abort_when_not_enabled"), "yes")
            order = b.get_block("ai_strategy")
            self.assertEqual(order.get_str("type"), "naval_dominance")
            self.assertEqual(order.get_str("value"), "100")
            r = order.get_str("id")
            self.assertNotIn(r, actual)
            actual.add(r)
            veto = self.defs[BASE + "should_yield_" + r].get_block("OR")
            request = "WA_AI_LANDING_has_naval_request_" + r
            self.assertEqual(veto.get_str(request) == "yes", "\n" + request + " = {" in landing)
        areas = (COMMON / "ai_strategy/WA_AI_NAVAL_DEFAULT_sea_control_generated.txt").read_text()
        self.assertEqual(actual, set(re.findall(r"avoid_lost_sea_(\d+) = \{", areas)))

    def test_two_oceans_and_reselection(self):
        self.home = {834, 378}
        self.lost = {54, 89}
        self.pulse(54)
        self.incoming = {378}
        self.pulse(89)
        self.incoming.clear()
        self.pulse(89)
        self.home.remove(378)
        self.assertEqual(self.requests(), [])
        self.pulse(54)
        self.lost.clear()
        self.pulse(None)

    def test_east_coast_landing_and_conflicts(self):
        self.home, self.lost = {130, 127}, {365, 18}
        self.incoming = {6}  # Shares the sea, but is not one of our states.
        self.pulse(18)
        self.incoming.add(130)
        self.pulse(365)
        self.veto.add("WA_AI_LANDING_has_naval_request_365")
        self.assertEqual(self.requests(), [])
        self.pulse(18)
        self.veto.add("WA_AI_NAVAL_should_avoid_lost_sea_18")
        self.pulse(None)

    def test_sicily_and_mediterranean_owner(self):
        self.home, self.lost, self.incoming = {1032}, {29, 169, 218}, {1032}
        self.pulse(29)
        self.veto.update({"WA_AI_MILITARY_is_allied_naval_corridor_user",
                          "WA_AI_MILITARY_FACTION_owns_naval_mediterranean_corridor",
                          "WA_AI_MILITARY_has_ocean_going_fleet", "WA_AI_MILITARY_NAVAL_med_raid_base_held"})
        self.pulse(169)

    def test_kanto_cleanup_and_reentry(self):
        self.home, self.lost = {282}, {90}
        for key in self.facts:
            self.pulse(90)
            previous = self.facts[key]
            self.facts[key] = "yes" if previous == "no" else "no"
            self.assertEqual(self.requests(), [])
            self.pulse(None)
            self.facts[key] = previous
        self.pulse(90)
        self.vars["num_ships_with_type@screen"] = 0
        self.pulse(None)

    def test_harness_interpreter(self):
        from tools import read_harness_log

        good = [
            "1940.7.17 | EXPLAIN NAVAL HOME DEFENSE | United Kingdom",
            "  eligible=1 screens=120 saved_sea=365",
            "  sea=18 incoming=0 conflict=1 request=0",
            "  sea=365 incoming=1 conflict=0 request=1",
            "  end",
        ]
        rows = read_harness_log.interpret_naval_home_defense(good)
        self.assertEqual(
            [(k, v) for k, v, _ in rows],
            [("ELIGIBILITY", "READY"), ("SELECTION", "SEA 365"),
             ("sea 18", "YIELD"), ("sea 365", "ARMED")],
        )
        broken = [
            "  eligible=1 screens=120 saved_sea=365",
            "  sea=18 incoming=0 conflict=0 request=1",
            "  sea=365 incoming=1 conflict=0 request=1",
            "  end",
        ]
        self.assertEqual(read_harness_log.interpret_naval_home_defense(broken)[0][1], "STOP")
