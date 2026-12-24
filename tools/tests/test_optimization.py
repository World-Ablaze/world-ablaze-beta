"""Offline tests for performance references, decision guards and agent lookup."""
from __future__ import annotations

import contextlib
import io
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from tools.equipment_evaluator.pdx import Node, parse_file
from tools.gen import gen_optimization_reference as gen

sys.path.insert(0, str(gen.ROOT / "tools"))
import validation_plan
import wa


class Defines(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.game = self.root / "game/common/defines"
        self.mod = self.root / "common/defines"
        self.game.mkdir(parents=True)
        self.mod.mkdir(parents=True)
        (self.root / "descriptor.mod").write_text('replace_path="events"')
        (self.game / "00_defines.lua").write_text("""NDefines = {
NCountry = {
  EVENT_PROCESS_OFFSET = 20, -- CPU heavy
  ARRAY = {
    {1, 2}, -- inline
    {3, 4},
  },
  MULTIPLY = 7 * 24;
  OLD_INTEL = 0,4,
  QUOTED = "a--b",
  --[[ SKIP = 7,
  SKIP2 = 8, ]]
  ENABLED = true;
},
NAI = {
  ENABLED = false,
},
}
""", encoding="utf-8-sig")
        (self.mod / "05_defines.lua").write_text("""-- NDefines.NAI.ENABLED = true
NDefines.NCountry.EVENT_PROCESS_OFFSET = 7
NDefines.NCountry.NEW = 1
""")
        (self.mod / "06_graphics.lua").write_text("NDefines_Graphics.NCountry.NEW = 9\n")

    def test_values_and_locations(self):
        stock = gen.collect(self.game)
        self.assertEqual(len(stock), 7)
        self.assertEqual(stock["NCountry.ARRAY"][0].value, "{ {1, 2}, {3, 4}, }")
        self.assertEqual(stock["NCountry.MULTIPLY"][0].value, "7 * 24")
        self.assertEqual(stock["NCountry.OLD_INTEL"][0].value, "0")
        self.assertEqual(stock["NCountry.QUOTED"][0].value, '"a--b"')
        self.assertEqual(stock["NCountry.ENABLED"][0].location, "00_defines.lua:13")
        self.assertTrue(stock["NCountry.EVENT_PROCESS_OFFSET"][0].hint)
        with patch.object(gen, "GROUPS", {"Events": {"Interval": "NCountry.EVENT_PROCESS_OFFSET"}}):
            result, pending = gen.render(stock, gen.collect(self.mod), "1.2")
        self.assertFalse(pending)
        rows = result["all-defines.tsv"]
        self.assertIn("NCountry.EVENT_PROCESS_OFFSET\t20\t7\toverride", rows)
        self.assertIn("NCountry.NEW\tabsent\t9\tWA-only\t\t05_defines.lua:3, 06_graphics.lua:1", rows)
        self.assertIn("NAI.ENABLED\tfalse\tfalse\tinherited", rows)
        self.assertIn("NCountry.ENABLED\ttrue\ttrue\tinherited", rows)

    def test_new_hints_and_missing_keys(self):
        path = self.mod / "07_extra.lua"
        path.write_text("NDefines.NAI.TEST = 2\n  -- For optimization reasons\nNDefines.NAI.SCAN_FREQUENCY_HOURS = 1")
        with patch.object(gen, "GROUPS", {}):
            _, pending = gen.render({}, gen.collect(self.mod), "1")
        self.assertEqual(set(pending), {"NAI.TEST", "NAI.SCAN_FREQUENCY_HOURS"})
        with self.assertRaisesRegex(ValueError, "removed keys"):
            gen.render({}, {}, "1")

    def test_unrecognized_lua_fails_closed(self):
        for value in ("{ 1,", "compute()", "1; NDefines.NAI.OTHER = 2"):
            path = self.mod / "07_extra.lua"
            path.write_text("NDefines.NAI.TEST = " + value)
            with self.subTest(value=value), self.assertRaises(ValueError):
                gen.parse(path)

    def test_dry_run_write_and_drift(self):
        env = {"HOI4_INSTALL": str(self.root / "game"), "HOI4_VERSION": "1.2"}
        docs = self.root / "documentation/optimization"

        def run(*args):
            with (patch.object(gen, "ROOT", self.root), patch.object(gen, "DOCS", docs),
                  patch.object(gen.runpy, "run_path", return_value={"resolve": lambda: env}),
                  patch.object(gen, "GROUPS", {"Events": {"Range": "NCountry.EVENT_PROCESS_OFFSET"}}),
                  patch.object(sys, "argv", ["gen", *args]), contextlib.redirect_stdout(io.StringIO())):
                return gen.main()

        self.assertEqual(run(), 0)
        self.assertFalse(docs.exists())
        self.assertEqual(run("--check"), 1)
        self.assertFalse(docs.exists())
        self.assertEqual(run("--write"), 0)
        self.assertEqual(run("--check"), 0)
        (self.mod / "05_defines.lua").write_text("NDefines.NCountry.EVENT_PROCESS_OFFSET = 9")
        self.assertEqual(run("--check"), 1)
        self.assertIn("20\t7", (docs / "all-defines.tsv").read_text(encoding="utf-8"))


class DecisionGuards(unittest.TestCase):
    def test_yugoslav_coup_target_is_guarded_in_each_block(self):
        category = parse_file(gen.ROOT / "common/decisions/YUG.txt").get_block("YUG_peasant_uprisings")
        target = "event_target:YUG_communist_coup_target"

        def check_order(block, mandatory=True):
            # Only mandatory checks can protect a later sibling. A read under
            # NOT still needs a guard before entering the saved country.
            for key, op, value in block.items():
                if mandatory and (key, op, value) == ("country_exists", "=", target):
                    return True
                if key == target:
                    self.fail(f"Missing country_exists before {target}")
                if isinstance(value, Node):
                    if check_order(value, mandatory and key in ("hidden_trigger", "AND")):
                        return True
            return False

        for name in ("YUG_arm_communist_militants", "YUG_communist_coup"):
            decision = category.get_block(name)
            for field in ("visible", "available"):
                with self.subTest(decision=name, field=field):
                    blocks = list(decision.all(field))
                    self.assertTrue(blocks)
                    for _, _, block in blocks:
                        self.assertTrue(check_order(block), f"No mandatory guard for {target}")


class Lookup(unittest.TestCase):
    def test_index_and_miss(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(wa.optimize(None), 0)
            self.assertEqual(wa.optimize("wa_no_such_setting_951"), 1)
        self.assertIn("triggers.md", out.getvalue())
        self.assertIn("No snapshot match", out.getvalue())

    def test_cli_on_windows_and_mixed_case(self):
        result = subprocess.run(
            [sys.executable, "tools/wa.py", "optimize", "event_process_offset"],
            cwd=gen.ROOT, stdout=subprocess.PIPE, encoding="utf-8", check=True,
        )
        for item in ("triggers.md:", "engine.md:", "defines.md:", "vanilla ", " WA "):
            self.assertIn(item, result.stdout)

    def test_lua_spelling_and_version(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(wa.optimize("NDefines.NCountry.EVENT_PROCESS_OFFSET"), 0)
            self.assertEqual(wa.optimize("NDefines_Graphics.NGraphics.MAPICON_GROUP_PASSES"), 0)
        for name in ("NCountry.EVENT_PROCESS_OFFSET", "NGraphics.MAPICON_GROUP_PASSES"):
            self.assertIn(name, out.getvalue())
        # A changed install must prompt review of the separately maintained evidence.
        versions = set()
        for name in ("defines.md", "engine.md", "triggers.md"):
            doc = (gen.DOCS / name).read_text(encoding="utf-8")
            versions.add(re.search(r"HOI4 (\d+(?:\.\d+)+)", doc).group(1))
        self.assertEqual(len(versions), 1, "Review the engine and trigger notes after a patch")

    def test_checked_in_tables_and_routes(self):
        catalog = (gen.DOCS / "all-defines.tsv").read_text(encoding="utf-8").splitlines()
        keys = set()
        shortlist = set()
        for line in catalog[1:]:
            key, default, value, origin, stock, mod, label = line.split("\t")
            self.assertNotIn(key, keys)
            keys.add(key)
            if origin == "inherited":
                self.assertEqual(default, value)
                self.assertFalse(mod)
            else:
                self.assertTrue(mod)
            if label != "unclassified":
                shortlist.add(key)
        table = (gen.DOCS / "defines.md").read_text(encoding="utf-8")
        self.assertEqual(set(re.findall(r"^\| `([\w.]+)` \|", table, re.M)), shortlist)
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(wa.optimize(sorted(keys - shortlist)[0]), 0)
        self.assertIn("all-defines.tsv:", out.getvalue())
        for path in ("tools/wa.py", "documentation/optimization/triggers.md",
                     "tools/gen/gen_optimization_reference.py", ".claude/skills/wa-optimization/SKILL.md"):
            self.assertIn("optimization-tests", validation_plan.select([path]))
