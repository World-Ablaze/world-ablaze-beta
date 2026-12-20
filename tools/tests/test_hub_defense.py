"""Static map and order contracts. The in-game walk is checked by wa_sov_hubs."""
import re
import unittest
from collections import Counter, defaultdict

from tools.gen.gen_sov_hub_defense import COMMON, STEM, THEATRES, configuration


def read(name):
    return (COMMON / name).read_text(encoding="utf-8")


class HubOrders(unittest.TestCase):
    def test_posture_contract(self):
        weekly = read("on_actions/WA_AI_misc_on_actions.txt").split("\ton_weekly = {", 1)[1]
        self.assertLess(weekly.index(STEM + "update_posture = yes"),
                        weekly.index(STEM + "refresh_hubs = yes"))
        writer = read(f"scripted_effects/{STEM}posture_effects.txt")
        # A minor that shrank can retain its previous rating. Match both the writer and reset.
        threshold = re.search(r"unrated_max_states = (\d+)", read("script_constants/wa_ai_theatre.txt"))[1]
        filters = re.findall(r"every_enemy_country = \{\s*limit = \{[^}]*?"
                             r"is_major = yes\s+num_of_controlled_states > (\d+)", writer)
        self.assertEqual(filters, [threshold, threshold])
        gates = read(f"scripted_triggers/{STEM}THEATRE_gate_triggers.txt")
        planner = gates.split(STEM + "can_plan_sov_hubs = {", 1)[1].split("\n}", 1)[0]
        self.assertNotIn("WA_AI_sov_hub_states", planner)
        contact = gates.split(STEM + "is_defensive_hub_contact = {", 1)[1].split("\n}", 1)[0]
        for rating in ("WA_AI_MILITARY_posture_vs_@PREV", "WA_AI_MILITARY_posture"):
            self.assertIn(f"has_variable = {rating}\n", contact)
            self.assertIn(f"check_variable = {{ {rating} = 0 }}", contact)

    def test_land_corridors_and_starting_hubs(self):
        state = {int(p): int(s) for s, p in re.findall(
            r"ids@(\d+) = (\d+)", read("scripted_effects/WA_AI_MAP_state_provinces.txt"))}
        links = defaultdict(set)
        for a, b in re.findall(r"connections_(\d+) = (\d+)",
                               read("scripted_effects/WA_AI_MAP_province_connections.txt")):
            if int(a) in state and int(b) in state:
                links[state[int(a)]].add(state[int(b)])
        nodes = Counter(state[int(line.split()[1])] for line in
                        read("../map/supply_nodes.txt").splitlines() if line.strip())
        # A transit state with no initial hub can still connect two rings.
        for profile, start, targets, outside in [
            ("sov", 219, {398, 653, 572, 876}, {403, 408, 1074}),
            ("fra", 855, {14, 17, 735}, {1, 1061, 1064}),
            ("chi", 608, {620, 605, 325}, {524, 591, 617}),
        ]:
            _, limits = configuration(profile)
            self.assertIn(start, limits)
            self.assertFalse(outside.intersection(limits))
            seen, todo = {start}, [start]
            while todo:
                new = links[todo.pop()].intersection(limits) - seen
                todo.extend(new)
                seen.update(new)
            self.assertTrue(targets <= seen & nodes.keys(), profile)
            self.assertTrue(all(nodes[s] <= cap for s, cap in limits.items()), profile)

    def test_order_variants(self):
        for profile in THEATRES:
            share, limits = configuration(profile)
            country = f"{STEM}COUNTRY_{profile.upper()}_THEATRE"
            orders = read(f"ai_strategy/{country}_hubs_generated.txt")
            gates = read(f"scripted_triggers/{STEM}{profile}_hubs_generated.txt")
            self.assertEqual(set(map(int, re.findall(r"\bstate = (\d+)", gates))), limits.keys())
            variants = re.findall(rf"^{country}_hub_(\d+)_count_(\d+) = (.*?^\}})",
                                  orders, re.M | re.S)
            self.assertCountEqual([(int(s), int(n)) for s, n, _ in variants],
                                  [(s, n) for s, cap in limits.items() for n in range(1, cap + 1)])
            for state, count, block in variants:
                gate = f"{STEM}should_guard_{profile}_hub_count_{count}"
                self.assertIn(f"{gate} = {{", gates)
                self.assertIn(f"{state} = {{ {gate} = yes }}", block)
                self.assertIn(f"order_id = {10000 + int(state)}\n", block)
                self.assertIn(f"states = {{ {state} }}", block)
                self.assertIn(f"ratio = {int(count) * share / 1000:.3f}\n", block)
                self.assertIn("subtract_fronts_from_need = no", block)
                self.assertIn("abort_when_not_enabled = yes", block)

    def test_legacy_reserve_coverage(self):
        gates = read(f"scripted_triggers/{STEM}THEATRE_gate_triggers.txt")
        for profile in ("fra", "chi"):
            _, limits = configuration(profile)
            source = read(f"ai_strategy/{STEM}COUNTRY_{profile.upper()}_THEATRE.txt")
            skip = gates.split(f"{STEM}should_keep_{profile}_reserve = {{", 1)[1].split("\n}", 1)[0]
            for block in re.findall(r"^WA_AI_\w+ = \{.*?^\}", source, re.M | re.S):
                if "type = put_unit_buffers" not in block:
                    continue
                states = {int(s) for group in re.findall(r"states = \{([\d\s]+)\}", block)
                          for s in group.split()} & limits.keys()
                if states:
                    decision = re.search(r"WA_AI_MILITARY_should_\w+", block)[0]
                    self.assertIn(decision, skip)
                    for state in states:
                        self.assertRegex(skip, rf"\bstate = {state}\b")

    def test_fra_glacis_and_garrison_release(self):
        consts = read("script_constants/wa_ai_theatre.txt")
        self.assertRegex(consts, r"fra_hubs\s*=\s*\{[^}]*\bsurrender\s*=\s*0\.02\b")
        self.assertRegex(consts, r"fra_hubs\s*=\s*\{[^}]*\bbel_surrender\s*=\s*0\.20\b")
        self.assertRegex(consts, r"fra_hubs\s*=\s*\{[^}]*\bper_hub_permille\s*=\s*45\b")
        self.assertRegex(consts, r"fra_hubs\s*=\s*\{[^}]*\bbudget_permille\s*=\s*1500\b")
        cfg = read("scripted_triggers/WA_AI_CONFIG.txt")
        self.assertIn("WA_AI_CONFIG_is_fra_hub_glacis = {", cfg)
        self.assertIn("WA_AI_CONFIG_is_fra_hub_historical_1940 = {", cfg)
        gates = read("scripted_triggers/WA_AI_MILITARY_THEATRE_gate_triggers.txt")
        glacis = gates.split(STEM + "is_fra_glacis_collapsing = {", 1)[1].split("\n}", 1)[0]
        self.assertIn("WA_AI_CONFIG_is_fra_hub_glacis = yes", glacis)
        self.assertIn("constant:wa_ai_theatre.fra_hubs.bel_surrender", glacis)
        self.assertNotIn("has_capitulated", glacis)
        fra_gate = gates.split(STEM + "should_defend_fra_hubs = {", 1)[1].split("\n}", 1)[0]
        self.assertIn("WA_AI_CONFIG_is_fra_hub_historical_1940 = yes", fra_gate)
        fra_skip = gates.split(STEM + "should_keep_fra_reserve = {", 1)[1].split("\n}", 1)[0]
        self.assertRegex(fra_skip, r"OR\s*=\s*\{\s*state = 28\b")
        for gate_name in ("should_fra_garrison_the_maginot", "should_fra_pre_fall_rot_reserve"):
            body = gates.split(STEM + gate_name + " = {", 1)[1].split("\n}", 1)[0]
            self.assertIn("NOT = { WA_AI_MILITARY_should_defend_fra_hubs = yes }", body)
        fra_front = read("ai_strategy/WA_AI_MILITARY_COUNTRY_FRA_FRONT.txt")
        rel = fra_front.split(STEM + "COUNTRY_FRA_FRONT_hub_defense_release_garrison = {", 1)[1].split("\n}", 1)[0]
        self.assertIn("WA_AI_MILITARY_should_defend_fra_hubs = yes", rel)
        self.assertIn("type = garrison", rel)
        self.assertIn("value = -5000", rel)

    def test_chi_tuning_and_city_reserve_suspension(self):
        consts = read("script_constants/wa_ai_theatre.txt")
        self.assertRegex(consts, r"chi_hubs\s*=\s*\{[^}]*\bper_hub_permille\s*=\s*55\b")
        self.assertRegex(consts, r"chi_hubs\s*=\s*\{[^}]*\bbudget_permille\s*=\s*1500\b")
        gates = read("scripted_triggers/WA_AI_MILITARY_THEATRE_gate_triggers.txt")
        for gate_name in (
            "should_chi_guard_sichuan",
            "should_chi_guard_chengdu",
            "should_chi_guard_chonqing",
            "should_chi_guard_changde_changsha",
            "should_chi_guard_wuhan",
            "should_chi_guard_nanning",
            "should_chi_guard_kunming",
        ):
            body = gates.split(STEM + gate_name + " = {", 1)[1].split("\n}", 1)[0]
            self.assertIn("NOT = { WA_AI_MILITARY_should_defend_chi_hubs = yes }", body, gate_name)
        ports = gates.split(STEM + "should_chi_guard_ports = {", 1)[1].split("\n}", 1)[0]
        self.assertNotIn("should_defend_chi_hubs", ports)


if __name__ == "__main__":
    unittest.main()
