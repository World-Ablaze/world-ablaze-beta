"""Check Observer access or run the separately installed official stdio bridge."""
import argparse
import json
import os
import re
import sys
from pathlib import Path
import subprocess
from urllib.parse import urlsplit

import vault


def fetch(host, key, route):
    # Use Windows certificate validation. Never put the bearer in argv.
    curl = Path(os.environ["SystemRoot"]) / "System32" / "curl.exe"
    response = subprocess.run(
        [str(curl), "-q", "--silent", "--show-error", "--max-time", "20",
         "--max-filesize", "8000000", "--header", "@-", "--write-out",
         "\n%{http_code}", "https://" + host + "/api/v1/observer/" + route],
        input=("Authorization: Bearer " + key + "\n").encode("ascii"),
        stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if response.returncode:
        raise SystemExit(f"Connection failed (curl {response.returncode}).")
    body, _, status = response.stdout.rpartition(b"\n")
    print(route.split("?")[0], status.decode("ascii"), file=sys.stderr)
    if status != b"200":
        raise SystemExit("Access check failed. No redirects followed.")
    if route.endswith("/digest"):
        return body.decode("utf-8")
    try:
        result = json.loads(body)
    except ValueError:
        raise SystemExit("Expected Observer JSON.") from None
    if not isinstance(result, dict if route == "current" else (dict, list)):
        raise SystemExit("Unexpected response shape.")
    if isinstance(result, dict) and (result.get("error") or result.get("ok") is False):
        raise SystemExit("API reported a failure.")
    return result


def check(host, key):
    for route in ("current", "games"):
        fetch(host, key, route)
    print("Read access verified.")


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--get", help="Relative read-only metadata or digest route")
    mode.add_argument("--bridge", type=Path, help="Trusted observer_mcp.py path")
    args = parser.parse_args()
    home = Path.home() / ".hoi4-observer"
    origin = home / "origin.txt"
    if not origin.is_file():
        raise SystemExit("Set the trusted HTTPS origin in " + str(origin))
    url = origin.read_text(encoding="utf-8-sig").strip().rstrip("/")
    parts = urlsplit(url)
    if not parts.hostname or url != "https://" + parts.hostname + (
            ":" + str(parts.port) if parts.port else ""):
        raise SystemExit("Use a lowercase HTTPS origin only.")
    key = vault.read()
    if not key:
        raise SystemExit("Credential missing in this Windows session.")
    if args.bridge:
        bridge = args.bridge.resolve(strict=True)
        python = bridge.parent / ".venv-mcp" / "Scripts" / "python.exe"
        if bridge.name != "observer_mcp.py" or not python.is_file():
            raise SystemExit("Check the bridge and its Python environment.")
        env = dict(os.environ, HOI_OBSERVER_URL=url, HOI_OBSERVER_KEY=key)
        raise SystemExit(subprocess.call([str(python), str(bridge)], cwd=bridge.parent, env=env))
    if args.get:
        if not re.fullmatch(
            r"(?:current|games|launch-options|events|games/[A-Za-z0-9_-]+/"
            r"(?:saves|report/(?:status|digest|metrics))|(?:actions|snapshots)/[A-Za-z0-9_-]+)"
            r"(?:[?][A-Za-z0-9_=&%+.-]+)?", args.get
        ):
            raise SystemExit("Unsupported metadata route.")
        data = fetch(parts.netloc, key, args.get)
        text = data if isinstance(data, str) else json.dumps(data)
        sys.stdout.reconfigure(encoding="utf-8")
        print(text.replace(key, "[redacted]"))
        return
    check(parts.netloc, key)


if __name__ == "__main__":
    main()
