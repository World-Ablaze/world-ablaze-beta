"""Conservative routing for mechanical checks. Unknown dependencies get the full set."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMMANDS = {
    "references": ["tools/check_skill_refs.py"],
    "reference-tests": ["tools/check_skill_refs.py", "--selftest"],
    "ledger-tests": ["tools/check_worklist.py", "--selftest"],
    "harness-tests": ["-m", "unittest", "tools.tests.test_harness"],
    "optimization-tests": ["-m", "unittest", "tools.tests.test_optimization"],
    "home-defense-tests": ["-m", "unittest", "tools.tests.test_naval_home_defense"],
    "ledger": ["tools/check_worklist.py"],
    "engine-docs": ["tools/check_engine_docs.py"],
    "constants": ["tools/check_constants.py"],
    "layers": ["tools/check_ai_layers.py"],
    "layer-tests": ["tools/check_ai_layers.py", "--selftest"],
    "equipment": ["tools/check_ai_equipment_names.py"],
    **{key: [f"tools/gen/gen_{key}.py", "--check"] for key in (
        "techtree_membership", "techtree_gates", "air_tech_gates", "ai_armor_templates",
        "grade_pairs", "naval_sea_control", "naval_home_defense", "ai_landing_support", "sov_hub_defense",
        "ai_research_allow_gates", "research_bonus_tracking")},
    "templates": ["tools/check_templates.py"],
}
HARNESS = {"tools/wa.py", "tools/work_view.py", "tools/harness_pilot.py", "tools/check_worklist.py",
           "tools/check_worklist_selftest.py", "tools/read_harness_log.py",
           "tools/check_engine_docs.py", "tools/check_skill_refs.py",
           "tools/tests/test_harness.py", "tools/validation_plan.py"}


def changed(base):
    def names(*args):
        data = subprocess.check_output(["git", *args], cwd=ROOT)
        return set(data.decode("utf-8").split("\0")) - {""}

    revision = subprocess.check_output(
        ["git", "rev-parse", "--verify", "--end-of-options", base + "^{commit}"], cwd=ROOT
    ).decode().strip()
    # Diff both sides of the index. This includes deletions, former rename paths,
    # staged changes cancelled in the working tree, and untracked files.
    return (names("diff", "--cached", "--no-renames", "--name-only", "-z", revision, "--")
            | names("diff", "--no-renames", "--name-only", "-z", "--")
            | names("ls-files", "--others", "--exclude-standard", "-z"))


def select(paths):
    selected = set()
    for path in paths:
        if path.startswith(("scratchpad/", ".cache/")):
            continue
        if path == "WORK.md" or path.endswith("/references/checklist.md"):
            selected.add("ledger")
            if path.startswith(".claude/"):
                selected.add("references")
        elif path == "tools/check_engine_docs.py" or path.startswith(".claude/skills/wa-engine-decompile/scripts/"):
            selected.update(("references", "engine-docs", "harness-tests"))
        elif (path.startswith(("documentation/optimization/", ".claude/skills/wa-optimization/"))
              or path in {"tools/gen/gen_optimization_reference.py", "tools/tests/test_optimization.py"}):
            selected.update(("references", "optimization-tests"))
        elif path in HARNESS:
            selected.update(("references", "reference-tests", "ledger-tests", "harness-tests"))
            if path in ("tools/wa.py", "tools/validation_plan.py"):
                selected.add("optimization-tests")
            if path in ("tools/check_worklist.py", "tools/work_view.py", "tools/validation_plan.py"):
                selected.add("ledger")
        elif path.endswith(".md") and (path.startswith(("documentation/", ".claude/", "tools/"))
                                       or path in {"AGENTS.md", "README.md", "CLAUDE.md"}):
            selected.add("references")
        else:
            # Script readers cross directory boundaries, especially generated content.
            # Keep full coverage until a narrower dependency rule has paired tests.
            return set(COMMANDS)
    return selected


def run(base, full=False, preview=False):
    selected = set(COMMANDS) if full else select(changed(base))
    if not selected:
        print("No applicable checks.")
    failures = []
    for name, args in COMMANDS.items():
        if name in selected:
            print("+ python", *args, flush=True)
            if not preview:
                code = subprocess.run([sys.executable, "-X", "utf8", *args], cwd=ROOT).returncode
                if code:
                    failures.append(f"{name} ({code})")
    if failures:
        print("Failed:", ", ".join(failures))
    return int(bool(failures))
