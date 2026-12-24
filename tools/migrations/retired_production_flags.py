"""Remove obsolete equipment checks. Preview by default, write only with --apply.

The artillery exporter is external. Run this after importing its *_GENERATED.txt
outputs. Match only the reviewed shapes and leave all other conditions intact.
"""

import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
RETIRED = set("""
amphibious_mechanized_equipment anti_air_equipment anti_tank_equipment artillery_equipment
combat_car_chassis heavy_anti_air_equipment heavy_anti_tank_equipment heavy_artillery_equipment
heavy_infantry heavy_spaa_tank_chassis heavy_tank_artillery_chassis heavy_tank_destroyer_chassis
heavy_tank_support_chassis infantry light_assault_tank_chassis light_spaa_tank_chassis
light_tank_artillery_chassis light_tank_destroyer_chassis mechanized_aa_equipment
mechanized_artillery_equipment mechanized_equipment mechanized_td_equipment medium_assault_tank_chassis
medium_spaa_tank_chassis medium_tank_artillery_chassis medium_tank_destroyer_chassis medium_tank_rocket_chassis
modern_assault_tank_chassis modern_infantry_support_tank_chassis modern_spaa_tank_chassis
modern_tank_artillery_chassis modern_tank_chassis modern_tank_destroyer_chassis motorized_equipment
motorized_rocket_equipment pack_artillery_equipment patrol_plane rocket_artillery_equipment
scout_car_chassis super_heavy_spaa_tank_chassis super_heavy_tank_artillery_chassis
super_heavy_tank_chassis support_equipment train_equipment
""".split())

WRITER = re.compile(rb"\bset_country_flag\s*=\s*(?:\{\s*flag\s*=\s*)?\"?AI_purge_(\w+)_production\b", re.I)
BLOCK = re.compile(
    rb"(?m)^(?P<start>\t\tcan_be_produced = \{\r?\n)"
    rb"(?P<treaties>\t{3}NOT = \{\r?\n\t{4}has_idea = BUL_treaty_of_neuilly_sur_seine\r?\n"
    rb"\t{4}has_idea = HUN_treaty_of_trianon\r?\n\t{3}\}\r?\n)?"
    rb"\t{3}NOT = \{\r?\n\t{4}has_country_flag = AI_purge_(?P<key>\w+)_production\r?\n\t{3}\}\r?\n"
    rb"(?P<end>\t\t\}\r?\n(?:\r?\n)?)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    for folder in ("common", "events", "history"):
        for path in (ROOT / folder).rglob("*.txt"):
            blob = path.read_bytes()
            if b"ai_purge_" in blob.lower():
                for key in WRITER.findall(re.sub(rb"#[^\n]*", b"", blob)):
                    if key.decode().lower() in RETIRED:
                        parser.error(f"Review restored writer {key.decode()} in {path}")

    def remove(match):
        if match["key"].decode() not in RETIRED:
            return match[0]
        if match["treaties"]:
            return match["start"] + match["treaties"] + match["end"]
        return b""

    for path in sorted((ROOT / "common/units/equipment").glob("*.txt")):
        original = path.read_bytes()
        updated = BLOCK.sub(remove, original)
        if updated != original:
            count = original.count(b"AI_purge_") - updated.count(b"AI_purge_")
            print("apply" if args.apply else "preview", path.name, count)
            if args.apply:
                path.write_bytes(updated)


if __name__ == "__main__":
    main()
