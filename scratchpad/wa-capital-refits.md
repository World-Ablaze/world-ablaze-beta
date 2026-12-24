# British capital ship refits

**MEASURED** The UK trial is in `WA_AI_Capitals.301–330`, `WA_KDE_AI_effects.txt` and `WA_AI_Capital_Ship_effects.txt`. Each event is a single opportunity. No retry is queued.

**MEASURED** Both owner runs passed the three console tests before the event refactor. The revised run confirms direct AIU launch in the new test saves. **MEASURED** The January 20 save shows 20 aircraft aboard Furious. **MEASURED** In the pre-fix observer campaign, the June 1941 save records all 18 due events and still places Repulse in AIU.

## Access fix observer campaign fd72133a

**MEASURED** The new observer campaign has ID `fd72133a-9b22-4a55-884c-7cafb3120546` and checksum `4b35`. Monthly autosave filenames rotate. The dates below come from the new ships' saved history entries, checked against `WA_KDE_AI_effects.txt` and the designs in `WA_AI_Capital_Ship_effects.txt`.

| Completion | Ship | Old to new ID | Refit design | UK penalty days at next monthly save |
|---|---|---|---|---|
| **MEASURED** 1936-04-30 | Repulse | 109 to 3032 | Renown | 29 |
| **MEASURED** 1936-07-31 | Cumberland | 385 to 3242 | County | 11 |
| **MEASURED** 1936-08-31 | Royal Oak | 105 to 3260 | Revenge | 21 |
| **MEASURED** 1936-12-31 | Suffolk and Malaya | 250 to 3338 and 318 to 3336 | County and Queen Elizabeth | 35 combined |
| **MEASURED** 1937-06-30 | Warspite | 316 to 3456 | Queen Elizabeth | 27 including Ark Royal |
| **MEASURED** 1937-12-31 | Cornwall | 398 to 3599 | County | 6 |
| **MEASURED** 1938-05-25 | Kent | 397 to 3722 | County | None active |
| **MEASURED** 1938-06-30 | Effingham | 224 to 3764 | Hawkins | 5 |

| Check | Evidence |
|---|---|
| Fleet | **MEASURED** The 30 monthly observations from February 1936 through July 1, 1938 include May 1938 before the autosave rotated. All nine ships match the intended name, hull and date, with 128 matching modules. No sister went missing. Ark Royal #3396 was the only additional capital ship, bringing Britain to 36. |
| Repulse | **MEASURED** April 1, 1936 placed #109 at 14525 in the Irish Sea. The replacement #3032 records April 30 at noon. **DERIVED** The monthly snapshots do not establish the original position at the instant of transfer. |
| Cleanup | **MEASURED** All 29 independently checked diplomatic snapshots, including each first save after a refit, have zero helper ships and no military access or docking rights between either helper and Britain in either direction. May 1938 had rotated out before this pass. No transfer refusals or incomplete refit messages in the logs through July 1. |
| Billing | **DERIVED** The nine scripted prices total 18,473 IC. Warspite accounts for 19 additional days given 38 remaining on June 1, 1937 and 27 on July 1. The monthly saves cannot separate the December 1936 pair or confirm a short Kent charge that could have expired by June 1. |

### June 1941 follow-up

**DERIVED** Across both checks, 17 of 17 available targets were replaced on the scheduled day with all 237 fitted slots matching. One target was already sunk. These are cumulative results, including ships subsequently lost.

| Scheduled date | HMS | Ship ID | Design | Matched slots |
|---|---|---|---|---:|
| **MEASURED** 1938-11-30 | Berwick | 374 to 3920 | County | 13 |
| **MEASURED** 1939-05-31 | Furious | 102 to 4149 | Courageous | 9 |
| **MEASURED** 1939-08-28 | Renown | 110 to 4247 | Renown | 12 |
| **MEASURED** 1939-11-25 | Valiant | 153 to 4448 | Queen Elizabeth | 16 |
| **MEASURED** 1939-12-23 | Hawkins | 155 to 4502 | Hawkins | 16 |
| **MEASURED** 1940-06-12 | Hood | 108 to 4818 | Admiral | 16 |
| **MEASURED** 1941-02-12 | London | 233 to 5222 | County | 13 |
| **MEASURED** 1941-02-20 | Queen Elizabeth | 152 sunk, no replacement | No change | ? |
| **MEASURED** 1941-03-10 | Exeter | 384 to 5255 | York | 14 |

| Check | Evidence |
|---|---|
| Fleet | **MEASURED** 36 monthly snapshots from July 1938 through June 1941, campaign `fd72133a`. The final save has 31 British capitals. The March 1941 save records six subsequent losses among the refitted ships in January and February 1941, Berwick, Renown, Effingham, Kent, Cornwall and Hood. |
| Sunk target | **MEASURED** Five Italian `sunk_ship` records in the August 1940 save date the sinking of Queen Elizabeth to July 13 at 18:00. Her February 20, 1941 event fired and AIU's battleship marker flag updated. No new Queen Elizabeth appeared. Barham #317, Valiant #4448, Warspite #3456 and Malaya #3336 kept their IDs and equipment across the event. |
| Possible side effect | **MEASURED** All 12 battleships retained their task force IDs from February to March 1941. Anson #4602 went from first to last battleship within task force #18615 and lost more organization than the other five battleships. **ASSUMED** A temporary transfer could explain Anson's change. The monthly snapshots cannot establish which ship, if any, moved. |
| Billing | **MEASURED** The County design flag updated February 12, the Queen Elizabeth flag retained Valiant's November 1939 date, and the York flag updated March 10. The penalty read 228, 203 and 175 days on February 1, March 1 and April 1. **DERIVED** Each interval added three days above calendar decline. Together with the payment condition in `WA_AI_Capitals.txt:5914-5918`, this supports charges for London and Exeter only. The 17 completed ships' scripted prices sum to 37,800 IC. |
| Cleanup | **MEASURED** All 36 saves showed no ships held by AIU or Haiti and no military access or docking rights between either helper and Britain in either direction. No transfer errors or incomplete-refit messages appeared in the logs. Exeter completed after the rejected attempt. |
| Carrier | **MEASURED** Furious #102 in May 1939 and #4149 on June 1 both carried 19 fighters and 10 naval bombers. The new ship had five new wing IDs at zero experience. By July 1 she rejoined Task force 4. She had aircraft in all 25 post-refit monthly saves and her ship history records sinking Mitragliere on July 11, 1940. In June 1941 she carried 19 fighters and 19 naval bombers in reserve. **ASSUMED** Individual airframes were retained. |
| Next dates | **MEASURED** The saves record Resolution and Royal Sovereign sunk in July 1940. Ramillies #107 remained in service on June 1, 1941. Their scheduled dates are October 15 for Royal Sovereign, November 24 for Resolution and November 30 for Ramillies. |

## Observer campaign through June 1941

**DERIVED** Zero of 18 scheduled events completed a refit. The calendar continued after the first event stranded HMS Repulse. The remaining 17 events could not start their ship exchanges.

| Check | Evidence |
|---|---|
| Sample | **MEASURED** Campaign `321be3c4-5836-4f17-b3d5-a5c4023cce58`, checksum `8822`. 65 monthly saves from `autosave_64.hoi4` (1936-02-01 02:00) through `autosave.hoi4` (1941-06-01 02:00). |
| Before | **MEASURED** February through April 1936 saves show both helper navies empty and Repulse #109 in British task force #1033. On April 1 she was training in the Irish Sea. April and May saves show controlled naval bases in both AIU and Haiti. |
| First event | **MEASURED** At noon on April 30, 1936, `logs/error.log:86-87` records two refusals to separate HMS Repulse from her task force. `logs/game.log:31` reports 316 British ships before, 315 after, AIU 1 and Haiti 1. |
| Original | **MEASURED** In all 62 monthly saves from May 1936 onward, AIU holds Repulse #109 with original equipment #924. Task force #5434 has no movement path and has `is_sea_locked=yes` at 14527, Irish Sea (`map/strategicregions/241-Irish Sea.txt`). Its home port is 14524. |
| Decoy | **MEASURED** The same 62 saves show Haiti holding `WA_REFIT_MARKER` #3028 with generic battlecruiser equipment #3317. It reached port 4641 by October 1936. |
| Failure sequence | **DERIVED** The IDs, errors, `events/WA_AI_Capitals.txt:5283-5301` and `WA_AI_Capital_Ship_effects.txt:494-541` fit an initial successful transfer to AIU, a refused onward move to Haiti, a successful move of the decoy to Haiti during cleanup and a second refusal to move Repulse. The original stayed in AIU. Clearing both navies would destroy her. |
| Limit of evidence | **MEASURED** In the matching 1.20.2.1 engine, the refusal follows selection and a move check (`140380a40.c:46-77`). The check has multiple failure paths (`141408ae0.c:28-398`). **DERIVED** The [engine and map checks](#why-the-repulse-transfer-failed) identify a blocked route to AIU's base. The first post-event save is 14 game hours later and cannot establish which check failed. |
| Calendar | **MEASURED** All 18 events appear in the saved list of fired events in the expected monthly windows. The June 1941 save still queues .319 through .321. Britain retained its starting queue flag throughout. No British refit design flags or upgraded class variants appeared. |
| Dockyards | **MEASURED** Britain had no dockyard penalty on April 1 or May 1, 1936. The first visible penalty was 97 days on April 1, 1937. The April 1, 1940 and June 1, 1941 balances were 471 and 45 days. **DERIVED** The 426-day decrease matches elapsed game time across .315 through .318. |
| Cost and blocking | **DERIVED** Both helpers must be empty to begin. Payment requires confirmed removal and a restored ship count (`WA_AI_Capital_Ship_effects.txt:250-276,407-433`, `WA_AI_Capitals.txt:5289-5295`). The stranded pair explains the later skips and the absence of any refit charge. These single-use events have no retry. |
| Next test | Reproduce .301 with Repulse at sea from `autosave_62.hoi4`. Verify that a refused move returns the original without a charge and clears the decoy. Then check that Cumberland can refit on July 31. Repeat a missing-name test with both helpers empty. |

### Why the Repulse transfer failed

**DERIVED** WA's strait restrictions are sufficient to deny the second transfer in the observed configuration. The ship needs a legal route back to the sending fleet's base even though the effect only asks for a change of owner. The campaign evidence supports this interaction. The precise April 30 rejection remains unobserved.

| Question | Evidence |
|---|---|
| Which version? | **MEASURED** Local HOI4 1.20.2.1, SHA-256 `d4584fdaf6593ca08696715c8fb773a87bde28727c92b6b7f796c9b01aab16fe`, matching Ghidra project, WA checkout `497a57a233`. Installed `documentation/effects_documentation.md:8317-8333` describes the transfer and name preference. The checks below are from the matched engine. |
| What logs the error? | **MEASURED** `140380a40.c:46-77` selects a ship, asks to split it into a new task force at its current location and logs the separation error when validation returns false. The ownership change follows a successful check. `1413ff930.c:21-28,61-63` sets up the single-ship command. |
| What else can fail? | **MEASURED** `141408ae0.c:28-157,160-274` checks task force and ship references, group membership and permission to move the ships. `1407283c0.c:10-22` accepts a new destination when the source passes `140c59850.c:8`. **DERIVED** A bad existing destination or mixed source groups cannot explain this one-ship, new-group command. The error omits the individual failed check. |
| Why did the console tests pass? | **MEASURED** After the initial checks, a naval base at the requested location suffices (`141408ae0.c:311-314`, `140dd0440.c:16-35`). Otherwise the command needs a fleet base and a valid move there (`141408ae0.c:316-364`, `140ddb2a0.c:10-14`). **DERIVED** A ship already in port can bypass the route check. An in-port result does not establish success at sea. |
| Whose port? | **MEASURED** The ownership change detaches the group and creates a fleet when needed (`14071bfe0.c:15-48`, `140dc5020.c:83`, `140de3540.c:17-20`). An empty fleet without a base selects from the receiving country's bases (`140dbc800.c:38-48`, `140dd4c60.c:20-21,52-73`, `140dc5630.c:97-101`). **DERIVED** Britain supplies the first move's permissions. AIU supplies the second move's permissions. Haiti's distance is immaterial to that check. |
| Does the move require a path? | **MEASURED** Task force method 17 at `1429ec070` calls `140dd2c50.c:10-11`. It requires a positive route length from `140dd80d0.c:22-64`. This checks a valid destination, general movement conditions, regional connectivity and then a route. Failure at any stage returns zero. |
| Is distance decisive? | **MEASURED** `140c53930.c:23-56`, `140c54a70.c:8`, `140c53b30.c:139-152` and `140dd31f0.c:11-19` test the destination. A usable destination base disables the optional distance check in `140ddbba0.c:26-40,62-91`. An own-country base passes the ownership check (`140f1a0e0.c:44-54`, `140749a60.c:11-22`). **DERIVED** The displayed operational range around AIU's port does not have to reach Repulse's current tile for this return route. Other orders can check range. |
| Where do straits matter? | **MEASURED** `140f21f80.c:109-159` and `141a878c0.c:14-33` check connected areas. Crossings use country permissions via `141a85320.c:162-215` and `1415ead50.c:14-32`. The detailed route checks neighboring provinces in `1413ed5d0.c:215-234` and rejects forbidden crossings in `1413e93b0.c:21-30`. `1415eaf00.c:23-32` separates naval categories. `1415eb620.c:27-47` and `1415ebad0.c:64-124,160-211` resolve the relationship to the controllers. **DERIVED** Either connectivity or the detailed route can reject a trapped ship. The log does not distinguish them. |
| Did AIU block the region? | **MEASURED** `autosave_62` and `autosave_61` have empty AIU `strategic_navy.per_region_access`. The transfer route passes zero for the optional region handling in `140dd80d0.c:55`, `1413f86f0.c:46-53,84-95` and `1413e93b0.c:35-38`. **DERIVED** No self-imposed regional block is needed. The saved `is_sea_locked=yes` is consistent with no legal route. It does not identify the exact failed check. |

#### Independent map check

| Input or comparison | Result |
|---|---|
| Ownership | **MEASURED** April and May saves show British control of 276, 3329, 3373 and 11361, Irish control of 337 and 285. AIU has no recorded war, faction tie, military access or docking rights with either country. Its only port is 14524. |
| Neutral rules | **MEASURED** `map/adjacencies.csv:272-274` and `map/adjacency_rules.txt:1-7,1598-1666` deny neutral surface ships all three crossings. Both allow trade and submarines. `map/buildings.txt:59546` links AIU's base to 2287 in the Bering Sea. |
| Method | **DERIVED** I built a graph from shared pixel edges in `map/provinces.bmp`, sea types in `map/definition.csv`, east-west wrapping and neutral naval permissions for named crossings. I excluded impassable connections. The search tests map connectivity only, without simulating game orders, range or diplomacy changes. |
| Unchanged rules | **DERIVED** From 14527 only five sea tiles are reachable. All are in region 241. The only exits are 8340 to 3590, 3990 to 4212 and 3990 to 8314. No route to 2287. |
| Open one passage | **DERIVED** Opening only St George's Channel yields a route with 82 sea tiles including both endpoints. Opening only the northern passage yields 84. Both use Cape Horn. **MEASURED** `map/adjacency_rules.txt:3010-3048` permits neutral passage there. Neither save has AIU's Cape Horn block flag. |
| In-game comparison pending | Use the same paused pre-.301 save twice with Repulse #109 at sea in the Irish Sea, helpers empty and AIU's sole port unchanged. Compare normal rules with a disposable copy changing only `ST_GEORGES_CHANNEL` neutral `navy` at `map/adjacency_rules.txt:1657` to yes. Restart between rule sets. Record location, both refusal logs, UK ship ID and design, helper counts and dockyard penalty immediately after the event. A successful exchange only with passage open would isolate strait access. Failure with the passage verified open requires checking the other movement conditions. This global rule change is a diagnostic only. |
| Design consequence | **DERIVED** Retrying the same transfer to a different recipient still checks the current sender's route. A workaround has to preserve a legal way home during the handoff, including recovery. Giving a dummy extra port access changes multiple conditions and would be a separate test. |

#### June 1941 access test

| Step | Check |
|---|---|
| Start | **MEASURED** Campaign 321be3c4, June 1 1941, has Repulse #109 in AIU and the marker #3028 in Haiti. Keep this save paused. Run `event wa_test_capital_queue.8 ENG` once. Check `logs/game.log` for scope 1 1 1 1 0. Restart and reload if the scope checks fail after an automatic reload. |
| Compare | **MEASURED** `WA_TEST_capital_refit_access` tries the same AIU to Haiti transfer first without access and then, only if counts remain 1/1, with confirmed British military access. It attempts to revoke the grant and logs any access left. No deletion, refit or billing. |
| Interpret | **DERIVED** Control 1/1 followed by retry 0/2 supports an immediate access workaround if Haiti holds both named ships. Control 0/2 means the original refusal did not reproduce. Retry 1/1 means the immediate grant did not suffice. This cannot isolate a single strait or exclude a delayed route update. Reload the original save without saving over it. |
| Verification | **DERIVED** Offline simulation of the parsed script passed 24 transfer and access combinations and nine invalid starting conditions. |
| Owner run | **MEASURED** `game.log:1092-1099` at 1941-06-01 02:00 shows scope 1 1 1 1 0, control 1/1, retry 0/2, access cleared. `error.log:1961` records one refusal for HMS Repulse. |
| Identity | **MEASURED** `autosave.hoi4` and `BHU_1941_06_01_02.hoi4`, campaign 321be3c4, checksum 8822, same game hour. Repulse #109 moved from AIU to Haiti with equipment #924, experience 45.24697, strength 395.9, crew 950 and location 14527 unchanged. Home changed from 14524 to 4641. The old task force recorded a sea lock. The new one has no such field. Haiti retained marker #3028. |
| Side effects | **MEASURED** Both saves show no British military access or docking rights with AIU in either direction. All 520 British ship IDs and equipment, all 103 country flags and the 45-day dockyard penalty remained unchanged. Two British task forces changed location and ten ships changed organization slightly. |
| Conclusion | **DERIVED** The same transfer succeeded immediately after the grant. British access is a demonstrated workaround for this particular move. The test did not separate passage permissions from port access or exercise returning an original from Haiti on rejection. Do not use the test branch as a repaired campaign. |

#### Temporary access during scheduled refits

| Check | Evidence |
|---|---|
| Timing | **MEASURED** In `WA_AI_Capital_Ship_effects.txt`, each successful marker launch now calls `WA_AI_Capital_Ship_enable_refit_transfers`. The owner grants missing access to AIU and the Dominican Republic (DOM) and checks both before permitting the first transfer. An owner at war with either helper skips the attempt. A failed grant goes straight to `WA_AI_Capital_Ship_finish_refit` with only the marker present. |
| Cleanup | **MEASURED** Two temporary variables record which permissions were missing. After all ship moves, each helper cancels its temporary access to the owner. Debug logging identifies a grant still present after cancellation. The opposite direction is left alone. |
| Direction | **DERIVED** On the matched 1.20.2.1 build, `1403717f0.c:79-89`, `141187310.c:17-20`, `1401b6e90.c:8`, `1403203d0.c:8`, `14118f980.c:475-477,510-518` and `140d8ba60.c:34-36` place the recipient first in an access relation. Cancellation in `14036ebd0.c:26-27,52-58` puts the acting country first. `140d8ae30.c:12-24`, `140d8aeb0.c:30-39` and the military access relation's method 10 (`14011d780.c:8`) require direction to match. The June probe tried a fallback so its log alone could not distinguish orientations. |
| Offline checks | **DERIVED** The parsed script passed 540 prior cases and 7,680 combinations of 30 ships, 16 access configurations and 16 outcomes. These included denied grants, a failed marker launch, absent names, wrong hulls, failed transfers, launch failure and war with each helper. Both simulated cleanup failures triggered diagnostics. The sequential schedule still charged 68,420 IC. |
| Live verification pending | Replay from before April 30, 1936 with Repulse at sea and both helpers empty. Check exactly one named replacement and charge, empty helpers and unchanged access in both directions. Repeat .5 and .7 for return via DOM. Verify Cumberland on July 31. The June probe tested a single transfer with AIU, outside the new shared sequence. |

### Event-by-event comparison

**MEASURED** Scheduled dates come from `common/scripted_effects/WA_KDE_AI_effects.txt:9-13,43-44,73-75,101-104,132,170-172`. The numbers in the save column are the suffixes of the monthly autosaves either side of the event. Each pair shows the event newly recorded as fired. No named replacement appeared.

| Event | Due | Ship | Ship / equipment IDs | Saves | Observed result |
|---|---|---|---|---|---|
| .301 | 1936-04-30 | Repulse | 109 / 924 | 62 to 61 | **MEASURED** Original transferred to AIU |
| .302 | 1936-07-31 | Cumberland | 385 / 921 | 59 to 58 | **MEASURED** Unchanged in British fleet |
| .303 | 1936-08-31 | Royal Oak | 105 / 927 | 58 to 57 | **MEASURED** Unchanged at event, absent by August 1940 |
| .304 | 1936-12-31 | Suffolk | 250 / 921 | 54 to 53 | **MEASURED** Unchanged in British fleet |
| .305 | 1936-12-31 | Malaya | 318 / 928 | 54 to 53 | **MEASURED** Unchanged in British fleet |
| .306 | 1937-06-30 | Warspite | 316 / 928 | 48 to 47 | **MEASURED** Unchanged in British fleet |
| .307 | 1937-12-31 | Cornwall | 398 / 921 | 42 to 41 | **MEASURED** Unchanged in British fleet |
| .308 | 1938-05-25 | Kent | 397 / 921 | 37 to 36 | **MEASURED** Unchanged in British fleet |
| .309 | 1938-06-30 | Effingham | 224 / 920 | 36 to 35 | **MEASURED** Unchanged in British fleet |
| .310 | 1938-11-30 | Berwick | 374 / 921 | 31 to 30 | **MEASURED** Unchanged in British fleet |
| .311 | 1939-05-31 | Furious | 102 / 931 | 25 to 24 | **MEASURED** Unchanged in British fleet |
| .312 | 1939-08-28 | Renown | 110 / 924 | 22 to 21 | **MEASURED** Unchanged in British fleet |
| .313 | 1939-11-25 | Valiant | 153 / 928 | 19 to 18 | **MEASURED** Unchanged at event, absent by August 1940 |
| .314 | 1939-12-23 | Hawkins | 155 / 920 | 18 to 17 | **MEASURED** Unchanged in British fleet |
| .315 | 1940-06-12 | Hood | 108 / 925 | 12 to 11 | **MEASURED** Unchanged in British fleet |
| .316 | 1941-02-12 | London | 233 / 921 | 4 to 3 | **MEASURED** Unchanged in British fleet |
| .317 | 1941-02-20 | Queen Elizabeth | 152 / 928 | 4 to 3 | **MEASURED** Already absent from British fleet |
| .318 | 1941-03-10 | Exeter | 384 / 922 | 3 to 2 | **MEASURED** Unchanged in British fleet |

**DERIVED** Queen Elizabeth's absence cannot validate the missing-name fallback. The occupied helpers already prevented the attempt. The July and August 1940 fleet snapshots establish departures, without establishing why those ships left.

## Editing a refit

| Change | Location |
|---|---|
| Ship | **MEASURED** In `events/WA_AI_Capitals.txt`, each event owns both literal name preferences, the named replacement, and restoration on failure. Keep all four spellings identical. The calendar remains in `WA_KDE_AI_effects.txt`. |
| Shared classes | **MEASURED** Renown, County, Revenge, Queen Elizabeth, Hawkins and Nelson share one hull check and design per class in `common/scripted_effects/WA_AI_Capital_Ship_effects.txt`. Their prices are in `wa_ai_capital_ship.refit_ic`. |
| Unique designs | **MEASURED** Furious (.311), Hood (.315), Exeter (.318) and Eagle (.322) contain their own price, hull check and module list. |
| Reusable steps | **MEASURED** The four preparation effects select the proper marker type. Common effects check the transfer pair, confirm removal, calculate and apply the charge, and recover rejected candidates or remove the marker. |

## Scope and safeguards

| Topic | Evidence |
|---|---|
| Scope | **MEASURED** `common/on_actions/WA_KDE_on_actions.txt` starts the calendar and runs it yearly. Only the ENG blocks of `WA_KDE_AI_effects.txt` schedule these 30 events. `WA_AI_Capital_Ship_begin_refit` requires historical WA difficulty, AI control and the existing starting queue flag from `WA_country_startup_effects.txt`. Only target ENG manually. Other countries also use that flag. |
| Availability | **MEASURED** Both AI helpers must have empty fleets and controlled ports. The level 1 port in `history/states/1107-Chatham Islands.txt` now sits inside the buildings block for province 14524. AIU launches its own generic marker and supplies its temporary crew. DOM must control its own port in state 319. |
| Selection | **MEASURED** Each British refit event sends one candidate to AIU, then repeats the name preference from AIU to DOM. Both transfers exclude ships undergoing refit. Only an isolated deletion matching the specific British hull in DOM permits replacement. On rejection the finish effect reunites the pair in DOM, moves the marker back by name, checks its removal and returns the survivor. It never orders a fleet wipe. |
| Failure | **DERIVED** From the finish and payment effects, a failed launch prompts an attempt to recreate the original class without billing. A failed return can strand a ship and block later refits. A failed fallback launch can lose a ship. Inspect the debug log and reload the baseline if either happens. |
| Price | **DERIVED** Per-class estimates below use 20% of hull IC (installed `common/defines/00_defines.lua:675`, `BASE_NAVAL_EQUIPMENT_CONVERSION_IC_COST_FACTOR`) plus changed default modules, explicit conversion costs where available and replacement plus dismantling otherwise. The actual source loadout, discounts and live quote can differ. The existing calculator receives zero prior progress. A restored count permits one call to the existing penalty effect. Manufacturer funds are unchanged. |
| Design | **MEASURED** Default branch `master` removed the older event in `bb8a9f1283`. The compatible second set in `886ca85d43:events/wa_eng_events.txt` (`eng_armor.608`) supplies the ten module lists. The design names end in a period. Each starting hull has one upgrade package, so later refits of the same ship are not billed again. |
| Deviations | **MEASURED** The corrected Nelson package retains the base 40.6 cm guns in all three turrets instead of the older 38.1 cm selection (`localisation/replace/afo_naval_l_english.yml:5520–5523`). Effingham uses the Hawkins heavy cruiser package. **DERIVED** These designs model a class upgrade, not each historical alteration. Shropshire's completion was in Australian service. Its event still addresses Britain only. |
| Continuity | **MEASURED** The original .6 replacements entered reserve without saved experience and left the aircraft ashore. **MEASURED** The January 20 follow-up shows new wings on Furious. **ASSUMED** Recovery of organization and crew and preservation of flagship status are unverified. |

| Class | Estimated IC | Class | Estimated IC |
|---|---:|---|---:|
| Queen Elizabeth | 2,829 | Revenge | 2,751 |
| Nelson | 3,187 | Renown | 2,903 |
| Admiral | 3,689 | County | 1,479 |
| Hawkins | 1,245 | York | 1,552 |
| Courageous | 4,151 | Eagle | 3,252 |

## Original owner saves, 2026-12-22 (since overwritten)

**MEASURED** `savegame.py` reports four branches at 1936.1.1.12 in campaign `722752df`, patch 1.20.2.1. The baseline was `refit.hoi4`. Each result below compares independently against that save. All tests used the old launch in Haiti.

| Branch | Observations |
|---|---|
| `refit_test_5.hoi4` and `refit_test_7.hoi4` | **MEASURED** Both preserved all 300 ship IDs, names, hulls, equipment and experience. Neither had a penalty. Nelson #103 moved out of Home Fleet, still British, with organization down from 50 to 20. Rodney #104 retained. |
| `refit_test_6.hoi4` | **MEASURED** Warspite #316 to #2961, Repulse #109 to #2963, Kent #397 to #2965, Furious #102 to #2967. All 50 fitted slots matched the four scripted variants. The other 296 retained their identities and equipment. Both helpers had zero deployed ships in all four saves. |
| Billing | **MEASURED** Only .6 contained `WA_AI_Capital_Ship_cost`, with 113 days remaining. All four saves had 50 installed UK dockyards. **ASSUMED** The effective daily output and exact individual penalty increments were not measured. |
| Personnel | **MEASURED** UK available manpower was 353,513 in baseline, .5 and .7, and 349,612 in .6. Total deployed crews were 74,580 throughout. **DERIVED** The 3,901 difference matches 950 + 950 + 784 + 1,217 crew. The owner accepts this cost. No UK refund or manpower recovery test is required. |
| Helper personnel | **MEASURED** Haiti had 10,726 available before, 9,726 after .5 and .7, and 8,275 after .6. AIU had one in each. **DERIVED** The losses equal the generic crew sizes. This motivates granting crew to AIU at spawn, with a rollback if no ship appeared. |
| Experience and organization | **MEASURED** Warspite had 60 experience and the other three had 20. No replacement has an experience field. Organization also changed on many ships in .7 and .6. **ASSUMED** A control reload is needed before attributing fleet-wide changes to the effects. |
| Air group | **MEASURED** Furious's wings #189-192 retained all 30 aircraft and their experience at airbase #19 in state 120. Her replacement's deck #404 had five empty wings. |
| Errors | **MEASURED** `logs/error.log:19-54` identified missing marker chassis and empty event choices. The 14:08:22 torpedo error preceded the 14:09:54 .5 trigger on the later run. The original Nelson hull uses a slot absent from the unmodified battleship designer layout. |

## Direct AIU launch results, 2026-12-22

**MEASURED** The owner replaced the earlier files with campaign `08682e7f`, checksum `eb48`. Baseline `refit.hoi4` and the three immediate test saves are at 1936-01-01 12:00. `refit_test_6_next_day.hoi4` is at 1936-01-02 08:00, 20 game hours later.

| Check | Result |
|---|---|
| All five saves | **MEASURED** 300 British ships, no helper ships, no deployed marker, level 1 AIU port at 14524. |
| `refit_test_5.hoi4` and `refit_test_7.hoi4` | **MEASURED** No penalty. Every original ship ID, name, design, strength and experience survived. Nelson #103 changed task force under British control. Rodney #104 stayed in Home Fleet. |
| `refit_test_6.hoi4` | **MEASURED** Only Warspite #316 to #2961, Repulse #109 to #2963, Kent #397 to #2965 and Furious #102 to #2967 changed IDs. All 50 fitted modules matched. All four replacements entered British reserve without a saved experience field. The penalty had 113 days left. |
| `refit_test_6_next_day.hoi4` | **MEASURED** Same 300 IDs and designs as .6. The four replacements remained in reserve. The penalty had 112 days left. |
| Furious | **MEASURED** Original deck #386 carried 18 fighters, 10 close-support aircraft and two naval bombers. Wings #189-192 retained all 30 aircraft at Scottish Highlands airbase #19 at both post-test snapshots. Replacement deck #403 remained empty with five wings and 50 slots. The other four carriers retained their aircraft. See the January 20 follow-up below. |
| AIU and Haiti | **MEASURED** .6 and its follow-up contain all four unlocked AIU marker hulls and matching designs. `game.log` shows no change to helper manpower during the exchanges. The current `error.log` contains no marker, hull registration or capital event option warning. |
| Scope | **DERIVED** These console outcomes verify the tested exchanges. A scheduled wartime event with the target sunk and a surviving sister remains to be observed. |

## Furious on January 20

| Check | Evidence |
|---|---|
| Continuation | **MEASURED** `refit_test_6_next_weeks.hoi4` belongs to campaign `08682e7f` with checksum `eb48`. On 1936-01-20 at 07:00, Furious #2967 remained in United Kingdom Reserve fleet 1. |
| Deck #403 | **MEASURED** Wings #315 and #316 held 10 and 8 fighters. Wing #314 had two naval bombers. #317 and #318 remained empty. All five recorded zero experience. **DERIVED** That is 20 of 50 places occupied, with the same fighter and naval bomber counts as before the refit. The wing IDs differ. |
| Fleet comparison | **MEASURED** The five British carriers had 93 fighters and 12 naval bombers both before the refit and on January 20. Carrier close-support aircraft aboard Furious, Courageous, Glorious, Hermes and Eagle went from 10, 20, 20, 10 and 0 to zero on every ship. Wing #191 had all 60 at base #34 in Gloucestershire on January 20. |
| Interpretation | **DERIVED** Removing close-support aircraft was fleet-wide. The snapshots show partial replenishment by January 20, with no evidence of a unique shortfall on Furious relative to her previous fighter and naval bomber counts. The later header changed from BHU to ENG, while the player list still contained only `---`. This is consistent with observer mode. **ASSUMED** The time of replenishment, uninterrupted AI control and individual aircraft identities are unverified. |

## Nelson-class battery evidence

| Question | Finding |
|---|---|
| Calibre | The [Nelson class used nine 16-inch Mark I guns](https://www.navweaps.com/Weapons/WNBR_16-45_mk1.php) in three triple turrets. The 15-inch conversion in the legacy design is historically incorrect. |
| Work performed | [Nelson's service record](https://www.naval-history.net/xGM-Chrono-01BB-HMS_Nelson.htm) lists radar for main battery fire control during the refit completed 20 April 1942. The ship returned to Rosyth for new main gun barrels on 1 April 1944 and left on 8 May. [Rodney's record](https://www.naval-history.net/xGM-Chrono-01BB-HMS_Rodney.htm) reports replacement 16-inch barrels during the February-May 1942 refit. Both ships retained the calibre. |
| Script | **MEASURED** `WA_AI_Capital_Ship_verify_nelson_refit` now matches `ship_hull_heavy.txt:7418-7420` in all three battery slots with `eng_ship_super_heavy_battery_4_x3`. Nelson and Rodney use the same design. A campaign that already created the older shared variant keeps it. |
| Price | **DERIVED** Keeping the original battery avoids three 1,600 IC conversions from `eng_ship_modules.txt`. The scripted estimate drops from 7,987 to 3,187 IC per ship. Both ship orders passed the offline simulation. **ASSUMED** The revised battery and exact penalty duration await an in-game refit of this class. |

## Owner retest after moving ship logic into events

On a disposable fresh 1936 historical AI start, pause in observe and keep Britain under AI control. Reload the baseline between commands. Check the game log and the roster. Record results under `capital-refits` in `WORK.md`.

| Console command | Expected outcome |
|---|---|
| `event wa_test_capital_queue.5 ENG` | **ASSUMED** Missing name. Nelson returns unchanged in identity. Stage 2, zero removals and bills. |
| `event wa_test_capital_queue.7 ENG` | **ASSUMED** Wrong hull. Same rejection result as .5. |
| `event wa_test_capital_queue.6 ENG` | **MEASURED** Fires real one-shot events .306, .301, .308 and .311. Their own reports are enabled for one day. **ASSUMED** Expect four separate successes for Warspite, Repulse, Kent and Furious with stage 2, one removal and one bill each. Check both helpers are empty and fleet totals match each time. Reload afterward. |

## Further campaign checks

| Probe | Expected result to verify |
|---|---|
| Calendar and gates | **ASSUMED** Watch Repulse on 1936-04-30 and both ships on 1936-12-31. Check a human UK, competitive difficulty and a busy DOM separately. No exchange or charge in any excluded case. |
| Wartime | **ASSUMED** Compare a save just before Nelson's date with Nelson sunk and Rodney present against one with Nelson present. Inspect Rodney by ID and check the cost. Repeat with a refitting ship, active combat, a damaged ship, Hood as flagship and a loaded carrier. |

## Offline checks

| Check | Result |
|---|---|
| Source comparison | **MEASURED** Parsed all nine gameplay, registration, state and test files. Verified one empty option per event in all 257 capital events and seven test events. The starting roster in `history/units/ENG_1936_Naval.txt` contains 35 ships in scope. Each of 30 literal names matches its starting hull and one yearly event offset. Nine module lists match the old event exactly. The three Nelson battery slots are the only module changes. The equipment reader required a closing brace in memory for the pre-existing unclosed `01_generic_ship_modules.txt` outer block. That file is unchanged. |
| Simulation | **DERIVED** An in-memory interpreter of the changed effects used 25 dockyards, a 50% penalty, synchronous counts, exact hull deletion, first-eligible fallback and name retention. It passed 30 ships × 18 cases covering normal, absent, no type, wrong hull, flag, difficulty, human owners, no port, no dockyards, occupied helpers and failed moves or creation. All 30 in sequence produced 68,420 IC in charges. Probes .5, .7 and .6 produced zero, zero and four charges. The updated .6 also passed with separate temporary variables and reversed, delayed execution within the same day. Reversing fallback order incorrectly upgraded a sister. This checks script flow only. |
| Repository | **MEASURED** `git diff --check` passed. Both required reviewers cleared the design. `python tools/wa.py check` passed 18 harness and six naval tests but reported existing ledger, engine documentation, constants, layer and template failures. |

## Historical basis for the calendar

Use the principal upgrade that best fits a single legacy design per starting ship. Include work already in progress at game start. A month-only date uses the last day of the game month. A trials, recommissioning or sailing date is a proxy. Suffolk is particularly uncertain. [The cruiser history](https://dokumen.pub/british-heavy-cruisers-193945.html) places the work in 1935–36 while [Navypedia](https://www.navypedia.org/ships/uk/brit_cr_kent.htm) lists 1937. The calendar uses the end of 1936. Dates denote opportunities and do not establish that the historical ships survived in a campaign.

| Event | HMS | Class | Start | Game date | Basis for end | Historical work |
|---|---|---|---|---|---|---|
| 301 | [Repulse](https://www.naval-history.net/xGM-Chrono-02BC-Repulse.htm) | Renown | 1933-04 | 1936-04-30 | Month | Deck armour, AA, hangar and catapult |
| 302 | [Cumberland](https://naval-encyclopedia.com/ww2/uk/county-class-cruisers.php) | County (Kent) | 1935-03 | 1936-07-31 | Month | Belt, lowered quarterdeck and hangar |
| 303 | [Royal Oak](https://www.naval-history.net/xGM-Chrono-01BB-HMS_Royal_Oak.htm) | Revenge | 1934-06 | 1936-08-31 | Recommissioning month | Armour, AA and catapult |
| 304 | [Suffolk](https://dokumen.pub/british-heavy-cruisers-193945.html) | County (Kent) | 1935 | 1936-12-31 | Year, disputed | Lowered quarterdeck, belt and hangar |
| 305 | [Malaya](https://www.historyofwar.org/articles/weapons_HMS_Malaya.html) | Queen Elizabeth | 1934-10 | 1936-12-31 | Month | Deck armour, AA and aircraft facilities |
| 306 | [Warspite](https://hansard.parliament.uk/Commons/1938-02-09/debates/8dcbb689-e0eb-44d2-9c8e-7e3631903e9c/HisMajestySShipWarspite) | Queen Elizabeth | 1934-04 | 1937-06-30 | End of month | New boilers, turbines, bridge and fire control |
| 307 | [Cornwall](https://en.wikipedia.org/wiki/HMS_Cornwall_%2856%29) | County (Kent) | 1936-07 | 1937-12-31 | Month | Belt, AA and hangar |
| 308 | [Kent](https://www.naval-history.net/xGM-Chrono-06CA-HMS_Kent.htm) | County (Kent) | 1937-01 | 1938-05-25 | Recommissioning | Belt, twin 4-inch guns, removal of torpedo tubes |
| 309 | [Effingham](https://www.navypedia.org/ships/uk/brit_cr_hawkins.htm) | Hawkins | 1937 | 1938-06-30 | Month | Conversion to 6-inch guns and updated AA |
| 310 | [Berwick](https://www.perlego.com/book/2444782/county-class-cruisers-pdf) | County (Kent) | 1937-07 | 1938-11-30 | Month | Belt, bridge, twin 4-inch guns and hangar |
| 311 | [Furious](https://en.wikipedia.org/wiki/HMS_Furious_%2847%29) | Courageous | 1939-01 | 1939-05-31 | Month | 5.5-inch guns removed, AA added, flight deck enclosed forward |
| 312 | [Renown](https://www.naval-history.net/xGM-Chrono-02BC-Renown.htm) | Renown | 1936-09 | 1939-08-28 | Recommissioning | Machinery and bridge rebuilt, 4.5-inch dual-purpose guns |
| 313 | [Valiant](https://www.naval-history.net/xGM-Chrono-01BB-HMS_Valiant.htm) | Queen Elizabeth | 1937-03 | 1939-11-25 | Completion | New machinery, bridge and dual-purpose artillery |
| 314 | [Hawkins](https://www.naval-history.net/xGM-Chrono-06CL-Hawkins.htm) | Hawkins | 1939 | 1939-12-23 | Completion | Restored 7.5-inch armament |
| 315 | [Hood](https://en.wikipedia.org/wiki/HMS_Hood) | Admiral | 1940-04-04 | 1940-06-12 | End of yard period | 5.5-inch guns removed and 4-inch AA improved |
| 316 | [London](https://www.naval-history.net/xGM-Chrono-06CA-HMS_London.htm) | County (London) | 1939-03 | 1941-02-12 | Completion | Bridge, funnels, hangars and twin AA mounts |
| 317 | [Queen Elizabeth](https://www.uboat.net/allies/warships/4055.html) | Queen Elizabeth | 1937-08-11 | 1941-02-20 | Departure | Machinery, deck protection and dual-purpose guns |
| 318 | [Exeter](https://naval-history.net/xGM-Chrono-06CA-HMS_Exeter.htm) | York | 1940-02-15 | 1941-03-10 | Recommissioning | Battle repairs, tripod masts, AA and radar |
| 319 | [Royal Sovereign](https://www.naval-history.net/xGM-Chrono-01BB-HMS_Royal_Sovereign.htm) | Revenge | 1941-08 | 1941-10-15 | Departure | First radar suite and close-range AA |
| 320 | [Resolution](https://www.naval-history.net/xGM-Chrono-01BB-HMS_Resolution.htm) | Revenge | 1941-05-12 | 1941-11-24 | Departure | Gun elevation, magazine armour, radar and AA |
| 321 | [Ramillies](https://www.naval-history.net/xGM-Chrono-01BB-HMS_Ramillies.htm) | Revenge | 1941-09 | 1941-11-30 | Window ends | Warning and gunnery radar |
| 322 | [Eagle](https://cicmuseum.org/items/show/48) | Eagle | 1941-11-01 | 1942-01-09 | Completion | Radar and Oerlikon AA |
| 323 | [Frobisher](https://www.naval-history.net/xGM-Chrono-06CL-Frobisher.htm) | Hawkins | 1939-10 | 1942-02-28 | Sea trials month | Restored heavy guns, AA and radar |
| 324 | [Revenge](https://www.naval-history.net/xGM-Chrono-01BB-HMS_Revenge.htm) | Revenge | 1942-02-24 | 1942-03-17 | Trials | Surface search and gunnery radar |
| 325 | [Nelson](https://www.naval-history.net/xGM-Chrono-01BB-HMS_Nelson.htm) | Nelson | 1941-11-24 | 1942-04-20 | Completion | Torpedo damage repaired, Oerlikons added and rockets removed |
| 326 | [Rodney](https://www.naval-history.net/xGM-Chrono-01BB-HMS_Rodney.htm) | Nelson | 1942-02-16 | 1942-05-04 | Departure | Main guns renewed, radar and AA |
| 327 | [Sussex](https://www.naval-history.net/xGM-Chrono-06CA-HMS_Sussex.htm) | County (London) | 1940-09/10 | 1942-08-09 | Return to service | Rebuilt after capsize, radar and close-range AA |
| 328 | [Shropshire](https://www.naval-history.net/xGM-Chrono-06CA-HMS_Shropshire.htm) | County (London) | 1942-11-22 | 1943-06-16 | Trials, Australian service | Twin 4-inch and Oerlikon AA, aircraft facilities removed |
| 329 | [Devonshire](https://www.naval-history.net/xGM-Chrono-06CA-HMS_Devonshire.htm) | County (London) | 1943-05 | 1944-02-28 | Trials month | X turret removed, 20 mm guns and radar |
| 330 | [Norfolk](https://www.naval-history.net/xGM-Chrono-06CA-HMS_Norfolk.htm) | County (Norfolk) | 1944-02 | 1944-11-30 | Month | X turret removed, anti-aircraft guns and radar |

## Other ships reviewed

| HMS | Class | Period | Reason outside the trial |
|---|---|---|---|
| [Barham](https://www.the-weatherings.co.uk/pccship0244.htm) | Queen Elizabeth | 1938 | Torpedo tubes removed and 4-inch AA changed. No precise yard dates found. |
| [Dorsetshire](https://www.combinedfleet.com/CornwallDorsetshireX-RStuart-Adobe.pdf#page=4) | County | 1937 | Interim catapult, AA and director work. No precise yard dates found. |
| [York](https://www.naval-history.net/xGM-Chrono-06CA-HMS_York.htm) | York | Unconfirmed | No comparable dated rebuild identified. |
| [Glorious](https://uboat.net/allies/warships/ship/3252.html) | Courageous | 1940-01 to 1940-03-18 | Undocking at Malta. No comparable change of design identified. |
| [Courageous](https://en.wikipedia.org/wiki/HMS_Courageous_%2850%29) | Courageous | Unconfirmed | No comparable dated rebuild identified before loss. |

**MEASURED** The ships below are absent from the 1936 starting roster in `history/units/ENG_1936_Naval.txt`. Hermes and Unicorn are light carriers in the roster and `events/WA_AI_Capitals.txt` respectively.

| HMS | Class | Start | End or milestone | Principal work |
|---|---|---|---|---|
| [Ark Royal](https://www.naval-history.net/xGM-Chrono-04CV-Ark%20Royal.htm) | Ark Royal | 1940-10-08 | 1940-10-29 departure | Short machinery refit and flight deck barrier |
| [Prince of Wales](https://www.naval-history.net/xGM-Chrono-01BB-HMS_Prince_of_Wales.htm) | King George V | 1941-05-30 | 1941-07-19 departure | Battle repairs and Type 273 radar |
| [King George V](https://www.naval-history.net/xGM-Chrono-01BB-HMS_King_George_V.htm) | King George V | 1944-02-10 | 1944-07-31 departure | Catapult removed, radar and AA |
| [Howe](https://www.naval-history.net/xGM-Chrono-01BB-HMS_Howe.htm) | King George V | 1943-11/12 | 1944-05 | Radar, aircraft facilities removed |
| [Anson](https://www.naval-history.net/xGM-Chrono-01BB-HMS_Anson.htm) | King George V | 1944-06 | 1945-03 recommissioned | Radar, close-range AA and boat stowage |
| [Duke of York](https://www.naval-history.net/xGM-Chrono-01BB-HMS_Duke_of_York.htm) | King George V | 1944-09-19 | 1945-03 | Pacific conversion, radar and AA |
| [Illustrious](https://naval-history.net/xGM-Chrono-04CV-Illustrious.htm) | Illustrious | 1944-09 | 1944-10 | Boiler tubes, aircraft beacon, AA and replenishment equipment |
| [Formidable](https://www.naval-history.net/xGM-Chrono-04CV-Formidable.htm) | Illustrious | 1944-02 | 1944-05 trials | Air and surface warning radar |
| [Victorious](https://www.naval-history.net/xGM-Chrono-04CV-Victorious.htm) | Illustrious | 1943-12 | 1944-02 | Radar upgrade |
| [Indomitable](https://www.naval-history.net/xGM-Chrono-04CV-Indomitable.htm) | Modified Illustrious | 1943-08-31 | 1944-05 | Torpedo damage and American radar |
| [Implacable](https://en.wikipedia.org/wiki/HMS_Implacable_%28R86%29) | Implacable | 1944-12-15 | 1945-03-10 | Light AA strengthened for Pacific service |
| [Indefatigable](https://www.royalnavyresearcharchive.org.uk/BPF-EIF/Ships/INDEFATIGABLE.htm) | Implacable | 1944-09-28 | early 1944-11 | Short Pacific preparation refit |

## What the selectors can distinguish

| Question | Evidence |
|---|---|
| Which build? | **MEASURED** `python tools/wa.py engine` matched the existing local project to HOI4 1.20.2.1, SHA-256 `d4584fdaf6593ca08696715c8fb773a87bde28727c92b6b7f796c9b01aab16fe`. WA revision `e0d747cd32`. Installed documentation takes precedence over drifted copies. Engine references below are local filenames in the Ghidra work folder under `wa_capital_refit/`. |
| Can script order a real refit? | **MEASURED** Installed `documentation/effects_documentation.md` lists new production lines at 1208–1232, design creation at 3070–3099, ship creation at 3258–3277, deletion at 3540–3554 and transfer at 8317–8333. I found no exposed order to refit an existing named ship. The only refitting parameter in that list excludes ships from transfer. WA sets native AI refit consideration in `common/defines/05_defines.lua:1344–1345`. |
| Can a loss log prove a ship survives? | **MEASURED** The installed `common/on_actions/_documentation.md:16,80–81` lists a flagship loss and naval leader combat results. I found no general named-ship loss notification there or named-ship existence test in the installed trigger list. WA's flagship handler is empty in `common/on_actions/04_mtg_on_actions.txt:709–712`. **DERIVED** A launch flag records a launch. It cannot establish current ownership or survival. |
| Does the preferred name have to match? | **MEASURED** `CTransferShip` reads four fields in `1403cfb80.c:15–44`. Its caller `140380a40.c:46–77` uses `1403ba4c0.c:26–86`. The search saves the first eligible type match, checks name length and bytes, and returns immediately on an exact match. If the search ends without one, it returns the saved candidate or nothing. The move can still fail. `140c955d0.c:5–9` and `140c956b0.c:12–26` connect the exclusion to an existing refit line. |
| What if the ship is alive but refitting? | **DERIVED** With `exclude_refitting = yes`, the selector can skip that ship and return a sister or a different generation even in peace. A second attempt can see a different fleet order. The fallback contains no random draw and no hull comparison. See `1403ba4c0.c:44–78`. |
| Can deletion pick a concrete hull? | **MEASURED** `CDestroyShipsEffect` reads equipment and count in `1403cbd40.c:10–23`. It gathers matches in `14035cb00.c:50–68`, then removes up to the count at lines 68–79 and 111–115. The filter in `140383ac0.c:39–47` accepts either of two equalities. `14036af80.c:30–37,113–132` checks the first field against the creation equipment type before separately matching the design name. `140cfabb0.c:579–603` resolves the second field to the shared equipment family. |
| What does this mean for WA? | **DERIVED** The first equality matches the concrete equipment ID. The second matches its archetype (shared hull family). A concrete, non-archetype ID therefore restricts deletion to that hull. No name, module, ship status or variant check appears in the matching loop. WA already uses the broader family in `events/WTT_Britain.txt:147–158`. |
| Can a count check do the same thing? | **MEASURED** Installed `documentation/triggers_documentation.md:4480–4492` and `dynamic_variables_documentation.md:684–688` describe ship counts. `140459650.c:34–55`, `1403f6370.c:21–61` and `14073c800.c:18–39` separate categories, units and families. `14073c9b0.c:25–41` calls `14109bba0.c:13–27` on the grouped records built in `1410989a0.c:22–45`. **DERIVED** A family count cannot certify a specific hull. Check the change in total fleet size around a hull-filtered deletion instead. |

| Mechanism | Local evidence on 1.20.2.1 |
|---|---|
| First eligible ship | **MEASURED** `1403ba4c0.c:26–85` scans from the beginning of the list returned by `1407187e0.c:5–9`. A name match overrides the first eligible ship. |
| Arrival order | **MEASURED** `140380a40.c:73–78` calls `14071bfe0.c:42–48`. Its new-fleet path reaches `140dbfdd0.c:57–59`, `14071a510.c:5–9`, `1407488c0.c:23–50` and `140121fb0.c:12–34`. That path appends the fleet to the same list. |
| Conditions | **ASSUMED** The decoy remains first and eligible, transfers preserve both names exactly, both countries can transfer the ships back, and counts are immediately visible. Run synchronously with isolated helpers. Check every move and stop on unexpected counts. A name reused by a later ship cannot establish the original ship's identity. |
