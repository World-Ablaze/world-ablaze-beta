"""Regression cases for the read-only migration pilot. No game installation needed."""
from __future__ import annotations

import contextlib
import datetime as dt
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_engine_docs
import check_ai_layers
import check_worklist
import check_worklist_selftest
import harness_pilot
import read_harness_log
import wa
import work_view
import validation_plan

LEDGER = """## OPEN
### landing - TESTED (2026-12-11)
- Verification (campaign): confirm fleets and cleanup.
- Closed when: a fresh campaign passes.
### pending - SHIPPED-UNTESTED (2026-12-13)
- Closed when: owner checks.
### spy - PARKED (2026-09-27)
- Owner follow-up pending console and campaign checks. Run event wa_it.1 SOV
- State: SHIPPED-UNTESTED (owner console run owed).
- Closed when: cipher defence holds.
## PARKED
### target - PARKED (2026-12-12)
- Campaign 44bfcf29. Console still owed.
- Verification: repeat event wa_it.1 SOV in winter.
- Closed when both targets differ.
### hubs - PARKED (2026-12-12)
- Owner follow-up pending game checks.
- Campaign 44bfcf29. CAMPAIGN-OK with a caveat.
- Verification / closed when: follow-up passes.
### no-test - PARKED (2026-12-12)
- State: No harness owed.
## CLOSED (archive)
| Date | Subject | Note |
| --- | --- | --- |
| 2026-12-10 | done | First | second |
"""


class Ledger(unittest.TestCase):
    def test_headings_across_sections(self):
        view = work_view.parse(LEDGER, dt.date(2026, 12, 17))
        self.assertEqual(view["problems"], [])
        self.assertEqual(len(view["closed"]), 1)
        self.assertEqual(view["counts"], {"PARKED": 4, "TESTED": 1, "SHIPPED-UNTESTED": 1})
        items = {s["slug"]: s for s in view["subjects"]}
        self.assertTrue(items["pending"]["stale"])
        self.assertEqual(items["spy"]["console"], "review")
        self.assertEqual(items["target"]["console"], "review")
        self.assertEqual(items["landing"]["campaign"], "review")
        self.assertEqual(items["hubs"]["console"], "review")
        self.assertEqual(items["no-test"]["console"], "unknown")
        self.assertEqual([s for s in items if not items[s]["criteria"]], ["no-test"])
        self.assertEqual(view["commands"]["event wa_it.1 SOV"], ["spy", "target"])

    def test_format_and_deadline(self):
        view = work_view.parse(LEDGER, dt.date(2026, 12, 16))
        self.assertFalse(any(s["stale"] for s in view["subjects"]))
        for broken in ("", LEDGER.replace("hubs -", "target -"), LEDGER.replace("## OPEN", "## OPNE"),
                       LEDGER.replace("2026-12-11", "2026-19-40"),
                       LEDGER.replace("TESTED", "BAD")):
            self.assertTrue(work_view.parse(broken)["problems"])

    def test_real_gate_checks_parked_criteria(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "WORK.md").write_text(LEDGER, encoding="utf-8")
            with patch.object(check_worklist, "WORK", root / "WORK.md"):
                rep = check_worklist.Report()
                check_worklist.check_work(rep, dt.date(2026, 12, 17))
                self.assertEqual([r["code"] for r in rep.rows], ["UNTESTED-STALE", "NO-EXIT"])

    def test_legacy_table(self):
        view = work_view.parse(check_worklist_selftest.CLEAN_WORK)
        self.assertEqual(view["subjects"][-1]["slug"], "gamma")
        self.assertTrue(view["subjects"][-1]["criteria"])

    def test_annotated_date_preserves_original_deadline(self):
        text = LEDGER.replace("(2026-12-13)", "(2026-12-13, reopened)")
        view = work_view.parse(text, dt.date(2026, 12, 17))
        self.assertFalse(view["problems"])
        self.assertTrue(view["subjects"][1]["stale"])


class Pilot(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.work = self.root / "WORK.md"
        self.work.write_text(LEDGER, encoding="utf-8")
        self.checklist = self.root / harness_pilot.CHECKLIST
        self.checklist.parent.mkdir(parents=True)
        self.checklist.write_text("## Campaign registry\n| `44bfcf29` | old |\n## FUNDAMENTAL\n",
                                  encoding="utf-8")
        self.invoke("--init")

    def invoke(self, *args):
        out = io.StringIO()
        with patch.object(wa, "ROOT", self.root), patch.object(wa, "git", return_value="abc"), \
                patch.object(sys, "argv", ["wa", "pilot", "--json", *args]), contextlib.redirect_stdout(out):
            self.assertEqual(wa.main(), 0)
        return json.loads(out.getvalue())

    def test_baseline_and_completed_observations_cannot_be_replaced(self):
        with self.assertRaises(FileExistsError):
            self.invoke("--init")
        key = self.invoke("--start", "spy")["id"]
        self.assertEqual(self.invoke()["completed"], [])
        self.invoke("--finish", key, "--issue", "wrong date")
        with self.assertRaises(FileExistsError):
            self.invoke("--finish", key)
        self.assertEqual(self.invoke()["completed"][0]["issue"], "wrong date")
        self.assertEqual(self.work.read_text(encoding="utf-8"), LEDGER)

    def test_parallel_sessions_are_separate_and_an_omission_is_visible(self):
        # A fast local run can start and finish within the same clock tick.
        times = iter(f"2026-12-17T10:00:0{i}+00:00" for i in range(4))
        snapshot = harness_pilot.snapshot
        self.enterContext(patch.object(
            harness_pilot, "snapshot",
            side_effect=lambda *args: {**snapshot(*args), "time": next(times)},
        ))
        a = self.invoke("--start", "spy")["id"]
        b = self.invoke("--start", "target")["id"]
        self.work.write_text(LEDGER.replace("Console still owed.", "Updated.").replace(
            "pending - SHIPPED-UNTESTED", "pending - PARKED"), encoding="utf-8")
        self.invoke("--finish", b)
        report = self.invoke("--finish", a)
        self.assertEqual(len(report["overlaps"]), 1)
        self.assertTrue(any("target:" in line for line in report["reviews"]))
        self.assertTrue(any("pending:" in line for line in report["reviews"]))
        self.assertFalse(report["pending"])

    def test_append_only_and_a_new_campaign(self):
        key = self.invoke("--start", "spy")["id"]
        with self.assertRaises(ValueError):
            self.invoke("--finish", key, "--campaign", "44bfcf29")
        text = self.checklist.read_text(encoding="utf-8").replace("## FUNDAMENTAL",
            "| `aabbccdd` | fresh |\n## FUNDAMENTAL")
        self.checklist.write_text(text, encoding="utf-8")
        with self.assertRaises(ValueError):
            self.invoke("--finish", key, "--campaign", "aabbccdd")
        text += "".join(f"\n### {item}. Test\n  - 2026-12-17 · `aabbccdd` · NOT CHECKED\n"
                        for item in harness_pilot.FUNDAMENTALS)
        self.checklist.write_text(text, encoding="utf-8")
        self.work.write_text(LEDGER.replace("## PARKED", "- Additional evidence.\n## PARKED"), encoding="utf-8")
        report = self.invoke("--finish", key, "--campaign", "aabbccdd")
        self.assertEqual(report["reviews"], [])
        self.assertEqual(report["new_campaigns"], ["aabbccdd"])
        self.assertEqual(report["completed"][0]["campaign"], "aabbccdd")


class Routing(unittest.TestCase):
    def test_missing_reference_is_never_created_by_a_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            baseline = Path(tmp) / "baseline.json"
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertNotEqual(check_ai_layers.run(tmp, baseline_path=baseline), 0)
            self.assertFalse(baseline.exists())

    def test_checklist_keeps_both_checks(self):
        chosen = validation_plan.select([".claude/skills/wa-campaign-checklist/references/checklist.md"])
        self.assertEqual(chosen, {"ledger", "references"})

    def test_cross_system_or_unknown_uses_every_gate(self):
        for path in ["common/scripted_triggers/WA_AI_CONFIG.txt", "tools/gen/gen_sov_hub_defense.py",
                     "tools/techtree_registry.json", "unknown.new"]:
            self.assertEqual(validation_plan.select([path]), set(validation_plan.COMMANDS))


class Engine(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.env = dict(HOI4_INSTALL=folder.name, HOI4_VERSION="1.2", HOI4_GHIDRA_PROJECTS=folder.name)
        self.binary = self.root / "hoi4.exe"

    def status(self):
        return wa.project_status(self.env)["project"]

    def match(self):
        self.binary.write_bytes(b"fixture")
        digest = hashlib.sha256(b"fixture").hexdigest()
        (self.root / "hoi4_1.2.stamp").write_text(f"version=1.2\nsha256={digest}\n")
        (self.root / "hoi4_1.2.gpr").touch()
        (self.root / "hoi4_1.2.rep").mkdir()

    def test_missing_and_stale(self):
        self.assertEqual(self.status(), "NO-INSTALL")
        self.binary.write_bytes(b"fixture")
        self.assertEqual(self.status(), "NO-PROJECT")
        self.match()
        self.assertEqual(self.status(), "MATCH")
        (self.root / "hoi4_1.2.gpr").unlink()
        self.assertEqual(self.status(), "INCOMPLETE")
        self.binary.write_bytes(b"another build")
        self.assertEqual(self.status(), "STALE")

    def test_campaign_and_docs_are_independent(self):
        self.match()
        report = check_engine_docs.Report()
        report.add("ERROR", "DRIFT-REPO", "common/example.md: stale")
        with patch.object(check_engine_docs, "run", return_value=(report, 1)):
            self.assertFalse(wa.engine_status(self.env, "1.1")["compatible"])
            state = wa.engine_status(self.env, "1.2")
            self.assertTrue(state["compatible"])
            self.assertEqual(state["documents"], {"common/example.md": ["DRIFT-REPO"]})


class Controls(unittest.TestCase):
    header = [
        "=== INTEL TARGETS ===",
        "  who : THIS = Italy   ROOT = Italy  FROM = France",
        "  scope : always=1 I-am-ROOT=1 I-am-THIS=1 ROOT-scope-usable=1 control-false=0",
        "  STOP unless 1 1 1 1 0",
        "  REQUESTS NONE",
    ]

    def test_real_logs_required(self):
        good = check_worklist_selftest.CLEAN_HARNESS
        self.assertTrue(check_worklist.has_context_header(good))
        for bad in (good.replace("log =", "# log ="), good.replace("control-false", "false"),
                    good.replace("always=[?a]", "always=1"),
                    good.replace("scope :", 'other"\n}\nWA_TEST_other = {\n log = "scope :')):
            self.assertFalse(check_worklist.has_context_header(bad))

    def test_context_does_not_determine_outcome(self):
        run = [("12:30:01", "1941.08.01.01", t) for t in self.header]
        check = read_harness_log.check_context
        self.assertIsNone(check(run, "Italy", "1941.08.01.01"))
        self.assertIsNotNone(check(run, "France"))
        self.assertIsNotNone(check(run, date="1941.08.02.01"))
        self.assertIsNotNone(check(run + run))
        self.assertIsNotNone(check(run[:2]))
        self.assertIsNotNone(check([("12:00", "1941.01.01.01", "banner")] + run))
        self.assertIsNotNone(check([(w, d, t.replace("Italy", " ")) for w, d, t in run]))
        for poison in ("I-am-ROOT=0", "I-am-ROOT=1 I-am-ROOT=0", "I-am-ROOT=1.2"):
            bad = [(w, d, t.replace("I-am-ROOT=1", poison)) for w, d, t in run]
            self.assertIsNotNone(check(bad))

    def test_buffered_logs_cannot_produce_a_negative_finding(self):
        for interpret in read_harness_log.INTERPRETERS.values():
            self.assertIn("STOP", {verdict for _, verdict, _ in interpret(self.header)})
        capabilities = "  capability : can_provide_naval=1 can_provide_air=1"
        full = self.header + [capabilities, "  end"]
        rows = read_harness_log.interpret_landing(full)
        self.assertIn(("REQUESTS", "NONE"), [(key, verdict) for key, verdict, _ in rows])
        broken = full[:-1] + ["  request naval region=169", "  end"]
        self.assertEqual(read_harness_log.interpret_landing(broken)[0][1], "STOP")

    def test_newest_marker_after_bannered_run(self):
        rows = ["====", "PDX TEST", "---- end PDX TEST.", "====", "PDX TEST", "partial"]
        runs = read_harness_log.extract_runs(rows, "PDX TEST")
        self.assertEqual(len(runs), 2)
        self.assertEqual(runs[-1][-1][2], "partial")

    def test_poisoned_header_blocks_with_or_without_interpreter(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "game.log"
            path.write_text("\n".join(self.header).replace("control-false=0", "control-false=1"))
            args = ["reader", "--marker", "INTEL TARGETS", "--logs", tmp]
            for flags in ([], ["--interpret", "landing"]):
                with patch.object(sys, "argv", args + flags), contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(read_harness_log.main(), 2)


if __name__ == "__main__":
    unittest.main()
