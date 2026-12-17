"""Local observations from ordinary sessions. Never update WORK or award a pass."""
from __future__ import annotations

import datetime as dt
import json
import re
import uuid
from collections import Counter
from itertools import combinations
from pathlib import Path

import work_view

CHECKLIST = ".claude/skills/wa-campaign-checklist/references/checklist.md"
CACHE = ".cache/harness-pilot"
FUNDAMENTALS = {"F2", "F5", "F6", "F8", "F9"}


def snapshot(root: Path, revision: str) -> dict:
    work = (root / "WORK.md").read_text(encoding="utf-8")
    checklist = (root / CHECKLIST).read_text(encoding="utf-8")
    registry = re.search(r"^## Campaign registry\b.*?(?=^## |\Z)", checklist, re.M | re.S)
    if not registry:
        raise ValueError("Missing campaign registry")
    campaigns = re.findall(r"^\|\s*\x60([0-9a-f]{8})\x60\s*\|", registry[0], re.M)
    if not campaigns:
        raise ValueError("No recognised campaign IDs in the registry")
    return dict(time=dt.datetime.now(dt.timezone.utc).isoformat(), revision=revision,
                work=work, checklist=checklist, campaigns=campaigns)


def scoring_rows(checklist: str, campaign: str) -> set[str]:
    """Presence only. Individual outcomes, build identity and coverage need human review."""
    seen = set()
    section = None
    for line in checklist.splitlines():
        if line.startswith(("## ", "### ")):
            m = re.match(r"### (F\d+)\.", line)
            section = m[1] if m else None
        elif section and re.match(r"\s*- \d{4}-\d\d-\d\d\b", line) and campaign in line:
            seen.add(section)
    return seen


def subjects(text: str) -> dict:
    """Compare contents by slug. Moving intact sections and adding lines are safe."""
    view = work_view.parse(text)
    if view["problems"]:
        raise ValueError("; ".join(view["problems"]))
    lines = text.splitlines()
    result = {}
    for item in view["subjects"]:
        body = []
        for i in range(item["line"], len(lines)):
            line = lines[i]
            if line.startswith(("### ", "## ")):
                break
            if line.strip():
                body.append(line.strip())
        result[item["slug"]] = (item, Counter(body))
    for row in view["closed"]:
        result.setdefault(row["slug"], (dict(state="CLOSED"), Counter([lines[row["line"] - 1]])))
    return result


def compare(before: dict, after: dict) -> list[str]:
    """Report differences for human review, including edits in a parallel session."""
    old, new = subjects(before["work"]), subjects(after["work"])
    reviews = []
    for slug, (item, lines) in old.items():
        if slug not in new:
            reviews.append(f"{slug}: missing subject or pruned closure")
            continue
        current, body = new[slug]
        removed = sum((lines - body).values())
        if removed:
            reviews.append(f"{slug}: {removed} original lines changed or removed")
        if item["state"] == "SHIPPED-UNTESTED" and (
                current["state"] != item["state"] or current["date"] != item["date"]):
            reviews.append(f"{slug}: verify owner evidence or outstanding obligation and original date")
        if current["state"] != item["state"] and current["state"] in {"TESTED", "CAMPAIGN-OK", "CLOSED"}:
            reviews.append(f"{slug}: verify transition to {current['state']} against the tested build")
    for campaign in before["campaigns"]:
        if campaign not in after["campaigns"]:
            reviews.append(f"{campaign}: missing campaign registry row")
        else:
            old_rows = scoring_rows(before["checklist"], campaign)
            lost = old_rows - scoring_rows(after["checklist"], campaign)
            if lost:
                reviews.append(f"{campaign}: missing checks {', '.join(sorted(lost))}")
    return reviews


def save(path: Path, data: dict):
    # Exclusive creation keeps concurrent sessions from overwriting one another.
    with path.open("x", encoding="utf-8") as output:
        json.dump(data, output, ensure_ascii=False)


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def progress(cache: Path, current: dict) -> dict:
    baseline = load(cache / "baseline.json")
    sessions, pending = [], []
    for path in sorted(cache.glob("*.start.json")):
        key = path.name.split(".")[0]
        record = load(path)
        end = cache / f"{key}.end.json"
        info = dict(id=key, subject=record["subject"], start=record["time"])
        if end.exists():
            sessions.append({**info, **load(end)})
        else:
            pending.append(info)
    overlap = [[a["id"], b["id"]] for a, b in combinations(sessions, 2)
               if a["subject"] != b["subject"] and
               max(a["start"], b["start"]) < min(a["end"], b["end"])]
    return dict(start=baseline["time"], revision=baseline["revision"],
                reviews=compare(baseline, current), completed=sessions, pending=pending,
                overlaps=overlap, new_campaigns=sorted(set(current["campaigns"]) - set(baseline["campaigns"])))


def run(root, revision, args):
    cache = root / CACHE
    current = snapshot(root, revision)
    if args.init:
        subjects(current["work"])
        cache.mkdir(parents=True, exist_ok=True)
        save(cache / "baseline.json", current)
    if not (cache / "baseline.json").is_file():
        raise ValueError("No local pilot baseline. Initialise once with python tools/wa.py pilot --init")
    if args.start:
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.start):
            raise ValueError("Use a subject slug")
        subjects(current["work"])
        key = uuid.uuid4().hex[:12]
        save(cache / f"{key}.start.json", dict(current, subject=args.start))
        if args.json:
            print(json.dumps(dict(id=key, subject=args.start)))
        else:
            print(f"Session {args.start} started. Finish with python tools/wa.py pilot --finish {key}")
        return 0
    if args.finish:
        if not re.fullmatch(r"[a-f0-9]{12}", args.finish):
            raise ValueError("Invalid local session id")
        start = load(cache / f"{args.finish}.start.json")
        if args.campaign and args.campaign not in set(current["campaigns"]) - set(start["campaigns"]):
            raise ValueError("Campaign must be newly registered during this session")
        if args.campaign:
            missing = FUNDAMENTALS - scoring_rows(current["checklist"], args.campaign)
            if missing:
                raise ValueError(f"Missing campaign checks: {', '.join(sorted(missing))}")
        save(cache / f"{args.finish}.end.json",
             dict(end=current["time"], revision=revision, reviews=compare(start, current),
                  issue=args.issue, campaign=args.campaign))
    report = progress(cache, current)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Pilot since {report['start']} at {report['revision'][:10]} (local changes included)")
        print(f"Completed sessions: {len(report['completed'])} (target 5-10). "
              f"Overlapping pairs: {len(report['overlaps'])}.")
        for record in report["pending"]:
            print("In progress:", record["id"], record["subject"])
        for record in report["completed"]:
            print(record["id"], record["subject"], record["issue"] or "", record["campaign"] or "")
            for note in record["reviews"]:
                print("  Session review:", note)
        print("New campaign entries:", ", ".join(report["new_campaigns"]) or "none")
        for note in report["reviews"]:
            print("Baseline review:", note)
        print("Manual review required before migration. Overlap and campaign entries alone prove no result.")
    return 0
