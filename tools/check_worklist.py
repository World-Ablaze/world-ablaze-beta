#!/usr/bin/env python3
"""
check_worklist.py - keeps the open work honest: WORK.md and the script folders.

Since 2026-08-23 the project tracks SUBJECTS in WORK.md (one subject = one intended
behaviour, slug-named); the per-fix checklist items, the fix registry rules and the
QUEUE.md ledger are retired (documentation/PROCESS_REDESIGN_PROPOSAL.md).
The migration pilot uses the same parser as the read-only work view.

    python tools/check_worklist.py            # report, exit 1 on any ERROR
    python tools/check_worklist.py --scripts-only # independent script checks
    python tools/check_worklist.py --strict   # WARN also fails
    python tools/check_worklist.py --json     # machine-readable
    python tools/check_worklist.py --selftest # prove every rule fires on a fixture

WORK.md
  ERROR  WORK-FORMAT    invalid subject heading, date or duplicate slug.
  ERROR  WIP-LIMIT       more than MAX_OPEN subjects with the OPEN heading state.
                         Pending validation is tracked separately from active work.
  ERROR  UNTESTED-STALE  a subject in SHIPPED-UNTESTED for more than STALE_DAYS days.
                         The rule that would have caught lend-lease: code shipped, the
                         owner never ran the console harness, broken for a week silently.
  WARN   NO-EXIT         a subject without a 'Closed when' line, or a
                         PARKED row without its 4th column - a wish, not a task.

script folders
  ERROR  HARNESS-CONTRACT a common/scripted_effects/WA_TEST_*.txt console harness without
                         the v1 context header (marker, who/scope lines, known-false
                         control, STOP rule - wa-testing SKILL). The detector that caught
                         the Fix 118 call-site artefact, made mechanical; files shipped
                         before 2026-08-20 are grandfathered.
  ERROR  BOM-IN-SCRIPT   a .txt under common/scripted_effects or common/scripted_triggers
                         starting with the UTF-8 BOM (EF BB BF). That parser desyncs on
                         every token after it and the whole file silently fails to load -
                         a re-saved BOM once killed the entire priority-construction
                         system (AGENTS.md rule 16, mechanical).
"""
from __future__ import annotations
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

import work_view

REPO = Path(__file__).resolve().parent.parent
WORK = REPO / "WORK.md"

MAX_OPEN = 4          # WIP limit, owner decision 2026-08-23


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="replace")


class Report:
    def __init__(self):
        self.rows: list[dict] = []

    def add(self, level, code, message):
        self.rows.append({"level": level, "code": code, "message": message})

    def count(self, lvl):
        return sum(1 for r in self.rows if r["level"] == lvl)


# --------------------------------------------------------------------------- WORK.md

def check_work(rep: Report, today: datetime.date | None = None) -> None:
    if not WORK.exists():
        rep.add("WARN", "NO-WORK", "WORK.md absent - no subject list is being kept")
        return
    view = work_view.parse(read(WORK), today)
    for problem in view["problems"]:
        rep.add("ERROR", "WORK-FORMAT", problem)
    live = [s["slug"] for s in view["subjects"] if s["state"] == "OPEN"]
    if len(live) > MAX_OPEN:
        rep.add("ERROR", "WIP-LIMIT",
                f"WORK.md: {len(live)} active subjects, limit is {MAX_OPEN} ({', '.join(live)})")
    for item in view["subjects"]:
        label = f"WORK.md:{item['line']} {item['slug']}"
        if item["stale"]:
            rep.add("ERROR", "UNTESTED-STALE",
                    f"{label} SHIPPED-UNTESTED since {item['date']} - owner console evidence due")
        if not item["criteria"]:
            rep.add("WARN", "NO-EXIT", f"{label} has no 'Closed when' criterion")


# --------------------------------------------------------------- script folders

# Console harnesses shipped before the contract (2026-08-20). A new WA_TEST_*.txt file
# must carry the harness-contract marker and its pieces. Do not add to this list - write
# the header instead.
HARNESS_GRANDFATHER = {
    "WA_TEST_spirits.txt", "WA_TEST_stats.txt", "WA_TEST_railway.txt",
    "WA_TEST_air_actors.txt", "WA_TEST_lend_lease_relief.txt",
    "WA_TEST_scope_isolation_effects.txt",
}


def check_harness_contract(rep: Report) -> None:
    """A measurement instrument must carry its own validity detector (wa-testing, contract v1).

    Fix 118 shipped on a reading from a harness whose call site poisoned every
    country-valued trigger; the context header (who/scope lines + a known-false control +
    the STOP rule) is the detector that caught it.
    """
    root = REPO / "common/scripted_effects"
    if not root.exists():
        return
    marker = "harness-contract: v1"
    for p in sorted(root.glob("WA_TEST_*.txt")):
        body = read(p)
        if marker not in body and p.name in HARNESS_GRANDFATHER:
            continue
        if marker not in body or not has_context_header(body):
            rep.add("ERROR", "HARNESS-CONTRACT",
                    f"{p.name}: missing v1 marker or inline who/scope/STOP logs "
                    "with five variable readings - see wa-testing SKILL")


def has_context_header(body: str) -> bool:
    """Check a primary report, ignoring comments and unrelated helpers."""
    keys = ["always", "I-am-ROOT", "I-am-THIS", "ROOT-scope-usable", "control-false"]
    for effect in re.split(r"(?m)^(?=WA_TEST_\w+\s*=\s*\{)", body):
        if not effect.startswith("WA_TEST_"):
            continue
        logs = re.findall(r'(?m)^[ \t]*log\s*=\s*"([^"\n]*)"', effect)
        for who, scope, stop in zip(logs, logs[1:], logs[2:]):
            if (re.match(r"\s*who\s*:", who) and "[This.GetName]" in who
                    and "[Root.GetName]" in who and re.match(r"\s*scope\s*:", scope)
                    and re.findall(r"([\w-]+)\s*=\s*\[\?[^]]+\]", scope) == keys
                    and "STOP" in stop):
                return True
    return False


def check_bom(rep: Report) -> None:
    """No UTF-8 BOM where the parser is MEASURED to choke on it (AGENTS.md rule 16).

    The scripted_effects / scripted_triggers parser treats EF BB BF as a stray token and
    desyncs on every `=` / `}` after it - the whole file silently fails to load (seen
    2026-08-15 on WA_AI_CONSTRUCTION_PRIORITY_core.txt). The walk is DELIBERATELY narrow:
    213 vanilla-inherited BOMs elsewhere demonstrably run in campaigns. Widen only with a
    measurement showing another folder's parser chokes too.
    """
    for base in ("common/scripted_effects", "common/scripted_triggers"):
        root = REPO / base
        if not root.exists():
            continue
        for p in sorted(root.rglob("*.txt")):
            try:
                head = p.open("rb").read(3)
            except Exception:
                continue
            if head == b"\xef\xbb\xbf":
                rep.add("ERROR", "BOM-IN-SCRIPT",
                        f"{p.relative_to(REPO)}: starts with the UTF-8 BOM - the HOI4 "
                        f"parser will silently drop the whole file. Re-save as plain UTF-8")


def run_checks(rep: Report, today: datetime.date | None = None) -> None:
    check_work(rep, today)
    check_harness_contract(rep)
    check_bom(rep)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--strict", action="store_true", help="WARN also fails")
    ap.add_argument("--scripts-only", action="store_true", help="run only harness and BOM checks")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--selftest", action="store_true",
                    help="prove every rule still fires on a fixture built to break it")
    args = ap.parse_args()

    if args.selftest:
        import check_worklist_selftest
        return check_worklist_selftest.run(verbose=True)

    rep = Report()
    if args.scripts_only:
        check_harness_contract(rep)
        check_bom(rep)
    else:
        run_checks(rep)

    code = 1 if (rep.count("ERROR") or (args.strict and rep.count("WARN"))) else 0

    if args.json:
        print(json.dumps({"rows": rep.rows, "exit": code}, indent=2, ensure_ascii=False))
        return code

    order = {"ERROR": 0, "WARN": 1, "INFO": 2}
    for r in sorted(rep.rows, key=lambda r: (order[r["level"]], r["code"], r["message"])):
        print(f'{r["level"]:5s} {r["code"]:13s} {r["message"]}')
    print(f'\n{rep.count("ERROR")} ERROR, {rep.count("WARN")} WARN, {rep.count("INFO")} INFO')
    return code


if __name__ == "__main__":
    sys.exit(main())
