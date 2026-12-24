# AGENTS.md

Guidance for AI coding agents working in this repository.

## Talking to the user

These rules govern every user-facing message. They are about *how* you write, not *what* you conclude — the content rules below still apply in full.

**Reply in the user's language.** Default to English when the user's language is not specified or cannot be determined.

**Answer first.** The verdict is the first thing on screen: at most 5 short lines, one idea per line, the verdict in bold. Everything after it is evidence, and evidence goes in a table, not in prose. No preamble, no restating the question.

**Write for someone who is not a PDXScript expert and is juggling five other sessions.** Short sentences. No jargon without a three-word gloss in parentheses the first time it appears — `put_unit_buffers` (the order that parks reserve divisions on an area). A file path with a line number is not jargon; a system name used without saying what it does is.

**Label every factual claim about how the game or the mod behaved.** One of three tokens, in bold, at the front of the claim:

| Label | Means |
| --- | --- |
| **MEASURED** | Read directly out of a savegame, a game file, or a mod file — name the source. |
| **DERIVED** | Computed or inferred from something MEASURED. Say from what. |
| **ASSUMED** | Not verified. Plausible, unchecked, or engine behaviour nobody can observe. |

**The three tokens stay in English in every language**, including a French reply: they are labels, not prose, and a translated label drifts into a second vocabulary. The label **replaces hedging**. Do not write "probably", "it seems", "likely", "sans doute" — write **ASSUMED** and keep the sentence direct. An unlabelled claim reads as MEASURED, so an unlabelled guess is a lie.

**Match evidence to the question.** A save records an outcome. A matching local binary can show a mechanism. Neither alone proves which branch ran in a particular campaign. Unread behaviour remains **ASSUMED**. See the engine rules below.

**Deep detail goes in a file, not in chat.** Long tables, full extraction dumps, multi-page reasoning: write them to the scratchpad or to the owning document and hand the user the link. Chat carries the verdict and the evidence that supports it.

**Subagents obey this too.** A subagent's report back to the main agent carries the same three labels — an unlabelled subagent claim is exactly how a wrong "established fact" enters the pipeline (2026-08-17: the main agent asserted the Italian mainland was still contested; it was 120/120 held, and only the subagent's own reading caught it). When relaying, never upgrade a subagent's DERIVED into a MEASURED.

## Subjects and sessions

`WORK.md` (repo root) is the single tracker: one **SUBJECT** = one intended behaviour, named by a
stable slug (`lend-lease-relief`, `na-corridor`). Commits, code comments, console harness and
campaign probe all attach to the slug. It replaced QUEUE.md, the per-fix checklist items and the
fix-number system on 2026-08-23 (`documentation/PROCESS_REDESIGN_PROPOSAL.md`;
`documentation/FIX_HISTORY.md` resolves historical `Fix NN` numbers).

- **One session = one subject.** At most **4** subjects with an OPEN heading. Waiting for
  verification uses no active slot. A discovery outside the session's subject becomes
  at most a *proposed* line, and the admission rule decides.
- **Admission**: a subject enters WORK.md only if the owner asked for it, or it rests on a
  MEASURED symptom (save, playthrough report) about MOD behaviour. Meta-work (tooling, docs,
  checker, skills) never enters without an explicit owner request. Default = do not add; mention
  the observation in one line at end of session.
- **Big scripted-effect changes require an owner-run console test.** A commit touching a
  `WA_AI_*` scripted effect/trigger of a system with a `WA_TEST_*` harness puts its subject in
  `SHIPPED-UNTESTED`; only the owner running the harness in the game console (output pasted into
  WORK.md) moves it to `TESTED`. A big change (> 40 lines, or any signature/scope change of an
  effect called by an on_action) to a system *without* a harness includes writing one. This rule
  exists because lend-lease shipped untested and ran broken for a week with no signal.
- A subject without a closing criterion is a wish, not a task. `python tools/check_worklist.py`
  enforces WIP limit, stale `SHIPPED-UNTESTED`, missing criteria, harness contract and the BOM
  rule — its docstring is the complete list.

## Choose the relevant instructions

This repository is the World Ablaze HOI4 mod root. Read the relevant sections of
`documentation/AGENT_REFERENCE.md` before editing. Its system ownership table, editing
rules 1–16, generated-file ownership and validation matrix remain binding.
Read the task's guide under `.claude/skills/`. Start with `wa-orientation` if unsure.

- Before adding or reviewing content, recurring script, target scans or defines, use
  `wa-optimization`. Look up the owner and field with `python tools/wa.py optimize TERM`.
  Compare the schedule and candidate count, preserve outcomes and label unmeasured costs.
- Use `python tools/wa.py work` for a read-only summary. Inspect the specific subject and
  its original evidence, including pending tests under PARKED. No view changes a verdict.
- If `.cache/harness-pilot/baseline.json` exists, observe ordinary mod development and
  campaign scoring with `python tools/wa.py pilot --start SLUG` and, before handoff,
  `python tools/wa.py pilot --finish ID` using the returned ID. See `tools/README.md` for
  issues and campaign evidence. Skip setup, chat and synthetic tests. Never launch models
  for the pilot or block actual work on logging.
- For a diagnosis use `wa-diagnosis`. Check the installed files with `wa-engine-reference`.
  Run `python tools/wa.py engine` before using compiled evidence. Follow `wa-engine-decompile`
  for a targeted lookup on a matching local project. Require explicit permission in this
  session for installation or new analysis. Decompiled code stays on this machine, outside Git.
- Inspect the local `descriptor.mod` for replaced directories. Preserve tabs and file encoding.
  No UTF-8 BOM in scripted effects or triggers. Edit generators at the source, dry-run first.
- Run `python tools/wa.py check --plan` to see applicable automated checks. Include manual
  verification and required reviews from the reference. Never turn a failed or absent
  measurement into a pass. See `tools/README.md` for the migration pilot.

## AI Design Philosophy

Four principles govern all new `WA_AI_*` code. When any other rule in this file conflicts with them, these win.

**1. Modular and setup-agnostic — no massive gaps.** AI behaviour must work in both historical and ahistorical games. Gate rules on *dynamic game state* — faction membership, active wars, ideology, doctrine archetype, geography, capability — never on the assumption that the historical script played out (Germany went fascist, France fell, Japan joined the Axis, the SOV–GER war happened). A rule that only fires on the historical path leaves the AI with *no behaviour at all* when the game diverges; every behaviour needs a generic fallback that produces sane play for any country in that situation. Historical-mode triggers may *tune* behaviour, but must never be the only path to having behaviour. Modularity is what makes this possible: build behaviour from archetype triggers and shared effects so a new situation is covered by composition, not by another hand-written special case.

**Two different axes are both called “historical”; never conflate them.** WA's Historical AI Difficulty (`WA_AI_DIFFICULTY_is_historical`) asks the AI to preserve the **sequence of WW2 events and campaigns**. Vanilla Historical AI Focuses (`is_historical_focus_on`) asks the game to preserve the **WW2 setup**. Choose the gate from the intended outcome, not from the word “historical”: an outcome that changes the setup uses the vanilla trigger. Canonical example: the Italo-Ethiopian war's victor changes the setup, so an AI-only Italian outcome assist uses `is_historical_focus_on`, not `WA_AI_DIFFICULTY_is_historical`. If the setup-versus-sequence classification is unclear, ask the user for examples before choosing either trigger.

**2. Country tags live in `WA_AI_CONFIG.txt` — nowhere else.** All country classification goes through archetype triggers in `common/scripted_triggers/WA_AI_CONFIG.txt`. Before writing `tag =` / `original_tag =` anywhere else, reformulate the rule as an archetype question ("is this a major Axis land power?") and add or reuse a CONFIG trigger. **A tag is never shorthand for a TECH TREE.** "GER has the German armour tree" is not a classification anyone gets to hand-copy: it is the `available` block of `ger_armour_folder`, and the answer is `WA_AI_TECHTREE_has_ger_armour_folder` — tag OR `german_technologies_tree_flag`, so an adopted tree counts. If a CONFIG list exists only because those countries' trees carry a branch (the old `use_light_tank_destroyers = { ITA JAP GER }`), it belongs in `WA_AI_TECHTREE_has_branch_*`, not here; what stays in CONFIG is the doctrine switch on top of it. The Country layer (`WA_AI_MILITARY_COUNTRY_<TAG>*`, `events/WA_AI_<TAG>.txt`, `common/ai_equipment/<TAG>_*`) is the sole sanctioned exception, reserved for behaviour genuinely unique to one nation — treat every addition there as a design decision to justify, not a convenience, and ask first whether an archetype trigger would cover it.

**3. Change existing systems only with an impact analysis.** Existing behaviour is load-bearing, encodes fixes for cases that already broke (`# [slug]` markers; historical `# Fix NN:` comments resolve via `documentation/FIX_HISTORY.md`), and misbehaves silently — regressions surface mid-campaign, not at parse time. Before modifying an existing trigger, effect, or strategy block: (a) enumerate every caller and reader (grep the name across `common/` and `events/`); (b) identify which countries, archetypes, and cadences reach it; (c) walk both the historical and an ahistorical scenario through the change; (d) check `wa-lessons-learned` and surrounding `# Fix NN:` comments for the case the current code encodes — send the decision to the `wa-lessons-reviewer` subagent (`.claude/agents/wa-lessons-reviewer.md`) rather than reading the 1800-line log inline, and — in parallel — to the `wa-architecture-reviewer` subagent (`.claude/agents/wa-architecture-reviewer.md`), which checks the change against the constants registry, the PC allocation model, the WA_TLM honesty rules and the editing rules below; treat a CONFLICT verdict from either as blocking; (e) state the regression risk explicitly in your summary; (f) if you claim a residual is "bounded", "self-healing" or "at most N", show the t0/t1/t2 table at the real cadences (pulse interval vs completion time, monthly save vs 2-day event) — the adjective without the table is how Fix 81 cut 1 shipped a stall it called bounded; (g) if a reporter or colleague proposed a fix and you are choosing another, quote their objection and write the sentence "mine covers it because …" — if it cannot be written, keep theirs. Prefer additive, gated changes over in-place rewrites of shared code paths. When the risk is unclear, diagnose first — the first hypothesis about AI misbehaviour in this codebase is usually wrong.

**4. The layer is carried by the name.** WA_AI code is organised in four technical layers —
DECLARATION (`WA_AI_CONFIG*`, `common/script_constants/wa_ai_*`), OBSERVATION (`WA_AI_<SYS>_is_*`
/ `_has_*`), DECISION (`WA_AI_<SYS>_should_*` / `_can_*`), CONSUMPTION (`common/ai_strategy/`,
`common/scripted_effects/`, `events/`) — and the name prefix/verb is what makes the layer
checkable by grep. The three frontier tests, the named-exception lists and the full model live in
`documentation/WA_AI_LAYERS.md`; `python tools/check_ai_layers.py` enforces them mechanically
(ratchet: existing debt is frozen in `tools/ai_layers_baseline.json`, adding new debt fails).
These technical layers are ORTHOGONAL to the military SCOPE tiers (Default/Region/Faction/Country
of `WA_AI_MILITARY_SYSTEM.md`): say "layer" for the technical axis, "tier"/"échelon" for scope.
