"""Compare installed HOI4 defines with WA. Read-only unless --write. No Lua execution."""
from __future__ import annotations

import argparse
from bisect import bisect_right
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
import re
import runpy
import sys

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "documentation/optimization"
ENV = ROOT / ".claude/skills/wa-engine-decompile/scripts/hoi4_env.py"
# Keep the whole comparison. This shortlist describes workload levers, not measured gains.
# The description applies to each named key. Include both timing and work per pass.
GROUPS = {
    "Script and simulation": {
        "Country and state event scan, days per slot [E]": "NCountry.EVENT_PROCESS_OFFSET",
        "Safety limits on effect loops and localisation recursion": "NGame.MAX_EFFECT_ITERATION NGame.MAX_SCRIPTED_LOC_RECURSION",
        "Trade route recalculation, days. Zero disables periodic work here": "NGame.TRADE_ROUTE_RECALCULATE_FREQUENCY_DAYS",
        "Simulation pacing and multiplayer lag thresholds": "NGame.GAME_SPEED_SECONDS NGame.LAG_DAYS_FOR_LOWER_SPEED NGame.LAG_DAYS_FOR_PAUSE",
        "Retained history or log window": "NGame.COMBAT_LOG_MAX_MONTHS NGame.AIR_LOG_TIMEOUT_HOURS NResistance.GARRISON_LOG_MAX_MONTHS NNavy.NAVAL_COMBAT_RESULT_TIMEOUT_YEARS NNavy.CONVOY_LOSS_HISTORY_TIMEOUT_MONTHS",
        "Division history generation or duplicate search": "NMilitary.GENERATE_AI_DIV_COMMAND_HISTORY_ENTRIES NMilitary.ENTRIES_TO_CHECK_FOR_DUPLICATE NMilitary.GENERATE_AI_DIV_COMMAND_MEDALS NMilitary.MAX_ENTRY_ELISION_COUNT",
        "Distribution batch size": "NCountry.EQUIPMENT_UPGRADE_CHUNK_MAX_SIZE NCountry.REINFORCEMENT_MANPOWER_CHUNK",
        "Front approximation for non-player countries": "NCountry.INTERPOLATED_FRONT_STEPS_SHORT",
        "Predefined range choices referenced by index": "NRailwayGun.RAILWAY_GUN_POSSIBLE_RANGES",
        "Combat tactic swap interval, hours": "NMilitary.TACTIC_SWAP_FREQUENCEY",
        "Carrier battle interval, hours": "NAir.CARRIER_HOURS_DELAY_AFTER_EACH_COMBAT",
        "Minimum request interval, hours": "NDiplomacy.DIPLOMACY_HOURS_BETWEEN_REQUESTS",
        "Request or order interval, days": "NMilitary.REINFORCEMENT_REQUEST_DAYS_FREQUENCY NMilitary.ATTACHED_WINGS_ORDER_UPDATE_DAYS",
        "Search distance or mission extent": "NNavy.NAVAL_HOMEBASE_CALCULATION_DISTANCE_CUTOFF NNavy.MISSION_MAX_REGIONS NSupply.SUPPLY_PATH_MAX_DISTANCE",
        "Minimum patrol reshuffle delay, hours": "NNavy.MIN_HOURS_TO_SHUFFLE_NEWLY_ASSIGNED_PATROLS",
    },
    "AI schedules and search": {
        "Research need weights, days [S]": "NAI.RESEARCH_DAYS_BETWEEN_WEIGHT_UPDATE",
        "Equipment market pass, days": "NAI.EQUIPMENT_MARKET_UPDATE_FREQUENCY_DAYS",
        "Field upgrade and refit consideration interval": "NAI.UPGRADE_DIVISION_RELUCTANCE NAI.REFIT_SHIP_RELUCTANCE",
        "Share of forces considered for changes": "NAI.UPGRADE_PERCENTAGE_OF_FORCES NAI.REFIT_SHIP_PERCENTAGE_OF_FORCES",
        "Retention of failed designs or unused templates, days": "NAI.EQUIPMENT_DESIGN_MAX_FAILED_DAYS NAI.REMOVE_OBSOLETE_TEMPLATE_DAYS",
        "Invasion search distance or coastline per order": "NAI.MAX_DISTANCE_NAVAL_INVASION NAI.INVASION_COASTAL_PROVS_PER_ORDER",
        "Best upgrade or doctrine check, days": "NAI.DAYS_BETWEEN_CHECK_BEST_DOCTRINE NAI.DAYS_BETWEEN_CHECK_BEST_TEMPLATE NAI.DAYS_BETWEEN_CHECK_BEST_EQUIPMENT",
        "Army encirclement search, hours": "NAI.HOURS_BETWEEN_ENCIRCLEMENT_DISCOVERY",
        "Air priority refresh, days [A]": "NAI.DAYS_BETWEEN_AIR_PRIORITIES_UPDATE",
        "Regions considered or wings released per update": "NAI.MAX_AIR_REGIONS_TO_CARE_ABOUT NAI.MAX_AIR_WINGS_RELEASED_PER_UPDATE",
        "Country roles, hours [N]": "NAI.AI_UPDATE_ROLES_FREQUENCY_HOURS",
        "Naval objective generation, days [N]": "NAI.AI_NAVAL_GOALS_UPDATE_FREQUENCY_DAYS",
        "Convoy recount, hours [N]": "NAI.AI_CONVOY_COUNT_CACHE_REBUILD_INTERVAL_HOURS",
        "Naval objective retargeting, days": "NAI.CONVOY_RAIDING_TARGET_RECALC_DAYS NAI.STRIKE_FORCE_TARGET_RECALC_DAYS NAI.AI_OBJECTIVE_DEFAULT_TARGET_RECALC_DAYS",
        "Supply checks, hours": "NAI.UPDATE_SUPPLY_BOTTLENECKS_FREQUENCY_HOURS NAI.UPDATE_SUPPLY_MOTORIZATION_FREQUENCY_HOURS",
        "Peace recipients considered per conference turn": "NAI.PEACE_AI_EVALUATE_FOR_SUBJECTS NAI.PEACE_AI_EVALUATE_FOR_ALLIES NAI.PEACE_AI_EVALUATE_FOR_NON_ALLIES NAI.PEACE_AI_EVALUATE_OTHER_IF_CORE NAI.PEACE_AI_EVALUATE_OTHER_IF_CLAIM NAI.PEACE_AI_EVALUATE_OTHER_ALWAYS",
        "Force concentration update, days [F]": "NAI.AIFC_UPDATE_FREQUENCY_DAYS",
        "Division replacement check, average days": "NAI.AIFC_UNIT_NUDGE_FREQUENCY_DAYS",
        "Force concentration path search extent": "NAI.AIFC_PATH_MAX_COST",
        "Theatre generation, merge and expansion limits": "NAITheatre.AI_THEATRE_GENERATION_HOME_THEATRE_DEPTH_RESTRICTION NAITheatre.AI_THEATRE_GENERATION_BORDER_SIZE_RESTRICTION NAITheatre.AI_THEATRE_GENERATION_DEPTH_TO_START_CONSIDERING_BORDERSTATES NAITheatre.AI_THEATRE_GENERATION_MINIMUM_STATE_COUNT NAITheatre.AI_THEATRE_GENERATION_MAX_DISTANCE_TO_MERGE NAITheatre.AI_THEATRE_GENERATION_MAX_DISTANCE_TO_FILL NAITheatre.AI_THEATRE_STATE_UPDATE_MAX_STATE_COUNT_TO_EXPAND NAITheatre.AI_THEATRE_BREAKDOWN_MAX_DISTANCE_TO_MERGE NAITheatre.AI_THEATRE_BREAKDOWN_MIN_STATE_COUNT",
        "Supply node search depth": "NAITheatre.AI_THEATRE_SEARCH_SUPPLY_NODE_MAX_DEPTH",
        "Raid creation attempts, days": "NAI.RAIDS_CREATE_FREQUENCY_DAYS",
        "Hourly raid budgets, separate scans [R]": "NRaids.MAX_STATE_TARGETS_TO_EVALUATE_PER_HOUR NRaids.MAX_DETECTED_TARGETS_PER_HOUR",
    },
    "Display, loading and memory": {
        "Raid icon refresh budget per frame [R]": "NRaids.MAX_TARGETS_TO_UPDATE_PER_FRAME",
        "Raid UI pool reservation": "NRaids.RAID_TARGET_ITEM_POOL_SIZE NRaids.RAID_TYPE_ICON_ITEM_POOL_SIZE",
        "Meshes loaded per frame or texture count": "NGraphics.MAX_MESHES_LOADED_PER_FRAME NGraphics.MAX_NUMBER_OF_TEXTURES",
        "Flag texture dimensions or allocation": "NGraphics.COUNTRY_FLAG_TEX_MAX_SIZE NGraphics.COUNTRY_FLAG_MEDIUM_TEX_MAX_SIZE NGraphics.COUNTRY_FLAG_SMALL_TEX_MAX_SIZE NGraphics.COUNTRY_FLAG_STRIPE_TEX_MAX_WIDTH NGraphics.COUNTRY_FLAG_STRIPE_TEX_MAX_HEIGHT NGraphics.COUNTRY_FLAG_LARGE_STRIPE_MAX_WIDTH NGraphics.COUNTRY_FLAG_LARGE_STRIPE_MAX_HEIGHT",
        "Raid arrow rendering work": "NGraphics.RAID_ARROW_NAVAL_SUBDIVISIONS NGraphics.RAID_ARROW_LAND_SUBDIVISIONS",
        "Alert tooltip length": "NInterface.MAX_DECISIONS_IN_DECISION_ALERT_TOOLTIP",
        "Flight path sampling": "NAirGfx.AIRPLANES_CURVE_POINT_DENSITY",
        "Air entities displayed per region, divisors": "NAirGfx.BOMBERS_DIVISION_FACTOR NAirGfx.MISSILES_DIVISION_FACTOR NAirGfx.FIGHTERS_DIVISION_FACTOR NAirGfx.SCOUT_PLANE_DIVISION_FACTOR",
        "Icon grouping and visibility cutoffs": "NGraphics.MAP_ICONS_STATE_GROUP_CAM_DISTANCE NGraphics.VICTORY_POINT_MAP_ICON_TEXT_CUTOFF NGraphics.VICTORY_POINT_MAP_ICON_TEXT_CUTOFF_MIN NGraphics.VICTORY_POINT_MAP_ICON_TEXT_CUTOFF_MAX NGraphics.VICTORY_POINT_MAP_ICON_DOT_CUTOFF_MIN NGraphics.VICTORY_POINT_MAP_ICON_DOT_CUTOFF_MAX",
        "Visible range": "NGraphics.PROVINCE_NAME_DRAW_DISTANCE NGraphics.DIRECTION_POINTER_DRAW_DISTANCE NGraphics.RAID_MAP_ICON_DRAW_DISTANCE_MIN NGraphics.RAID_MAP_ICON_DRAW_DISTANCE_MAX NGraphics.RAID_MAP_ICON_MAX_DRAW_DISTANCE_IN_RAID_MAP_MODE NGraphics.NAVAL_DOMINANCE_ICON_MAX_DRAW_DISTANCE",
        "Front drawing intersection checks": "NGraphics.ROOT_FRONT_MAX_INTERSECTION_TESTS_FRONT NGraphics.ROOT_FRONT_MAX_INTERSECTION_TESTS_ORDER",
        "Border rebuild threshold, range or repaint frequency": "NGraphics.GRADIENT_BORDERS_FIELD_COUNTRY_REFRESH NGraphics.GRADIENT_BORDERS_OPTIMIZATION_RANGE NGraphics.GRADIENT_BORDERS_REFRESH_FREQ",
        "Map icons grouped per frame": "NGraphics.MAPICON_GROUP_PASSES",
        "Name list display limit": "NGraphics.DIVISION_NAMES_GROUP_MAX_TOOLTIP_ENTRIES NGraphics.NAMES_GROUP_MAX_NAME_LIST_ENTRIES",
        "Debug warning threshold in microseconds, diagnostic only": "NInterface.SLOW_INTERFACE_THRESHOLD",
    },
}

# Keep strings intact when stripping comments. Reject unfamiliar layouts instead of
# silently treating skipped overrides as inheritance.
TOKENS = re.compile(r"""(?:"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|--\[\[.*?\]\]|--[^\n]*)""", re.S)
HINT = re.compile(r"\b(?:cpu|performance|stutter\w*|optimi[sz]ation\w*|per frame|how often|bloat|slower to render)\b", re.I)
SCHEDULE = re.compile(r"FREQUEN|_RECALC_DAYS|DAYS_BETWEEN_|HOURS_BETWEEN_|_PER_FRAME|_CACHE_REBUILD|AIFC_PATH_COST_")
NON_SCHEDULE = {"NAir.ACCIDENT_CHANCE_BALANCE_MULT", "NFrontend.NEW_BACKGROUND_DURATION"}
ASSIGN = re.compile(r"([\w.]+)\s*=\s*(.+)")
ROOTS = {"NDefines", "NDefines_Graphics", "NDefines_CareerProfile"}


@dataclass(frozen=True)
class Entry:
    value: str
    location: str
    hint: bool = False


def parse(path: Path):
    raw = path.read_text(encoding="utf-8-sig")
    hints = set()
    offsets = [0]
    for line in raw.splitlines(keepends=True):
        offsets.append(offsets[-1] + len(line))

    def strip(match):
        token = match.group()
        if not token.startswith("--"):
            return token
        if HINT.search(token) and not re.match(r"--\s*NDefines\w*\.", token):
            hints.add(bisect_right(offsets, match.start()))
        return "\n" * token.count("\n")

    text = TOKENS.sub(strip, raw)
    source = iter(enumerate(text.splitlines(), 1))
    stack = []
    entries = []
    for n, line in source:
        line = line.strip().rstrip(";,").strip()
        if not line:
            continue
        loc = f"{path.name}:{n}"
        if line == "}" and stack:
            stack.pop()
            continue
        if not stack and re.fullmatch(r"for k,v in pairs\(\s*NDefines_\w+\s*\) do NDefines\[k\] = v end", line):
            continue
        match = ASSIGN.fullmatch(line)
        if not match:
            raise ValueError(f"Unknown Lua at {loc}")
        name, value = match.groups()
        if value == "{" and (not stack and name in ROOTS or len(stack) == 1 and name.startswith("N")):
            stack.append(name)
            continue
        parts = stack + name.split(".")
        if len(parts) != 3 or parts[0] not in ROOTS:
            raise ValueError(f"Unknown key at {loc}")
        key = ".".join(parts[1:])
        # An extra anonymous numeric field follows a named field in vanilla.
        # In a table "key = 0,4," assigns 0 to key and 4 to a numeric index.
        if stack and re.fullmatch(r"-?\d+,-?\d+", value):
            value = value.split(",")[0]
        if value.startswith("{"):
            while value.count("{") > value.count("}"):
                _, part = next(source, (None, None))
                if part is None:
                    raise ValueError(f"Unclosed array at {loc}")
                if part.strip():
                    value += " " + part.strip()
            value = value.rstrip(";,").strip()
            if not value.endswith("}") or value.count("{") != value.count("}"):
                raise ValueError(f"Unknown table at {loc}")
        elif not re.fullmatch(r"""(?:true|false|"[^"]*"|'[^']*'|[-+.\d]+(?:\s*\*\s*[-+.\d]+)*)""", value):
            raise ValueError(f"Unknown scalar at {loc}")
        # Also catch indented continuation comments like RAILWAY_GUN_POSSIBLE_RANGES.
        next_line = n + 1
        while next_line < len(offsets) and raw[offsets[next_line-1]:offsets[next_line]].lstrip().startswith("--"):
            next_line += 1
        entries.append((key, Entry(value.replace("\t", " "), loc, any(i in hints for i in range(n, next_line)))))
    if stack or not entries:
        raise ValueError(f"Incomplete defines file {path.name}")
    return entries


def collect(directory: Path):
    result = defaultdict(list)
    for path in sorted(directory.glob("*.lua")):
        for key, entry in parse(path):
            result[key].append(entry)
    if not result:
        raise ValueError(f"No Lua definitions in {directory}")
    return result


def render(vanilla, mod, version):
    names = sorted(vanilla.keys() | mod.keys())
    groups = {title: {key: note for note, keys in rows.items() for key in keys.split()}
              for title, rows in GROUPS.items()}
    for key in names:
        if key.startswith("NAI.AIFC_PATH_COST_"):
            groups.setdefault("AI schedules and search", {})[key] = (
                "Path costs change reach under the same search budget"
            )
    notes = {key: note for group in groups.values() for key, note in group.items()}
    missing = notes.keys() - set(names)
    if missing:
        raise ValueError("Review removed keys: " + ", ".join(sorted(missing)))
    pending = {}
    rows = {}
    tsv = ["key\tvanilla\tWA\tresolution\tvanilla_sources\tWA_sources\treview"]
    for key in names:
        v, w = vanilla.get(key, []), mod.get(key, [])
        if key not in notes and key not in NON_SCHEDULE and (any(e.hint for e in v + w) or SCHEDULE.search(key)):
            pending[key] = "Review new comment or schedule"
        origin = "WA-only" if not v else "override" if w else "inherited"
        default = v[-1].value if v else "absent"
        effective = (w or v)[-1].value
        vsrc = ", ".join(e.location for e in v)
        wsrc = ", ".join(e.location for e in w)
        tag = notes.get(key, pending.get(key, "unclassified"))
        tsv.append("\t".join((key, default, effective, origin, vsrc, wsrc, tag)))
        loc = f"{vsrc or 'absent'} / {wsrc or 'inherit'}"
        rows[key] = f"| `{key}` | {default} | {effective} | {tag} | {loc} |"
    if pending:
        groups["Review after update"] = pending
    md = [
        "# Performance settings", "",
        f"**MEASURED** HOI4 {version} and WA assignments in each tree’s `common/defines/`. "
        "Each row gives the install source followed by the mod source. Values retain Lua expressions.", "",
        f"**DERIVED** {len(notes) + len(pending)} settings selected for review out of {len(names)} distinct keys. "
        f"[All keys and source lines](all-defines.tsv) include {len(mod)} WA assignments by unique key. "
        "A missing override inherits the installed value. Later assignments in one layer win. "
        "WA-only means no matching installed declaration. Verify engine support before relying on one.", "",
        "**DERIVED** Selection covers explicit performance comments, timing, search limits, batch sizes, "
        "retention, rendering and diagnostic controls. Read the workload column as a review guide. "
        "No row measures a speedup. See [engine evidence](engine.md) for the bracketed references "
        "and [trigger timing](triggers.md) for what each schedule governs.", "",
        "Regenerate with `python tools/gen/gen_optimization_reference.py --write` after reviewing the dry run. "
        "Edit the generator for selection changes.", "",
    ]
    for title, keys in groups.items():
        md.extend([f"## {title}", "", "| Key | Vanilla | WA | Workload | Install / WA |",
                   "|---|---|---|---|---|", *(rows[key] for key in keys), ""])
    return {"defines.md": "\n".join(md), "all-defines.tsv": "\n".join(tsv) + "\n"}, pending


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = cli.parse_args()
    env = runpy.run_path(str(ENV))["resolve"]()
    if not env.get("HOI4_INSTALL") or not env.get("HOI4_VERSION"):
        cli.error("Matching game install required. Set HOI4_INSTALL.")
    install = Path(env["HOI4_INSTALL"])
    if re.search(r'(?m)^\s*replace_path\s*=\s*"common(?:/defines)?"', (ROOT / "descriptor.mod").read_text()):
        cli.error("Revisit inheritance after replace_path change.")
    stock, wa = (base / "common/defines" for base in (install, ROOT))
    if {p.name for p in stock.glob("*.lua")} & {p.name for p in wa.glob("*.lua")}:
        cli.error("Review same-name Lua shadowing before comparing.")
    vanilla, mod = collect(stock), collect(wa)
    outputs, pending = render(vanilla, mod, env["HOI4_VERSION"])
    print(f"HOI4 {env['HOI4_VERSION']}: {len(vanilla)} vanilla keys, {len(mod)} WA keys, "
          f"{len(vanilla.keys() | mod.keys())} distinct.")
    for name, values in (("vanilla", vanilla), ("WA", mod)):
        for key, entries in values.items():
            if len(entries) > 1:
                print(f"{name} repeated {key}: " + ", ".join(e.location for e in entries))
    for key in pending:
        print("REVIEW", key)
    drift = False
    for name, content in outputs.items():
        path = DOCS / name
        prior = path.read_text(encoding="utf-8") if path.exists() else ""
        if content != prior:
            drift = True
            if args.write:
                DOCS.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8", newline="\n")
            print("WROTE" if args.write else "DIFF", name, len(prior.splitlines()), "->", len(content.splitlines()))
            if not args.write:
                old = set(prior.splitlines())
                for row in [line for line in content.splitlines() if line not in old][:5]:
                    print("+", row[:180])
        else:
            print("OK", name)
    return int(args.check and (drift or bool(pending)))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
