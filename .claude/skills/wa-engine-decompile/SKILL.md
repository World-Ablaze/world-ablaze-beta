---
name: wa-engine-decompile
description: Read the compiled HOI4 engine (hoi4.exe) to decide whether a misbehaviour is caused by the mod or by the base game. Covers checking whether a decompiled Ghidra project of the installed game exists, searching it (strings, RTTI classes, vtables, cross-references, decompiled functions), the owner-consent rule for installing Ghidra/JDK and running the analysis, and the rule that decompiled code never leaves the local machine. Use it when the script, the install's documentation files and the defines cannot settle a question about engine internals - AI decision logic (naval task forces, fronts, production arbitration), what an engine define actually gates, whether an engine path can leave units stuck - or when someone asks "is this a vanilla bug or ours?".
---

# Engine decompilation and versioned evidence

Start with a precise question and two possible explanations. Inspect the mod's request and
the installation's documentation and defines. Choose the next source by what would distinguish
the explanations. A live window can establish the active state. A matched binary can establish
a mechanism. A campaign claim needs evidence that its conditions actually held.

Run `python tools/wa.py engine` before using compiled evidence. Optionally add
`--campaign-version VERSION` to catch a version mismatch. Confirm a remote build separately.
Read the project status independently of document drift. Only MATCH allows a local lookup.
Use `references/known-entry-points.md` to locate the relevant anchor. Treat unmatched entries
as historical. Record the question, anchor, version and full binary hash, caller, condition,
counterexample and discriminating observation when adding findings. Revalidate only the
entries needed for this decision. Keep output files in the local work directory.

## Rules that are not negotiable

| Rule | Why |
| --- | --- |
| **Installing tools and running the analysis need the user's explicit consent, given in the current session.** Propose it, say what will be installed, where and for how long, then wait for a yes. Consent given in another session or another context does not carry over. | Installing software on someone's machine and reverse engineering a commercial binary are their decisions, not an agent's. |
| **Searching an existing, stamped project needs no new consent.** | Everything is already on the machine, and the scripts run read-only (`-readOnly`). |
| **Decompiled code never leaves the machine.** It stays in the work folder (`HOI4_GHIDRA_WORK`). It never goes into a repository, a commit, a PR, an issue, an artifact, a forum post or a bug report. | Paradox's stated position, as relayed to this project: reverse engineering for bug-finding and modding is tolerated as long as no decompiled code is shared. **ASSUMED**: re-read the current wording and the EULA yourself before relying on it. |
| **What may leave the machine: addresses, function names, behaviour paraphrased in prose, the tables in `references/`.** | That is enough to reproduce a finding, and to report a bug to Paradox by describing the behaviour. |
| **No machine-specific path in this skill or its scripts.** Paths are resolved by `scripts/hoi4_env.py`. | The skill is public and has to work on any machine. |
| **Every claim carries a label** (`AGENTS.md`). See below. | Decompiled C has no field names. Confusing an offset with its meaning is the classic mistake. |

How labels apply to decompiled code:

- A line read in a decompiled function is **MEASURED**. Cite it as `<addr>.c:<line>`.
- The *meaning* of a struct offset is **DERIVED** at best. It becomes **MEASURED** only when a string in the binary names it, as the imgui windows do.
- A runtime frequency or a design intent is **ASSUMED**, unless the code shows it.

## Paths: `scripts/hoi4_env.py`

Run `python -I scripts/hoi4_env.py` first. It prints every value, says where each one came from,
and names whatever is missing.

| Variable | What it is | Resolved from (first match wins) |
| --- | --- | --- |
| `HOI4_INSTALL` | Game folder | env → config → Steam auto-detection (registry or `~/.steam`, `libraryfolders.vdf`, app 394360) |
| `GHIDRA_HOME` | Ghidra folder | env → config. No guess: ask the user. |
| `JAVA_HOME` | JDK that the installed Ghidra version requires | env → config → `java` on `PATH` |
| `HOI4_GHIDRA_PROJECTS` | Analysed projects + `.stamp` files | env → config → `~/hoi4-ghidra/projects` |
| `HOI4_GHIDRA_WORK` | All outputs (decompiles, listings, notes) | env → config → `~/hoi4-ghidra/work` |
| `HOI4_VERSION` | The install's `launcher-settings.json` `rawVersion` | read, never set |

The config file is `~/.hoi4-ghidra.env`, with `KEY=VALUE` lines. It belongs to the user and lives
outside every repository. Never commit one.

Project files are named `hoi4_<HOI4_VERSION>.gpr` / `.rep/`, and each comes with a
`hoi4_<HOI4_VERSION>.stamp` that records the version and the sha256 of the exe that was analysed.
`scripts/ghidra.sh` checks the stamp before every run:

| It prints | Meaning | What to do |
| --- | --- | --- |
| `NO-PROJECT` | No analysis exists for this game version. | Ask the user (see "Install and analyse"). |
| `STALE` | The game was patched after the analysis. Every address in `references/` belongs to the old binary. | Ask for a re-analysis, then find the entry points again from their anchors. |

Never cite a stale project as "the game does X".

## The ladder, cheapest first

| Level | Tool | Answers | Cost |
| --- | --- | --- | --- |
| 0 | `python -I scripts/pe_search.py strings <regex>` / `rtti <regex>` / `va <hex>` | Does this token, assert message or C++ class **exist** in the binary? | Seconds, no Ghidra |
| 1 | `scripts/ghidra.sh FindStrings.java <out> <regex> [vtables]` | Which **functions** reference that string; which vtables (virtual-function tables) a class has. | ~15 s overhead per call |
| 1 | `scripts/ghidra.sh XrefsTo.java <out> <addr>...` | Who reads or writes an address (a define's global, a table). | same |
| 1 | `scripts/ghidra.sh VtDump.java <out> <Class::Path>...` | The virtual-method slots of a class. Comparing them across sibling classes finds the overridden behaviour. | same |
| 1 | `scripts/ghidra.sh FuncRange.java <out> <start> <end>` | Every function in an address range, with callers and callees. | same |
| 2 | `scripts/ghidra.sh Decomp.java <outDir> <addr\|name>...` | Decompiled C for each function, with a callers/callees header. Batch several per call. | same, plus 1-2 s per function |
| 3 | Ghidra's GUI (`ghidraRun`, then open the project) | Interactive navigation, for the user. | — |

- Put `<out>` / `<outDir>` under `$HOI4_GHIDRA_WORK`.
- On Windows, pass paths with forward slashes (`C:/...`). The scripts run in Java, which does not understand the MSYS form `/c/...`.

## The search method

Going from a symptom to the line of code that causes it, in the order that worked on the naval AI.

1. **Start from a string, never from an address.** A function with no name is only reachable
   through what refers to it. The good anchors, best first:
   - **The text of an imgui debug window** (`Naval AI`, `Active strategies`…). The function that
     draws the window reads the internal structures and *labels* them. It is the Rosetta stone:
     the enum strings in its `switch` give the meaning of fields that the AI code only handles as
     numbers.
   - **The define's name.** `"NAI::KEY"` points to its getter, and `Error reading "KEY"` to its
     reader. Then `XrefsTo` on the global it writes finds the functions that consume it.
   - **Assert and log messages**, such as `"Added a taskforce without a fleet !"`.
   - **RTTI names** (the C++ class names): `NAiNavalGoals::C*Objective`, `CStrategicNavy`,
     `CAIFleetOrganizer`.
2. **Decompile the anchor, then follow callers and callees** using the header that `Decomp.java`
   writes. A function of a few thousand lines goes to a file: read line ranges, never the whole
   thing.
3. **Name each field from a label, not from a guess.** An offset compared against the
   `"Hold" / "Patrol" / …` switch in the debug window becomes the AI type enum.
4. **Look for transitions, then the paths where no transition fires.** A unit "stuck in a state"
   is either a `return` or `goto` that skips the normal end of a pass, or a filter that excludes
   the unit and whose condition never changes.
5. **Close each finding with an observation the user can make**: an imgui column, a window header
   counter, a savegame field. Add one **experiment that tells the cases apart** (example: give the
   country a Patrol task force; if the freeze lifts, the path is confirmed).

Addresses and conclusions that are already known go into `references/known-entry-points.md`, along
with the game version and the anchor of each entry. Read that file before starting a search.

## Verdict: engine or mod

An "engine bug" verdict needs all four of these. Otherwise it is a hypothesis.

| # | Required |
| --- | --- |
| 1 | The code path: address and lines, **MEASURED** |
| 2 | The condition that triggers it, and why the mod's game state meets it |
| 3 | An in-game observation matching the symptom (imgui or save), made by the user |
| 4 | The experiment that tells the cases apart, and its result |

An engine bug triggered by the mod's content is still an engine bug. Working around it in the mod
is a design decision for the owner. It never replaces a report to Paradox, written as a behaviour
description.

## Install and analyse (user consent first)

1. **Ghidra**: download a release from `github.com/NationalSecurityAgency/ghidra/releases`.
   - Check the zip's SHA-256 against the one published in the release notes, then unzip it to a
     folder the user chooses.
   - Record that folder as `GHIDRA_HOME`.
2. **The JDK that this Ghidra version requires.** Read `Ghidra/application.properties`, key
   `application.java.min`.
   - **MEASURED**: 11.4.x requires 21 and 12.x requires 25.
   - Any OpenJDK build works. On Windows, `winget install --id EclipseAdoptium.Temurin.<N>.JDK`.
   - A shell opened *before* the install does not see the new `JAVA_HOME`: set it in the config
     file.
3. **Raise the heap.** In `support/analyzeHeadless(.bat)`, change `MAXMEM=2G` to `16G`. The
   analysis peaks above 10 GB.
4. **Run `scripts/analyze.sh` in the background.**
   - **MEASURED** on 12 of 16 threads: 1965 s, for a project of about 1 GB.
   - It writes the stamp when it succeeds.
   - There is no percentage: the log names the phase, and `ANALYSIS SUMMARY` appears at the end.
5. **No PDB ships with the game** (Microsoft's symbol file, which would carry function names).
   Names come from RTTI and strings. The `ERROR (DemangledVariable)` and `VarnodeContext` lines in
   the log are noise.

## Traps

| Trap | Avoid it |
| --- | --- |
| A shell wrapper rewrites `grep` and swallows its output (for example `rtk`) | Bypass it (`rtk proxy grep …`), or search from Python |
| Relaying a subagent's claim as if it were your own | Re-read the cited lines before relaying it as **MEASURED**. Otherwise say "reported by the subagent". |
| Taking a project name, or a skill, for the version | Only the stamp and the install's `launcher-settings.json` (a game install file, not in the repo) give the version. **MEASURED**: an automatic Steam update once left the stated version stale under a skill that still named the previous patch. |
| Reading a frequency or an intent in the code | "Every day" comes from the caller (a profiler label such as `ai_theatres.daily`), not from the function body. Otherwise it is **ASSUMED**. |
| Running two Ghidra processes on the same project | Run them one after the other. **ASSUMED**: running them concurrently has not been tested. |
