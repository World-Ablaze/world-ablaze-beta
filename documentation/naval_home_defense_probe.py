"""Read-only feasibility checks for WA_AI_NAVAL_HOME_DEFENSE.md. No game simulation."""

import re
import sys
from collections import defaultdict
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools/gen"))
import gen_ai_landing_support as support  # noqa: E402
from equipment_evaluator.pdx import parse_text  # noqa: E402


def check(condition, message):
    if not condition:
        raise ValueError(message)


def coastline(maps):
    """Compare the two existing ways of mapping a state to its approaches."""
    _, beaches, states = maps
    shores, total = support.geography.build()
    links = {(r, s) for r, group in shores.items() for s in group}
    coast, landing = defaultdict(set), defaultdict(set)
    for region, state in links:
        coast[state].add(region)
    for province, regions in beaches.items():
        if province in states:
            landing[states[province]].update(regions)
    beach_links = {(r, s) for s, group in landing.items() for r in group}
    print("MEASURED seas / coastal seas / links / states", total, len(shores), len(links), len(coast))
    print("DERIVED sea control only / landing support only", sorted(links - beach_links),
          sorted(beach_links - links))
    print("DERIVED states facing multiple seas", sum(len(rs) > 1 for rs in coast.values()))
    print("DERIVED additional landing regions without naval terrain",
          sorted({r for r, _ in beach_links} - support.geography.sea_regions().keys()))
    for state, region in [(130, 365), (282, 90), (378, 89), (834, 54), (1032, 29), (629, 349)]:
        check(region in landing[state] and region in coast[state], f"shore {state}/{region}")
        print("MEASURED state", state, "seas", sorted(coast[state]))
    return coast


def landing_collision(maps):
    """Pass an extra owner's predicate to the real renderer, without changing any file."""
    owners = support.naval_owners()
    print("MEASURED existing dominance regions outside landing support", sorted(owners))
    ops = support.load_operations(maps)
    lead = int(re.search(r"\blead_days\s*=\s*(\d+)", support.CONSTANTS.read_text())[1])
    target = ROOT / support.TR / "WA_AI_LANDING_support_generated.txt"
    key = "WA_AI_LANDING_should_prioritize_naval_365"
    marker = "WA_AI_NAVAL_should_defend_probe_365"

    def gate():
        tree = parse_text(support.render(ops, lead)[target])
        return support.predicate(tree.get_block(key).entries)

    before = gate()
    check(marker not in before and "has_naval_request_365" in before, before)
    with patch.object(support, "naval_owners", return_value={**owners, 365: [marker + " = yes"]}):
        after = gate()
    check("NOT = { AND = { " + marker + " = yes } }" in after, after)
    print("MEASURED simulated additional owner", after)


def localize(approaches, lost, contacts):
    """Potential level-four seas for an activated order, without guessing a route."""
    if len(approaches) == 1:
        return approaches
    return (approaches & lost) or (approaches & contacts)


def maintain(day, observed, expires, eligible=True):
    """Proposed daily semantics. Only fresh evidence can extend an emergency."""
    if not eligible:
        return 0, None
    if observed >= 3:
        return observed, day + 7
    if expires is not None and day < expires:
        return 3, expires
    return observed, None


def choose(rows, slots, previous=()):
    """Rows are (sea, threat 0..4, coastal tier 1..3). Keep the best paired observation."""
    best = {}
    for sea, level, tier in rows:
        if level:
            best[sea] = max(best.get(sea, (0, 0)), (level, -tier))
    return sorted(best, key=lambda r: (*best[r], r in previous, -r), reverse=True)[:slots]


def priority(home, landing, external, blocked=False):
    """A hard ban vetoes the proposed naval request. Ties go to the landing, then home."""
    if blocked:
        return None
    value, _, source = max((landing, 3, "landing"), (home, 2, "home"), (external, 1, "external"))
    return (source, value) if value else None


def examples(coast):
    # Geography from the map, all live conditions below are fictitious.
    check(localize(coast[282], set(), set()) == {90}, "single coast")
    check(not localize(coast[1032], set(), set()), "ambiguous coast")
    sicily = localize(coast[1032], {29}, {169})
    check(sicily == {29}, "prefer confirmed enemy control")
    level, expiry = maintain(0, 4, None)
    check((level, expiry) == (4, 7), "activate")
    check(maintain(1, 1, expiry) == (3, 7), "port does not renew")
    check(maintain(7, 1, expiry) == (1, None), "release")
    check(maintain(6, 3, expiry) == (3, 13), "new evidence")
    check(maintain(2, 4, expiry, eligible=False) == (0, None), "peace")
    print("DERIVED policy examples passed 3 localization and 5 alert transitions")
    cases = [
        ("east coast", [(365, 3, 2), (18, 1, 1)], 1, [], [365]),
        ("Pacific, no opposite port", [(90, 4, 1), (79, 2, 2)], 1, [], [90]),
        ("two oceans", [(89, 3, 2), (54, 4, 1)], 2, [], [54, 89]),
        ("Sicily, enemy controls one sea",
         [(r, 4 if r in sicily else 1, 2) for r in coast[1032]], 1, [], [29]),
        ("same sea twice", [(90, 1, 1), (90, 4, 2), (79, 4, 1)], 2, [], [79, 90]),
        ("retain equal candidate", [(90, 2, 1), (79, 2, 1)], 1, [90], [90]),
        ("no surface ships", [(90, 4, 1)], 0, [], []),
        ("peace", [], 4, [90], []),
    ]
    for label, rows, slots, previous, expected in cases:
        check(choose(rows, slots, previous) == expected, label)
    conflicts = [
        ((40, 100, 0, False), ("landing", 100)),
        ((100, 100, 70, False), ("landing", 100)),
        ((100, 0, 100, False), ("home", 100)),
        ((60, 0, 70, False), ("external", 70)),
        ((100, 0, 0, True), None),
        ((0, 0, 0, False), None),
    ]
    for values, expected in conflicts:
        check(priority(*values) == expected, str(values))
    print("DERIVED policy examples passed", len(cases), "selection and", len(conflicts), "arbitration")


if __name__ == "__main__":
    maps = support.map_regions()
    examples(coastline(maps))
    landing_collision(maps)
