"""World Ablaze work, engine and optimization references, checks and local pilot."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys

import check_engine_docs
import harness_pilot
import validation_plan
import work_view

ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT / ".claude/skills/wa-engine-decompile"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT).decode("utf-8")


def project_status(env):
    version = env.get("HOI4_VERSION")
    result = dict(version=version, sha256=None, project="NO-INSTALL")
    if not env.get("HOI4_INSTALL"):
        return result
    exe = Path(env["HOI4_INSTALL"]) / "hoi4.exe"
    if not exe.is_file():
        return result
    if not isinstance(version, str) or not re.fullmatch(r"\d+(?:\.\d+)+", version):
        return dict(result, project="INVALID-VERSION")
    with exe.open("rb") as binary:
        result["sha256"] = hashlib.file_digest(binary, "sha256").hexdigest()
    directory = Path(env["HOI4_GHIDRA_PROJECTS"])
    prefix = f"hoi4_{version}"
    stamp = directory / (prefix + ".stamp")
    if not stamp.is_file():
        return dict(result, project="NO-PROJECT")
    fields = stamp.read_text(encoding="utf-8").splitlines()
    for key in ("version", "sha256"):
        values = [s.partition("=")[2] for s in fields if s.startswith(key + "=")]
        if values != [result[key]]:
            return dict(result, project="STALE")
    if not (directory / (prefix + ".gpr")).is_file() or not (directory / (prefix + ".rep")).is_dir():
        return dict(result, project="INCOMPLETE")
    return dict(result, project="MATCH")


def engine_status(env, campaign_version=None):
    status = project_status(env)
    status["campaign_version"] = campaign_version
    status["documents"] = {}
    if status["project"] not in ("NO-INSTALL", "INVALID-VERSION"):
        report, _ = check_engine_docs.run(strict=True, install=Path(env["HOI4_INSTALL"]))
        for row in report.rows:
            if row["level"] != "INFO":
                path = row["message"].partition(":")[0]
                status["documents"].setdefault(path, []).append(row["code"])
    status["compatible"] = status["project"] == "MATCH" and (
        campaign_version is None or campaign_version == status["version"])
    return status


def optimize(term):
    directory = ROOT / "documentation/optimization"
    guide = ROOT / ".claude/skills/wa-optimization/SKILL.md"
    sources = [guide, *(directory / name for name in ("triggers.md", "defines.md", "engine.md"))]
    table = directory / "all-defines.tsv"
    version = re.search(r"HOI4 [0-9.]+", (directory / "defines.md").read_text(encoding="utf-8"))
    if not version:
        raise ValueError("Missing optimization snapshot version")
    print(version.group(), "snapshot. Check with python tools/gen/gen_optimization_reference.py --check")
    if not term:
        for path in [*sources, table]:
            print(path.relative_to(ROOT).as_posix())
        print("Search example: python tools/wa.py optimize target_trigger")
        return 0
    needle = re.sub(r"^ndefines(?:_graphics|_careerprofile)?\.", "", term.strip().casefold())
    if not needle:
        raise ValueError("Enter a trigger or setting name.")
    found = False
    for path in [*sources, table]:
        lines = path.read_text(encoding="utf-8").splitlines()
        for n, line in enumerate(lines, 1):
            if path == table:
                # Classified entries already have a readable row in defines.md.
                key, default, wa_value, origin, stock, mod, review = line.split("\t")
                if review != "unclassified" or needle not in key.casefold():
                    continue
                line = f"{key}  vanilla {default} ({stock or 'absent'})  WA {wa_value} ({mod or origin})"
            elif needle not in line.casefold() or line.startswith("| Quick search |"):
                continue
            elif path.name == "defines.md" and line.startswith("| `"):
                key, default, wa_value, note, locations = (s.strip() for s in line.strip("|").split("|"))
                line = f"{key}  vanilla {default}  WA {wa_value}  {note}  {locations}"
            print(f"{path.name}:{n}  {line}")
            found = True
    if not found:
        print("No snapshot match. Check the owner and installed documentation.")
    return int(not found)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    performance = commands.add_parser("optimize", help="look up a trigger, setting or performance rule")
    performance.add_argument("term", nargs="?", help="literal text, case insensitive")
    pilot = commands.add_parser("pilot", help="observe ordinary work without changing the tracker")
    action = pilot.add_mutually_exclusive_group()
    action.add_argument("--init", action="store_true", help="capture the initial working copy once")
    action.add_argument("--start", metavar="SLUG", help="begin observing one development session")
    action.add_argument("--finish", metavar="ID", help="finish this session and check for lost evidence")
    pilot.add_argument("--issue", help="specific harness problem observed during this session")
    pilot.add_argument("--campaign", help="new campaign ID scored during this session")
    work = commands.add_parser("work", help="show subjects and outstanding evidence")
    work.add_argument("slug", nargs="?")
    work.add_argument("--queue", choices=("console", "campaign"), help="include all evidence candidates")
    work.add_argument("--at", metavar="REV", help="read a Git snapshot instead of local WORK.md")
    work.add_argument("--today", type=dt.date.fromisoformat, help="override reference date (YYYY-MM-DD)")
    engine = commands.add_parser("engine", help="check the installed binary and local analysis")
    engine.add_argument("--campaign-version", help="also require this campaign's game version")
    check = commands.add_parser("check", help="run applicable mechanical checks")
    check.add_argument("--base", default="HEAD", help="Git revision to compare with the current tree")
    check.add_argument("--all", action="store_true", help="include all registered checks")
    check.add_argument("--plan", action="store_true", help="only show commands")
    for p in (work, engine, pilot):
        p.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.command == "optimize":
        # Windows redirects stdout through the legacy code page by default.
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
        return optimize(args.term)
    if args.command == "pilot":
        if (args.issue or args.campaign) and not args.finish:
            parser.error("--issue and --campaign require --finish ID")
        return harness_pilot.run(ROOT, git("rev-parse", "HEAD").strip(), args)
    if args.command == "check":
        return validation_plan.run(args.base, args.all, args.plan)
    if args.command == "engine":
        env = runpy.run_path(str(ENGINE / "scripts/hoi4_env.py"))["resolve"]()
        result = engine_status(env, args.campaign_version)
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            print(f"Local HOI4 {result['version']}  sha256={result['sha256']}")
            print(f"Ghidra: {result['project']}  compatible={result['compatible']}")
            if args.campaign_version:
                print("Campaign version:", args.campaign_version, "(verify remote binary separately)")
            for path, codes in result["documents"].items():
                print(f"{path}: {', '.join(codes)}")
        return int(not result["compatible"] or bool(result["documents"]))
    today = args.today
    if args.at:
        revision = git("rev-parse", "--verify", "--end-of-options", args.at + "^{commit}").strip()
        text = git("show", f"{revision}:WORK.md")
        today = today or dt.date.fromisoformat(git("show", "-s", "--format=%cs", revision).strip())
    else:
        text = (ROOT / "WORK.md").read_text(encoding="utf-8")
        revision = "working-tree"
    today = today or dt.date.today()
    view = work_view.parse(text, today)
    view.update(revision=revision, today=today.isoformat())
    if args.slug and not any(s["slug"] == args.slug for s in view["subjects"] + view["closed"]):
        parser.error(f"unknown subject {args.slug}")
    if args.queue and args.slug:
        parser.error("select either a subject or a queue")
    if args.json:
        if args.queue:
            view["subjects"] = [s for s in view["subjects"] if s[args.queue] != "unknown"]
        if args.slug:
            for key in ("subjects", "closed"):
                view[key] = [s for s in view[key] if s["slug"] == args.slug]
            view["commands"] = {k: v for k, v in view["commands"].items() if args.slug in v}
        print(json.dumps(view, indent=2))
    else:
        print(revision, today)
        work_view.display(view, args.slug, args.queue)
        if args.slug:
            lines = text.splitlines()
            for subject in view["subjects"]:
                if subject["slug"] == args.slug:
                    for n in sorted(subject["criteria"] + subject["evidence"] + subject["checks"]):
                        line = lines[n - 1]
                        print(f"  {n}  {line[:160]}{'...' if len(line) > 160 else ''}")
    return int(bool(view["problems"]))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
