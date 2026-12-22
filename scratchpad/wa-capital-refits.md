# British capital ship refits

**MEASURED** The UK trial is in `WA_AI_Capitals.301–330`, `WA_KDE_AI_effects.txt` and `WA_AI_Capital_Ship_effects.txt`. Each event is a single opportunity. No retry is queued.

**MEASURED** Both owner runs passed the three console tests before the event refactor. The revised run confirms direct AIU launch in the new test saves. **MEASURED** The January 20 save shows 20 aircraft aboard Furious. **ASSUMED** The revised events and wartime scheduling await in-game verification.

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
| Availability | **MEASURED** Both AI helpers must have empty fleets and controlled ports. The level 1 port in `history/states/1107-Chatham Islands.txt` now sits inside the buildings block for province 14524. AIU launches its own generic marker and supplies its temporary crew. No launch in Haiti. |
| Selection | **MEASURED** Each British refit event sends one candidate to AIU, then repeats the name preference from AIU to Haiti. Both transfers exclude ships undergoing refit. Only an isolated deletion matching the specific British hull in Haiti permits replacement. On rejection the finish effect reunites the pair in Haiti, moves the marker back by name, checks its removal and returns the survivor. It never orders a fleet wipe. |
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
| Calendar and gates | **ASSUMED** Watch Repulse on 1936-04-30 and both ships on 1936-12-31. Check a human UK, competitive difficulty and a busy Haiti separately. No exchange or charge in any excluded case. |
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
