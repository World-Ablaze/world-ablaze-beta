"""Local stdio MCP bridge. Configure credentials in the client environment."""
import os
from contextvars import ContextVar
from datetime import datetime, timezone
import json
import secrets
import sys
from pathlib import Path
import re
import tempfile
from urllib.parse import urlsplit

import httpx
from mcp.server.fastmcp import FastMCP, Image

invocation = ContextVar("invocation", default={})


class AuditedMCP(FastMCP):
    async def call_tool(self, name, arguments):
        tool = name if re.fullmatch("[a-z_]{1,40}", name) else "unknown"
        info = {"tool": tool, "call_id": secrets.token_hex(16)}
        token = invocation.set(info)
        outcome = "failed"
        try:
            result = await super().call_tool(name, arguments)
            outcome = "succeeded"
            return result
        finally:
            invocation.reset(token)
            event = dict(info, outcome=outcome, time=datetime.now(timezone.utc).isoformat())
            path = Path(os.environ.get("HOI_OBSERVER_AUDIT", Path.home() / ".hoi4-observer" / "mcp.jsonl"))
            try:
                path.parent.mkdir(exist_ok=True, parents=True)
                with path.open("a", encoding="utf-8") as log:
                    log.write(json.dumps(event) + "\n")
            except OSError:
                print("Observer audit file unavailable", json.dumps(event), file=sys.stderr)


mcp = AuditedMCP("HOI4 Observer")


def identifier(value):
    if not re.fullmatch(r"[A-Za-z0-9_-]{32}", value):
        raise ValueError("Use the ID returned by an observer tool")
    return value


def game(value):
    return "current" if value == "current" else identifier(value)


def client():
    base = os.environ.get("HOI_OBSERVER_URL", "http://127.0.0.1:8080").rstrip("/")
    url = urlsplit(base)
    if (not url.hostname or url.username or url.path or url.query or url.fragment or
            (url.scheme != "https" and not (url.scheme == "http" and url.hostname in
                                            ("127.0.0.1", "::1", "localhost")))):
        raise ValueError("Use an HTTPS origin or loopback HTTP origin")
    headers = {"Authorization": "Bearer " + os.environ["HOI_OBSERVER_KEY"]}
    if invocation.get():
        headers.update({"X-Observer-Tool": invocation.get()["tool"],
                        "X-Observer-Call": invocation.get()["call_id"]})
    return httpx.Client(base_url=base + "/api/v1/observer/", timeout=180,
                        headers=headers,
                        trust_env=False, follow_redirects=False)


def call(path, body=None, params=None):
    with client() as connection:
        response = (connection.get(path, params=params) if body is None else
                    connection.post(path, json=body))
        response.raise_for_status()
        return response.text if path.endswith("/digest") else response.json()


def download(path, suffix):
    root = Path(os.environ.get("HOI_OBSERVER_OUTPUT", Path.home() / "HOI4-Observer"))
    root.mkdir(exist_ok=True, parents=True)
    with client() as connection, connection.stream("GET", path) as response:
        response.raise_for_status()
        with tempfile.NamedTemporaryFile(dir=root, prefix="observer-", suffix=suffix, delete=False) as file:
            try:
                for block in response.iter_bytes():
                    file.write(block)
            except Exception:
                file.close()
                Path(file.name).unlink(missing_ok=True)
                raise
        return {"file": file.name, "bytes": Path(file.name).stat().st_size}


@mcp.tool()
def list_games():
    """List completed games with IDs and World Ablaze launch commit_hash, plus separate history archives."""
    return call("games")


@mcp.tool()
def current_game():
    """Get run ID, branch, World Ablaze launch commit_hash, flags, timing, HOI4 version, Steam build and availability."""
    return call("current")


@mcp.tool()
def launch_options():
    """List selectable World Ablaze branches and the installed branch before starting a game."""
    return call("launch-options")


@mcp.tool()
def start_game(minutes: int = 75, branch: str | None = None, crash_data_log: bool = False,
               profile: bool = False, enable_tests: bool = False):
    """Start a 15–180 minute run. Optionally select a listed branch, crash logging, profiler and AI tests."""
    body = dict(minutes=minutes, crash_data_log=crash_data_log, profile=profile, enable_tests=enable_tests)
    if branch is not None:
        body["branch"] = branch
    return call("start", body)


@mcp.tool()
def game_clock() -> Image:
    """Read the live in-game date and time as the observer page's cropped PNG during a run."""
    with client() as connection:
        response = connection.get("clock")
        response.raise_for_status()
        return Image(data=response.content, format="png")


@mcp.tool()
def observer_log(limit: int = 50, before: int | None = None):
    """Read 1–200 observer event lines, oldest first. Pass the returned before cursor for older lines."""
    params = {"limit": limit}
    if before is not None:
        params["before"] = before
    return call("events", params=params)


@mcp.tool()
def stop_game(run_id: str):
    """Stop and archive the specific active observer run. Returns an action ID."""
    return call("stop", {"run_id": run_id})


@mcp.tool()
def action_status(action_id: str):
    """Check completion of an observer start or stop operation."""
    return call("actions/" + identifier(action_id))


@mcp.tool()
def prepare_report(game_id: str):
    """Queue stats for a game ID or 'current'. Refreshes completed saves for the current run."""
    return call(f"games/{game(game_id)}/report", {})


@mcp.tool()
def report_status(game_id: str):
    """Check report state for a game ID or 'current'."""
    return call(f"games/{game(game_id)}/report/status")


@mcp.tool()
def campaign_digest(game_id: str):
    """Read the Markdown campaign summary. Use 'current' for an ongoing game."""
    return call(f"games/{game(game_id)}/report/digest")


@mcp.tool()
def country_stats(game_id: str, country: str, metric: str = "", start: str = "", end: str = ""):
    """Country metrics by save date. Use a tag like GER and optional inclusive YYYY-MM-DD dates."""
    params = {"country": country, "metric": metric, "from": start, "to": end}
    return call(f"games/{game(game_id)}/report/metrics", params={k: v for k, v in params.items() if v})


@mcp.tool()
def download_report(game_id: str):
    """Save the complete, potentially large campaign JSON on the MCP host."""
    return download(f"games/{game(game_id)}/report/json", ".json")


@mcp.tool()
def download_history(history_id: str):
    """Save a history ZIP on the MCP host using a history ID or 'current'."""
    return download("histories/" + game(history_id), ".zip")


@mcp.tool()
def list_saves(game_id: str):
    """List individual .hoi4 saves for a completed game."""
    return call(f"games/{identifier(game_id)}/saves")


@mcp.tool()
def download_save(game_id: str, save_id: str):
    """Download one .hoi4 save by ID to the MCP host."""
    return download(f"games/{identifier(game_id)}/saves/{identifier(save_id)}", ".hoi4")


@mcp.tool()
def download_saves(game_id: str):
    """Save a completed game's 7z bundle of saves and logs on the MCP host."""
    return download(f"games/{identifier(game_id)}/archive", ".7z")


@mcp.tool()
def prepare_current_saves():
    """Build a snapshot of ongoing observer saves and logs. Returns a jobId."""
    return call("snapshots", {})


@mcp.tool()
def snapshot_status(job_id: str):
    """Check if the current save archive is ready."""
    return call("snapshots/" + identifier(job_id))


@mcp.tool()
def download_snapshot(job_id: str):
    """Download a ready, single-use current save archive to the MCP host."""
    return download(f"snapshots/{identifier(job_id)}/file", ".7z")


if __name__ == "__main__":
    mcp.run(transport="stdio")
