# tools/ — index by usage tier

## Harness pilot

Run from the repository root with Python 3.11 or newer. These commands do not update
WORK, regenerate content, launch the game, install software or start a Ghidra analysis.

| Command | What it answers |
| --- | --- |
| `python tools/wa.py optimize target_trigger` | Search the checked-in optimization guide, trigger schedules, engine evidence and settings by literal text. Omit the term for the index. |
| `python tools/wa.py pilot` | Read progress and review changes to subject evidence since the local baseline. Use `--json` for details. |
| `python tools/wa.py work` | Which subjects are OPEN, which console runs are explicitly due, which evidence needs review and which recipes overlap? |
| `python tools/wa.py work espionage-priorities` | Show source lines for the criteria, requests and previous evidence. Check each original line against the intended build. |
| `python tools/wa.py work --queue campaign` | Include historical and paused candidates. Use `--queue console` for log checks. Add `--json` for structured output. |
| `python tools/wa.py work --at 9da2fd139a` | Read a committed snapshot at its commit date. Override the date with `--today YYYY-MM-DD`. |
| `python tools/wa.py engine --campaign-version 1.20.2.1` | Check the local version, executable hash, project and stamp, and documentation drift. Replace the example with the campaign version or omit the option for local use. |
| `python tools/wa.py check --plan` | Preview the mechanical checks. Omit `--plan` to run. Use `--base REV` to include changes since a revision or `--all` for the whole registered set. |
| `python tools/check_worklist.py --scripts-only` | Check test headers and script encoding independently of overdue evidence. The combined check remains mandatory during the pilot. |
| `python -m unittest tools.tests.test_harness` | Run migration, binary identity, routing and malformed-log cases without a game install. |

### Optimization reference

Use `.claude/skills/wa-optimization/SKILL.md` for the review process. The lookup uses the
checked-in snapshot and works without a local game. Run `python tools/wa.py engine` for the
build and `python tools/gen/gen_optimization_reference.py --check` for value drift. The
generator resolves the installation like the engine command. It reads Lua as data.
Review `--dry-run` before `--write`. The outputs in `documentation/optimization/` are
`defines.md` and `all-defines.tsv`. Review new timing or performance hints, duplicate
assignments and WA-only keys. Recheck `triggers.md` and `engine.md` manually for a new
build. Run `python -m unittest tools.tests.test_optimization` for offline fixtures.

### Ordinary-session pilot

The local trial starts once with `python tools/wa.py pilot --init`. This preserves
the current WORK and campaign checklist, including local edits, in the ignored
`.cache/harness-pilot/` directory. Initialising again refuses to overwrite the baseline.
Only the pilot commands with explicit actions write observations. Git remains untouched.

1. At the start of an ordinary development session run `python tools/wa.py pilot --start SLUG`
   with its subject. Keep the printed ID for this session. There is no need to open a
   tracking entry just for this measurement.
2. Before finishing, run `python tools/wa.py pilot --finish ID`. Add `--issue "description"`
   if an instruction, check or evidence lookup caused an error. When scoring a new campaign,
   add `--campaign GAME_ID` after the registry and the five fundamental checks are recorded.
   The command checks for rows, never their truth or compatibility. A failed campaign
   check is still a measurement. Missing observations cannot justify migration.
3. Use `python tools/wa.py pilot` for the whole trial. Only finished sessions count.
   A pair means two distinct subjects whose recorded time intervals overlap. Check that
   the work actually overlapped and that both sessions' evidence survived. A forgotten
   session can inflate this interval. Skip artificial runs, pilot maintenance and chat.

Review the original lines for every warning. Edits, intentional closure and pruning can
also produce warnings. The tool compares lines per subject and fundamental check presence,
so it cannot prove the meaning of rewritten evidence or detect every transient conflict.
After 5–10 sessions, a genuine overlap and a compatible scored campaign, review incidents,
the owner console results and build identity. Keep the existing tracker until explicit
review confirms no evidence loss or critical regression. No model benchmark is required.

### Interpreting results

The view is advisory. A heading marked SHIPPED-UNTESTED is due. A mention in prose, a
test recipe or an old result is a review candidate. Unknown means no recognised signal.
Read the source before acting. A shared command may need different dates or countries.
The tracker stays authoritative throughout the pilot. No result automatically closes work.

The engine command exits 1 on an unavailable or mismatched project, an incompatible
campaign version or a document issue. Check each reason independently. MATCH establishes
local binary identity only. Verify a remote campaign separately. Use the engine guide
before any lookup. Only paraphrased findings and their provenance belong in this repository.

The check selector sees staged, unstaged and untracked paths. It runs on current files
on disk, including other sessions' edits. For game changes and unknown dependencies it
runs the full registered set. Each failure remains visible. This complements the manual
matrix in [the agent reference](../documentation/AGENT_REFERENCE.md).

The folder is laid out by how often a script runs, so a session can tell at a glance
what it is expected to launch. Full rationale and the measurements behind the split:
`documentation/TOOLS_REORG_PROPOSAL.md`.

| Tier | Where | Run when | Contents |
| --- | --- | --- | --- |
| **Gates** | `tools/` (root) | Before every commit / before scoring a campaign (AGENTS.md validation matrix) | `check_constants.py` + `constants_registry.json`, `check_ai_layers.py` + `ai_layers_baseline.json`, `check_worklist.py` + `check_worklist_selftest.py`, `check_ai_equipment_names.py`, `check_engine_docs.py` + `engine_docs_manifest.json`, `check_skill_refs.py`, `check_templates.py`, `military_economy_audit.py` |
| **Log readers** | `tools/` (root) | After every owner boot / console harness run | `read_harness_log.py`, `triage_error_log.py` |
| **Generators** | `tools/gen/` | When their source changes (map, corridors, armour templates, faction theatres, landing calendar) | `run_generators.py` + `map_generators/` + `core/`, `gen_rail_corridors.py`, `gen_ai_armor_templates.py` + `armor_templates/` (`armor_templates_registry.json` → the medium / modern / heavy ai_template files, their selection ladders and `generated/armor_templates_manifest.json`; replaced `gen_ai_medium_modern_mirror.py` on 2026-09-19), `gen_ai_faction_theaters.py`, `gen_ai_landing_reservations.py`, `gen_ai_research_allow_gates.py` (AI research blocklist → managed `allow` blocks in `common/technologies/`), `gen_air_tech_gates.py` (`air_tech_registry.json` → `WA_AI_PRODUCTION_air_tech.txt`, the AI's air production tech rungs), `gen_grade_pairs.py` (steel-grade / ammunition-grade design twins in `common/ai_equipment/*_tank.txt`, run after the evaluator) |
| **Evaluator** | `tools/equipment_evaluator/` | On demand (`python -m equipment_evaluator`, pytest inside) | Self-contained package, see its README |
| **Campaign report** | `tools/campaign_report/` | On demand (`python -m tools.campaign_report build --campaign <id>`) | English offline HTML dashboard from save series plus `campaign_digest.md`, the agent-readable high-level view `wa-savegame-analysis` opens with; deterministic extraction and ignored cache/output. See its README. |
| **Migrations** | `tools/migrations/` | Replayable pipelines, rarely replayed (`ai_will_do/` tech replacers + `ai_replacer_base/`; `prospecting/` decision replacer; `ammo_slot/` writes `ammo_type_slot` into every AI tank design, `--check` is idempotent) | Dry-run first, always |
| **Archive** | `tools/archive/` | Never — one-shot scripts already applied, kept for provenance, not maintained | `fix_tracking/` (Fix-NN → slug collapse, `fix_registry.json` read by `documentation/FIX_HISTORY.md`), `misc/`, `dlc_splitter/` |

Every script resolves the mod root from its own location, so all of them run from any
working directory: `python tools/gen/run_generators.py all --dry-run`.

Adding a script: put it in the tier matching its cadence, not its subject. A generator that
is run once and never again belongs in `archive/`, not `gen/`.
