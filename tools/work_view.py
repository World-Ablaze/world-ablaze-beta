"""Read the legacy work ledger. Never infer a pass, closure, or date from prose."""
from __future__ import annotations

import datetime as dt
import re
from collections import Counter, defaultdict

STALE_DAYS = 3        # SHIPPED-UNTESTED older than this is an ERROR
# Some early subjects annotate the date, e.g. (2026-08-27, reopened).
HEADING = re.compile(r"^### ([a-z0-9-]+)\s+[—-]+\s+([A-Z-]+)\s*\((\d{4}-\d{2}-\d{2})(?:,[^)]*)?\)")

EXIT = re.compile(r"^-\s+(?:Verification\s*/\s*)?Closed when\b\s*:?\s*", re.I)
CHECK = re.compile(r"^-\s+(?:Console verification|Verification|Campaign probe)\b", re.I)
EVENT = re.compile(r"\bevent\s+(wa_\w+\.\d+)(?:[ \t]+([A-Z]{3}\b|<TAG>))?")
CONSOLE = re.compile(
    r"SHIPPED-UNTESTED|(?<!no )(?<!no longer )(?:console|harness)(?: run)? (?:still )?owed|"
    r"(?:pending|awaiting) (?:an )?(?:owner[- ]run )?(?:console|game (?:test|check))", re.I)
CAMPAIGN = re.compile(
    r"pending (?:next |console and )?(?:fresh )?campaign|campaign (?:check |verification )?(?:still )?owed|"
    r"not yet campaign-checked", re.I)
RESULT = re.compile(r"^-\s+(?:Campaign\s+\x60|Owner run \d|Harness run \d)", re.I)


def fields(lines):
    """Keep indented continuation lines with their bullet, including multi-line criteria."""
    i = 0
    while i < len(lines):
        n, first = lines[i]
        i += 1
        if not first.startswith("- "):
            continue
        chunk = [first]
        while i < len(lines) and lines[i][1].startswith((" ", "\t")):
            chunk.append(lines[i][1].strip())
            i += 1
        yield n, " ".join(chunk)


def entry(slug, state, date, section, line, lines, today):
    stale = False
    if state == "SHIPPED-UNTESTED":
        stale = (today - dt.date.fromisoformat(date)).days > STALE_DAYS
    item = dict(slug=slug, state=state, date=date, section=section, line=line,
                stale=stale, criteria=[], checks=[], evidence=[], commands=[],
                console="due" if state == "SHIPPED-UNTESTED" else "unknown",
                campaign="unknown", signals=[])
    for n, body in fields(lines):
        if EXIT.match(body):
            if EXIT.sub("", body).strip():
                item["criteria"].append(n)
        if CHECK.match(body):
            item["checks"].append(n)
        if RESULT.match(body):
            item["evidence"].append(n)
            # A recorded result can concern a different build or only one criterion.
            kind = "campaign" if body.lower().startswith("- campaign") else "console"
            if item[kind] == "unknown":
                item[kind] = "review"
        if CHECK.match(body) or EXIT.match(body) or body.startswith("- Owner follow-up"):
            if re.search(r"\b(?:campaign|savegame\.py)\b|\(save\)", body, re.I):
                item["campaign"] = "review"
            for event, tag in EVENT.findall(body):
                command = f"event {event} {tag}".rstrip()
                if command not in item["commands"]:
                    item["commands"].append(command)
        for key, pattern in (("console", CONSOLE), ("campaign", CAMPAIGN)):
            if pattern.search(body.replace("*", "")):
                item["signals"].append(dict(kind=key, line=n))
                if item[key] != "due":
                    item[key] = "review"
    if item["commands"] and item["console"] == "unknown":
        item["console"] = "review"
    return item


def parse(text, today=None):
    today = today or dt.date.today()
    subjects, closed, problems = [], [], []
    section = None
    current = None
    body = []

    def finish():
        if current:
            subjects.append(entry(*current, body, today))

    for n, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            finish()
            current, body = None, []
            section = line[3:].split(" ", 1)[0]
            continue
        if section == "CLOSED" and line.startswith("|"):
            cells = line.strip("|").split("|", 2)
            if len(cells) == 3 and re.fullmatch(r"\d{4}-\d\d-\d\d", cells[0].strip()):
                closed.append(dict(date=cells[0].strip(), slug=cells[1].strip(" \x60"), line=n))
            elif not re.match(r"^\|\s*(?:Date\b|[-:])", line):
                problems.append(f"WORK.md:{n} unrecognised closure")
        if section not in ("OPEN", "PARKED"):
            if line.startswith("### "):
                problems.append(f"WORK.md:{n} subject outside OPEN/PARKED")
            continue
        if line.startswith("### "):
            finish()
            current, body = None, []
            m = HEADING.match(line)
            if not m:
                problems.append(f"WORK.md:{n} unrecognised subject heading")
                continue
            slug, state, date = m.groups()
            try:
                dt.date.fromisoformat(date)
            except ValueError:
                problems.append(f"WORK.md:{n} invalid date")
                date = None
            if state not in {"OPEN", "TESTED", "SHIPPED-UNTESTED", "CAMPAIGN-OK", "PARKED"}:
                problems.append(f"WORK.md:{n} unrecognised state {state}")
            if date:
                current = (slug, state, date, section, n)
        elif current:
            body.append((n, line))
        elif section == "PARKED" and line.startswith("|") and not re.match(r"^\|\s*(?:Subject\b|[-:])", line):
            cells = [c.strip() for c in line.strip("|").split("|", 3)]
            if len(cells) != 4:
                problems.append(f"WORK.md:{n} malformed parked row")
                continue
            legacy = [(n, "- State: " + cells[1]), (n, "- Closed when: " + cells[3])]
            subjects.append(entry(cells[0].strip("\x60"), "PARKED", None, section, n, legacy, today))
    finish()
    for slug, count in Counter(s["slug"] for s in subjects).items():
        if count > 1:
            problems.append(f"duplicate subject {slug}")
    if not subjects and not closed:
        problems.append("no recognisable subjects or closures")
    groups = defaultdict(list)
    for s in subjects:
        for cmd in s["commands"]:
            groups[cmd].append(s["slug"])
    return dict(counts=dict(Counter(s["state"] for s in subjects)), subjects=subjects,
                closed=closed, problems=problems, commands=dict(sorted(groups.items())))


def display(view, slug=None, queue=None):
    subjects = view["subjects"]
    fields = "  ".join(f"{key}={value}" for key, value in sorted(view["counts"].items()))
    print(f"WORK.md   {len(subjects)} subjects   {len(view['closed'])} closed rows   {fields}")
    print("Read-only. Review = check the source and build. No verdict is inferred.")
    if slug:
        subjects = [s for s in subjects if s["slug"] == slug]
    if queue:
        subjects = [s for s in subjects if s[queue] != "unknown"]
        for s in subjects:
            print(f"{s[queue]:7} {s['slug']}  WORK.md:{s['line']}  {s['state']}")
    for title, select in (
        ("Open", lambda s: s["state"] == "OPEN"),
        ("Console due", lambda s: s["console"] == "due"),
        ("Review parked or conflicting console requests", lambda s: s["console"] == "review"
         and any(x["kind"] == "console" for x in s["signals"])),
        ("Review campaign requests", lambda s: s["state"] == "TESTED" or
         any(x["kind"] == "campaign" for x in s["signals"])),
        ("Missing criterion", lambda s: not s["criteria"]),
    ):
        rows = [s for s in subjects if select(s)]
        if rows and not queue and not slug:
            print(f"\n{title} ({len(rows)})")
            if len(rows) > 10 and title.startswith("Review parked"):
                print("  See --queue console for individual candidates and source lines.")
                continue
            for s in rows:
                marks = " overdue" if s["stale"] else ""
                print(f"  {s['slug']}  WORK.md:{s['line']}  {s['state']}{marks}")
    if slug:
        for s in subjects:
            print(f"\n{slug}  WORK.md:{s['line']}  {s['state']}  {s['date'] or '-'}")
            for key in ("console", "campaign", "criteria", "checks", "evidence", "commands"):
                print(f"  {key}: {s[key]}")
            for signal in s["signals"]:
                print(f"  {signal['kind']} candidate: WORK.md:{signal['line']}")
        for row in view["closed"]:
            if row["slug"] == slug:
                print(f"{slug}  CLOSED  WORK.md:{row['line']}")
    elif not queue:
        for command, owners in view["commands"].items():
            if len(owners) > 1:
                print(f"Shared recipe (verify conditions): {command} -> {', '.join(owners)}")
    for problem in view["problems"]:
        print("ERROR", problem)
