---
name: wa-focus-schedule
description: Calculate or update start-date and duration comments for a World Ablaze AI national focus order, including recalculation after changes to the list.
---

# AI focus schedule

Find the requested `ai_national_focuses` block, normally in `common/ai_strategy_plans/`, and the definitions of its listed focuses in `common/national_focus/`. Read the actual files and preserve uncommitted edits, focus order, comments unrelated to the schedule, encoding, and line endings. Do not change the focus list or gameplay logic.

Compute the planned start of the first focus from the requested start date (1936.01.01 for the standard 1936 start unless the user specifies otherwise). Each focus lasts its definition's `cost` multiplied by seven calendar days; the next begins immediately when the previous one ends. Use calendar date arithmetic, including leap years. Match each focus ID to its actual definition and extract the focus-level cost, not a nested value; stop and report any missing, ambiguous, or non-numeric cost rather than guessing. Exclude an explicitly marked high-priority top section from date calculation entirely; begin the schedule at the first focus under the subsequent game-start marker. A focus repeated in the scheduled section still counts there. Account for every focus in the scheduled section.

Check for duplicate focus IDs separately within the high-priority section and within the game-start section. Report every duplicate in chat, naming its section and occurrence count. An ID appearing once in each section is not a duplicate within either section. Do not remove duplicates; count every scheduled occurrence when calculating dates.

Format each focus line with aligned date comments: `# YYYY.MM.DD | N days`. On every invocation, recalculate every focus in the scheduled section from the start date and its current cost, replacing all existing dates and durations; do not use prior annotations as an anchor. Remove temporary blank lines marking deleted focuses after recalculating; preserve unrelated text and other intentional spacing. If the user explicitly requests a different scope, honor that request.

Verify every updated date and duration against the definitions, inspect the diff, and run `git diff --check` on the edited file. Report that the schedule assumes uninterrupted sequential selection; actual focus availability and game choices can alter it.

Include historical milestone comments in chronological order among the focuses, with exact dates: 1937.07.07 Invasion of China; 1939.09.01 Start of World War II; 1939.11.30 Start of the Winter War; 1940.05.10 Invasion of the Benelux; 1941.06.22 Operation Barbarossa; 1941.12.07 Pearl Harbor; 1942.11.08 Operation Torch; 1943.07.10 Operation Husky; 1944.06.06 D-Day. Use standalone `# YYYY.MM.DD | Event` lines within the focus block, including events after the final focus. Keep high-priority entries undated and do not count their durations. On every invocation, remove the existing milestone lines and reinsert each one chronologically among the newly calculated focus start dates, immediately before the first focus starting on or after the event; place later events after the last focus. Preserve each event exactly once. These are historical reference dates, not predictions of game events.
