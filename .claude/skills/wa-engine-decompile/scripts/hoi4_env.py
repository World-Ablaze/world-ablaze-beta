"""Resolve the machine-specific paths for the decompile scripts, so no path is hard-coded anywhere.

Each value is taken from the first of these that provides it:
  1. an environment variable of the same name;
  2. the user config file ~/.hoi4-ghidra.env (KEY=VALUE lines, # comments) - never in a repo;
  3. auto-detection (HOI4_INSTALL from the Steam library folders; JAVA_HOME from `java` on PATH);
  4. a default under the user's home folder (HOI4_GHIDRA_PROJECTS, HOI4_GHIDRA_WORK).

  python -I hoi4_env.py            human-readable report, with what is missing
  python -I hoi4_env.py --shell    `export KEY='value'` lines for `eval` in the shell wrappers
"""
import json
import os
import re
import shutil
import sys
from pathlib import Path

HOI4_APPID = "394360"
CONFIG = Path.home() / ".hoi4-ghidra.env"
KEYS = ["HOI4_INSTALL", "GHIDRA_HOME", "JAVA_HOME", "HOI4_GHIDRA_PROJECTS", "HOI4_GHIDRA_WORK"]


def read_config():
    vals = {}
    if CONFIG.is_file():
        for line in CONFIG.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                vals[k.strip()] = v.strip().strip('"').strip("'")
    return vals


def steam_roots():
    roots = []
    if sys.platform.startswith("win"):
        try:
            import winreg
            for hive, key in ((winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam"),
                              (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Valve\Steam")):
                try:
                    with winreg.OpenKey(hive, key) as k:
                        for name in ("SteamPath", "InstallPath"):
                            try:
                                roots.append(Path(winreg.QueryValueEx(k, name)[0]))
                            except OSError:
                                pass
                except OSError:
                    pass
        except ImportError:
            pass
    home = Path.home()
    roots += [home / ".steam/steam", home / ".local/share/Steam", home / "Library/Application Support/Steam"]
    return [r for r in roots if r.is_dir()]


def detect_hoi4():
    for root in steam_roots():
        vdf = root / "steamapps" / "libraryfolders.vdf"
        libs = [root]
        if vdf.is_file():
            text = vdf.read_text(encoding="utf-8", errors="replace")
            libs += [Path(p.replace("\\\\", "\\")) for p in re.findall(r'"path"\s+"([^"]+)"', text)]
        for lib in libs:
            if (lib / "steamapps" / f"appmanifest_{HOI4_APPID}.acf").is_file():
                cand = lib / "steamapps" / "common" / "Hearts of Iron IV"
                if cand.is_dir():
                    return str(cand)
    return None


def detect_java():
    java = shutil.which("java")
    return str(Path(java).resolve().parent.parent) if java else None


def resolve():
    cfg = read_config()
    out = {}
    for k in KEYS:
        out[k] = os.environ.get(k) or cfg.get(k)
    out["HOI4_INSTALL"] = out["HOI4_INSTALL"] or detect_hoi4()
    out["JAVA_HOME"] = out["JAVA_HOME"] or detect_java()
    base = Path.home() / "hoi4-ghidra"
    out["HOI4_GHIDRA_PROJECTS"] = out["HOI4_GHIDRA_PROJECTS"] or str(base / "projects")
    out["HOI4_GHIDRA_WORK"] = out["HOI4_GHIDRA_WORK"] or str(base / "work")
    out = {k: (v.replace("\\", "/") if v else v) for k, v in out.items()}
    ver = None
    if out["HOI4_INSTALL"]:
        try:
            with open(Path(out["HOI4_INSTALL"]) / "launcher-settings.json", encoding="utf-8") as f:
                ver = json.load(f).get("rawVersion")
        except OSError:
            pass
    out["HOI4_VERSION"] = ver
    return out


def main():
    vals = resolve()
    if "--shell" in sys.argv:
        for k, v in vals.items():
            if v:
                print(f"export {k}='{v}'")
        return 0
    print(f"config file: {CONFIG} ({'present' if CONFIG.is_file() else 'absent'})")
    for k, v in vals.items():
        print(f"{k:22} {v or 'MISSING'}")
    missing = [k for k in ("HOI4_INSTALL", "GHIDRA_HOME", "JAVA_HOME") if not vals.get(k)]
    if missing:
        print("missing: " + ", ".join(missing) + f" - set them in the environment or in {CONFIG}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
