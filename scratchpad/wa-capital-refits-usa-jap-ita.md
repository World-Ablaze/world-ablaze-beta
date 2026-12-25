# Capital ship refits for the United States, Japan and Italy

**DERIVED** The schedule covers 88 named ships, 68 present at the 1936 start and 20 from later launch events. The [British trial](wa-capital-refits.md) documents the two temporary owners and the original save tests. See the [live results](#observer-campaign-fde73f3c) for the first 40 events across all four countries.

| Scope | Evidence |
|---|---|
| Source | **MEASURED** The old fleet replacement events were removed from `master` in `bb8a9f1283`. Its parent `886ca85d43` contains 14 US, 16 Japanese and seven Italian designs in `events/wa_usa_events.txt` (usa_armor.601), `events/wa_jap_events.txt` (jap_armor.602) and `events/wa_ita_events.txt` (ita_armor.602). |
| Eligibility | **DERIVED** Compared each design with the old `history/units/*_ships_*.txt` rosters and the current 1936 fleets and scripted launches. 87 targets had explicit old fleet assignments. Kirishima uses the existing Kongo design because she is a Kongo and has the same Japanese battlecruiser hull. The old replacement roster omitted her. |
| Calendar | **MEASURED** `WA_KDE_AI_effects.txt` queues one event per ship. `WA_KDE_on_actions.txt` runs the 1936 calendar at startup and later calendars on the first monthly pulse of the new year. Dates use zero-based offsets in the game's 365-day year. The scripts do not backfill dates already queued or passed in an existing campaign. |
| Activation | **MEASURED** `WA_AI_Capitals.txt` and `WA_AI_Capital_Ship_begin_refit` require AI control, historical AI difficulty, the existing starting queue flag and working ports. Each event has one opportunity. Wartime damage is not required, even for ships rebuilt after battle damage. |
| Recovery risk | **DERIVED** The owners share AIU and AIZ. War with a helper blocks the exchange. A stranded ship blocks subsequent events across all four navies. The existing fallback-order dependency, possible fleet reassignment, lost crew and carrier wing disruption still apply. |
| Cost | **DERIVED** Industrial cost (IC) follows the UK estimate from `common/units/equipment/`. Take 20% of the hull build cost plus changed modules, using matching conversion cost where available and dismantling plus fitting otherwise. Round once. The existing calculation converts that cost into dockyard penalty days. The charge requires a confirmed replacement. |

## Reading the dates

**DERIVED** Each link identifies the historical source for that row. The listed work describes the historical milestone. The in-game class design represents an upgrade and cannot reproduce every physical alteration. For a ship with several refits, the selection prioritizes the major rebuild or the fitting of equipment represented by the old design. Each ship gets one event.

| Date evidence | Scheduling rule |
|---|---|
| Completion | A dated finish or recommissioning in the source. |
| Undocking, return or photo | A dated end of drydock, return to operations, departure, or photograph after the work. These dates are proxies for the yard's exact completion day. |
| Month, year | Last playable day in the reported month or year. Italy's five 1937 armament upgrades share December 31 for this reason. |
| Estimate | For Northampton use the end of the summer quarter, for Texas use 36 days from September 14, and for Atago use the last date in the reported range. |

## Schedule

**MEASURED** Event numbers, ship names and dates are from `WA_AI_Capitals.txt` and `WA_KDE_AI_effects.txt`. Class names in the tables refer to the WA hull. **DERIVED** Prices below are the fitted designs' conversion costs. Dates marked as proxies or estimates carry only the precision of their sources.

### United States

| Event | Ship and source | WA class | Scheduled day | Date evidence | IC | Historical work |
|---|---|---|---|---|---:|---|
| .401 | [USS Northampton](https://www.ibiblio.org/hyperwar/OnlineLibrary/photos/weap-sen/radar/us/cxam.htm) | Pensacola | 1940-09-30 | Estimate | 1,290 | CXAM radar during summer, end of quarter used |
| .402 | [USS Yorktown](https://en.wikipedia.org/wiki/CXAM_radar) | Yorktown | 1940-09-30 | Month | 3,719 | CXAM radar by the beginning of October |
| .403 | [USS Houston](https://en.wikipedia.org/wiki/USS_Houston_%28CA-30%29) | Pensacola | 1940-10-31 | Month | 1,170 | Final stateside refit with 1.1-inch mount |
| .404 | [USS Arizona](https://en.wikipedia.org/wiki/USS_Arizona) | Pennsylvania | 1941-01-31 | Month | 1,980 | Puget Sound overhaul, radar foundation only |
| .405 | [USS Oklahoma](https://www.navsource.net/archives/01/37a.htm) | New York | 1941-02-28 | Month | 1,820 | Air-defence control station and consolidated directors |
| .406 | [USS Astoria](https://en.wikipedia.org/wiki/USS_Astoria_%28CA-34%29) | New Orleans | 1941-07-11 | Completion | 1,200 | New 1.1-inch mounts and provision for radar |
| .407 | [USS Wasp](https://www.navsource.net/archives/02/07.htm) | Wasp | 1942-01-08 | Photo | 3,010 | Norfolk overhaul with search radar |
| .408 | [USS Lexington](https://www.history.navy.mil/browse-by-topic/ships/aircraft-carriers/uss-lexington.html) | Lexington | 1942-04-15 | Return | 5,200 | First sortie after removal of the 8-inch turrets and added 1.1-inch guns |
| .409 | [USS Saratoga](https://www.history.navy.mil/research/histories/ship-histories/danfs/s/saratoga-v.html) | Lexington | 1942-05-22 | Return | 5,510 | Puget Sound rebuild after torpedo damage, 5-inch twins replace 8-inch guns |
| .410 | [USS Quincy](https://en.wikipedia.org/wiki/USS_Quincy_%28CA-39%29) | New Orleans | 1942-05-31 | Month | 1,320 | New York overhaul, 1.1-inch guns visible on 29 May |
| .411 | [USS New Mexico](https://en.wikipedia.org/wiki/USS_New_Mexico_%28BB-40%29) | New Mexico | 1942-08-01 | Completion | 3,114 | Reduced casemate battery for more anti-aircraft guns |
| .412 | [USS New York](https://www.history.navy.mil/content/history/nhhc/research/histories/ship-histories/danfs/n/new-york-v.html) | New York | 1942-08-12 | Return | 2,804 | Departed Norfolk with 40 mm and 20 mm defences |
| .413 | [USS Nevada](https://en.wikipedia.org/wiki/USS_Nevada_%28BB-36%29) | New York | 1942-10-31 | Month | 2,804 | Puget Sound rebuild after Pearl Harbor |
| .414 | [USS Chicago](https://www.history.navy.mil/content/history/nhhc/research/histories/ship-histories/danfs/c/chicago-ii.html) | Pensacola | 1942-12-20 | Completion | 1,530 | Mare Island battle repairs and overhaul |
| .415 | [USS Pennsylvania](https://www.history.navy.mil/content/history/nhhc/research/histories/ship-histories/danfs/p/pennsylvania-ii.html) | Pennsylvania | 1943-01-12 | Undocking | 2,970 | Bethlehem Steel modernization, secondary guns and air defence |
| .416 | [USS Tennessee](https://www.history.navy.mil/research/histories/ship-histories/danfs/t/tennessee-bb-43-v.html) | New Mexico | 1943-05-07 | Completion | 3,114 | New superstructure, bulges, air defence and fire control |
| .417 | [USS New Orleans](https://www.history.navy.mil/our-collections/photography/numerical-list-of-images/nhhc-series/nh-series/NH-97000/NH-97847.html) | New Orleans | 1943-07-30 | Photo | 1,560 | Puget Sound reconstruction after loss of bow |
| .418 | [USS Minneapolis](https://www.history.navy.mil/content/history/nhhc/our-collections/photography/numerical-list-of-images/nara-series/19-n/19-N-50000/19-N-51998.html) | New Orleans | 1943-08-30 | Photo | 1,560 | Rebuilt bow, search radar and new air defence |
| .419 | [USS Chester](https://www.history.navy.mil/our-collections/photography/numerical-list-of-images/nara-series/19-n/19-N-50000/19-N-54656.html) | Pensacola | 1943-10-02 | Photo | 1,530 | Torpedo repairs and Mare Island overhaul |
| .420 | [USS Enterprise](https://navsource.net/archives/02/06a.htm) | Yorktown | 1943-10-21 | Photo | 4,405 | Post-overhaul record, new air defence and bulge |
| .421 | [USS Pensacola](https://www.ibiblio.org/hyperwar/USN/WarDamageReports/WarDamageReportCA24-CA33/WarDamageReportCA24-CA33.html) | Pensacola | 1943-10-31 | Month | 1,530 | Return to service after torpedo damage and modernization |
| .422 | [USS Louisville](https://en.wikipedia.org/wiki/USS_Louisville_%28CA-28%29) | Pensacola | 1943-12-24 | Completion | 1,530 | Reduced masts, machinery overhaul and alterations |
| .423 | [USS California](https://www.history.navy.mil/content/history/nhhc/research/histories/ship-histories/danfs/c/california-v.html) | New Mexico | 1944-01-31 | Completion | 3,114 | Completion of Pearl Harbor reconstruction |
| .424 | [USS Tuscaloosa](https://www.history.navy.mil/research/histories/ship-histories/danfs/t/tuscaloosa-i.html) | New Orleans | 1944-02-28 | Month | 1,560 | New York overhaul before European landings |
| .425 | [USS Washington](https://www.navsource.net/archives/01/56a.htm) | North Carolina | 1944-04-29 | Photo | 3,792 | Refit and new bow after collision with Indiana |
| .426 | [USS Salt Lake City](https://www.navsource.net/archives/04/025/04025.htm) | Pensacola | 1944-06-27 | Completion | 1,530 | Mare Island overhaul |
| .427 | [USS West Virginia](https://www.history.navy.mil/our-collections/photography/us-navy-ships/battleships/west-virginia-bb-48/19-N-68376.html) | Colorado | 1944-07-02 | Photo | 3,070 | Post-reconstruction record at Puget Sound |
| .428 | [USS Ranger](https://www.history.navy.mil/research/histories/ship-histories/danfs/r/ranger-ix.html) | Ranger | 1944-07-11 | Return | 3,493 | Strengthened deck, catapults and new radar |
| .429 | [USS Massachusetts](https://www.navsource.net/archives/01/59a.htm) | South Dakota | 1944-07-11 | Photo | 3,546 | Overhaul and gun relining at Puget Sound |
| .430 | [USS Mississippi](https://project-legacy.org/vessels/uss-mississippi-bb-41) | New Mexico | 1944-07-16 | Return | 3,114 | Enlarged secondary battery at Puget Sound |
| .431 | [USS South Dakota](https://www.navsource.net/archives/01/57a.htm) | South Dakota | 1944-08-21 | Photo | 3,546 | Puget Sound refit after Philippine Sea damage |
| .432 | [USS Portland](https://en.wikipedia.org/wiki/USS_Portland_%28CA-33%29) | Portland | 1944-08-31 | Month | 1,560 | Mare Island overhaul before Peleliu |
| .433 | [USS North Carolina](https://www.navsource.net/archives/01/55a.htm) | North Carolina | 1944-09-24 | Photo | 3,792 | New screws, fire control and anti-aircraft improvements |
| .434 | [USS Colorado](https://www.navsource.net/archives/01/45a.htm) | Colorado | 1944-10-02 | Photo | 3,070 | Puget Sound trials after battle repairs |
| .435 | [USS San Francisco](https://www.history.navy.mil/research/histories/ship-histories/danfs/s/san-francisco-ii.html) | New Orleans | 1944-10-13 | Photo | 1,560 | Mare Island overhaul |
| .436 | [USS Texas](https://www.navsource.net/archives/01/35a.htm) | New York | 1944-10-20 | Estimate | 2,804 | 36 days from 14 September, guns replaced for Pacific service |
| .437 | [USS Indiana](https://en.wikipedia.org/wiki/USS_Indiana_%28BB-58%29) | South Dakota | 1944-11-30 | Completion | 3,546 | Puget Sound overhaul before sea trials |
| .438 | [USS Indianapolis](https://www.ibiblio.org/hyperwar/OnlineLibrary/photos/sh-usn/usnsh-i/ca35-e.htm) | Portland | 1944-12-07 | Photo | 1,560 | Mare Island overhaul and new gun director |
| .439 | [USS Idaho](https://www.navsource.net/archives/01/42a.htm) | New Mexico | 1945-01-01 | Completion | 3,114 | Rearmed with ten enclosed 5-inch guns |
| .440 | [USS Wichita](https://en.wikipedia.org/wiki/USS_Wichita_%28CA-45%29) | Wichita | 1945-02-08 | Completion | 1,332 | Shaft repairs and alterations at Puget Sound |
| .441 | [USS Alabama](https://en.wikipedia.org/wiki/USS_Alabama_%28BB-60%29) | South Dakota | 1945-03-17 | Completion | 3,546 | Puget Sound overhaul and additional repairs after undocking |
| .442 | [USS Maryland](https://www.history.navy.mil/content/history/nhhc/our-collections/photography/us-navy-ships/battleships/maryland-bb-46.html) | Colorado | 1945-08-05 | Photo | 3,070 | Puget Sound final wartime overhaul |

### Japan

| Event | Ship and source | WA class | Scheduled day | Date evidence | IC | Historical work |
|---|---|---|---|---|---:|---|
| .501 | [Kirishima](https://www.combinedfleet.com/Kirishima.htm) | Kongo | 1936-06-08 | Completion | 2,184 | Second reconstruction, machinery and protection |
| .502 | [Hyuga](https://www.combinedfleet.com/Hyuga.htm) | Ise | 1936-09-07 | Completion | 2,850 | Recommissioned after modernization, before aviation conversion |
| .503 | [Mutsu](https://www.combinedfleet.com/Mutsu.htm) | Nagato | 1936-09-30 | Completion | 2,792 | Reconstruction, protection and machinery |
| .504 | [Ise](https://www.combinedfleet.com/Ise.htm) | Ise | 1937-03-23 | Completion | 2,850 | Returned as a gun battleship, before aviation conversion |
| .505 | [Kako](https://www.combinedfleet.com/kako_t.htm) | Furutaka | 1937-12-27 | Completion | 962 | Twin-turret rebuild and improved air defence |
| .506 | [Akagi](https://www.combinedfleet.com/Akagi.htm) | Akagi | 1938-08-31 | Completion | 4,645 | One continuous flight deck and revised island |
| .507 | [Furutaka](https://www.combinedfleet.com/furuta_t.htm) | Furutaka | 1939-04-30 | Completion | 962 | Twin-turret rebuild and improved air defence |
| .508 | [Suzuya](https://www.combinedfleet.com/suzuya_t.htm) | Mogami | 1939-09-30 | Completion | 2,902 | Five twin 203 mm mounts replace five triple 155 mm mounts |
| .509 | [Kumano](https://www.combinedfleet.com/kumano_t.htm) | Mogami | 1939-10-20 | Completion | 2,902 | Same 203 mm conversion |
| .510 | [Mogami](https://www7a.biglobe.ne.jp/~kure_chin/data/dock/ca/mogami.html) | Mogami | 1940-05-01 | Return | 2,902 | Returned to service after 203 mm rearmament |
| .511 | [Mikuma](https://studiadesecuritate.uken.krakow.pl/wp-content/uploads/sites/43/2024/04/Jastrz%C4%99bski.pdf#page=23) | Mogami | 1940-05-01 | Return | 2,902 | Returned to service after 203 mm rearmament |
| .512 | [Kinugasa](https://www.combinedfleet.com/kinugasa_t.htm) | Aoba | 1940-10-30 | Completion | 938 | Modernized anti-aircraft and torpedo batteries |
| .513 | [Kaga](https://www.combinedfleet.com/kaga.htm) | Kaga | 1940-11-18 | Completion | 4,369 | Flight deck enlarged and strengthened |
| .514 | [Shokaku](https://www.combinedfleet.com/shokaku.htm) | Shokaku | 1942-06-27 | Completion | 4,402 | Coral Sea repairs and early Type 21 radar |
| .515 | [Kongo](https://www.combinedfleet.com/kongo.htm) | Kongo | 1942-08-21 | Return | 2,500 | Returned to training after Type 21 radar installation |
| .516 | [Zuikaku](https://www.combinedfleet.com/Zuikak.htm) | Shokaku | 1942-12-31 | Return | 4,402 | Departure from Yokosuka, source uncertain about radar installation |
| .517 | [Chikuma](https://www.combinedfleet.com/chikuma_t.htm) | Tone | 1943-02-27 | Completion | 1,902 | Type 21 radar and two more twin 25 mm mounts |
| .518 | [Tone](https://www.combinedfleet.com/tone_t.htm) | Tone | 1943-03-16 | Return | 1,902 | Departed Maizuru after matching radar and gun upgrade |
| .519 | [Haruna](https://www.combinedfleet.com/haruna.htm) | Kongo | 1943-04-01 | Completion | 2,500 | Radar, bridge and fire-control work |
| .520 | [Ashigara](https://www.combinedfleet.com/ashigara_t.htm) | Myoko | 1943-05-10 | Return | 1,939 | Departed Sasebo after radar refit |
| .521 | [Nagato](https://www.combinedfleet.com/nagatrom.htm) | Nagato | 1943-06-06 | Undocking | 3,540 | Type 21 radar and twin 25 mm guns |
| .522 | [Myoko](https://www.combinedfleet.com/myoko_t.htm) | Myoko | 1943-07-18 | Completion | 1,939 | Radar and four twin 25 mm mounts |
| .523 | [Haguro](https://www.combinedfleet.com/haguro_t.htm) | Myoko | 1943-07-18 | Completion | 1,939 | Same Sasebo refit as Myoko |
| .524 | [Fuso](https://www.combinedfleet.com/Fuso.htm) | Fuso | 1943-07-24 | Undocking | 3,082 | Radar installation and air defence |
| .525 | [Yamashiro](https://www.combinedfleet.com/Yamashiro.htm) | Fuso | 1943-08-28 | Return | 3,082 | Type 21 radar and return to Hashirajima |
| .526 | [Nachi](https://www.combinedfleet.com/nachi_t.htm) | Myoko | 1943-09-06 | Return | 1,939 | Departure after experimental Type 21 fitting |
| .527 | [Maya](https://www.combinedfleet.com/maya_t.htm) | Takao | 1943-09-06 | Undocking | 1,118 | Final undocking after added 25 mm twins, before losing turret 3 |
| .528 | [Chokai](https://www.combinedfleet.com/chokai_t.htm) | Takao | 1943-09-11 | Undocking | 2,147 | Radar, 25 mm mounts and steering repairs |
| .529 | [Aoba](https://www.combinedfleet.com/aoba_t.htm) | Aoba | 1943-11-24 | Completion | 1,835 | Restored third turret, added radar and anti-aircraft guns |
| .530 | [Atago](https://www.combinedfleet.com/atago_t.htm) | Takao | 1943-12-30 | Estimate | 2,547 | Radar and eight single 25 mm guns, reported 26–30 December |
| .531 | [Takao](https://www.combinedfleet.com/takao_t.htm) | Takao | 1944-01-18 | Completion | 2,547 | Radar and light anti-aircraft additions |
| .532 | [Yamato](https://www.combinedfleet.com/yamato.htm) | Yamato | 1944-03-18 | Undocking | 4,973 | Beam 155 mm turrets replaced by anti-aircraft mounts |
| .533 | [Musashi](https://www.combinedfleet.com/musashi.htm) | Yamato | 1944-04-27 | Undocking | 4,973 | Removed beam turrets, added radar and 25 mm guns |

### Italy

| Event | Ship and source | WA class | Scheduled day | Date evidence | IC | Historical work |
|---|---|---|---|---|---:|---|
| .601 | [RI Zara](https://www.navypedia.org/ships/italy/it_cr_Zara.htm) | Zara | 1937-12-31 | Year | 1,184 | New 37 mm and 13.2 mm anti-aircraft batteries |
| .602 | [RI Gorizia](https://www.navypedia.org/ships/italy/it_cr_Zara.htm) | Zara | 1937-12-31 | Year | 1,184 | Same class-wide anti-aircraft change |
| .603 | [RI Fiume](https://www.navypedia.org/ships/italy/it_cr_Zara.htm) | Zara | 1937-12-31 | Year | 1,184 | Same class-wide anti-aircraft change |
| .604 | [RI Pola](https://www.navypedia.org/ships/italy/it_cr_Zara.htm) | Zara | 1937-12-31 | Year | 1,184 | Same class-wide anti-aircraft change |
| .605 | [RI Bolzano](https://www.navypedia.org/ships/italy/it_cr_Bolzano.htm) | Bolzano | 1937-12-31 | Year | 1,306 | Replaced aft 100 mm mounts and 40 mm guns with 37 mm twins |
| .606 | [RI San Giorgio](https://www.naviecapitani.it/gallerie%20navi/navi%20militari%20storiche/schede%20navi/S/San%20Giorgio/San%20Giorgio%201938.htm) | San Giorgio | 1938-12-31 | Year | 950 | Training ship conversion and air defence |
| .607 | [RI Trento](https://en.wikipedia.org/wiki/Italian_cruiser_Trento) | Trento | 1939-12-31 | Month | 1,146 | Oct–Dec yard period for armament changes and funnel caps |
| .608 | [RI Trieste](https://en.wikipedia.org/wiki/Italian_cruiser_Trieste) | Trento | 1939-12-31 | Month | 1,146 | Oct–Dec yard period for armament changes and funnel caps |
| .609 | [RN Caio Duilio](https://en.wikipedia.org/wiki/Italian_battleship_Duilio) | Andrea Doria | 1940-07-15 | Completion | 7,811 | Recommissioned with rebored 320 mm guns and new secondary battery |
| .610 | [RN Andrea Doria](https://en.wikipedia.org/wiki/Italian_battleship_Andrea_Doria) | Andrea Doria | 1940-10-26 | Return | 7,811 | Rejoined fleet after same 320 mm rebuild |
| .611 | [RN Littorio](https://www.marinai.it/comunica/roma/roma/radar.pdf#page=13) | Littorio | 1942-09-30 | Month | 2,847 | EC 3 ter radar in operation after prototype work |
| .612 | [RN Vittorio Veneto](https://www.navypedia.org/ships/italy/it_bb_vittorio_veneto.htm) | Littorio | 1943-06-30 | Month | 2,847 | EC 3 ter radar |
| .613 | [RN Roma](https://www.navypedia.org/ships/italy/it_bb_vittorio_veneto.htm) | Littorio | 1943-08-31 | Month | 2,847 | EC 3 ter radar |

## Design review

| Area | Decision and limits |
|---|---|
| New York and Mogami | **MEASURED** The old New York secondary slot 5 rejected six quadruple mounts in `ship_hull_heavy.txt`. The new design uses two there and four in the anti-aircraft slot, matching the [24 Bofors guns](https://www.history.navy.mil/content/history/nhhc/research/histories/ship-histories/danfs/n/new-york-v.html). Mogami slot 2 now uses the group 2 quadruple launcher allowed in `ship_hull_heavy_cruiser.txt`. The Japanese national focus uses that same launcher. |
| Main batteries | **MEASURED** The only changes relative to WA starting main batteries are the [Mogami conversion](https://www.navypedia.org/ships/japan/jap_cr_mogami.htm) from 155 to 203 mm and the [Doria reconstruction](https://www.navypedia.org/ships/italy/it_bb_duilio.htm) from 305 to 320 mm. **DERIVED** These two changes represent actual rearmament. All other designs preserve their original main battery modules. |
| Machinery and protection | **MEASURED** The old South Dakota equipment would replace the current engine and reduce armour from 440/210 to 320/180. The new design keeps both. All loaded designs retain their base machinery, protection and carrier capacity. The Littorio design keeps its omitted sixth anti-aircraft slot. Doria loses the old catapult. |
| US guns and radar | **MEASURED** [Pennsylvania](https://www.navypedia.org/ships/usa/us_bb_pennsylvania.htm) and [South Dakota](https://www.navypedia.org/ships/usa/us_bb_sdakota.htm) use the mod's 20 mm modules in place of the old .50-calibre groups. Early US versions omit later Bofors mounts, use period 1.1-inch mounts where appropriate, and omit radar on Houston, Astoria, Arizona and Oklahoma. Arizona and Oklahoma receive only the old design's fire-control improvement. The [early radar record](https://www.ibiblio.org/hyperwar/OnlineLibrary/photos/weap-sen/radar/us/cxam.htm) supports the 1940 installations. |
| US carriers | **DERIVED** The source kept 8-inch turrets on both [Lexington](https://en.wikipedia.org/wiki/USS_Lexington_%28CV-2%29) and [Saratoga](https://www.navsource.net/archives/02/03a.htm). The new fits remove them. Saratoga has four twin 5-inch mounts and eight singles. Lexington's mandatory twin slot means her twelve 5-inch guns use two twins and eight singles as an approximation. Wasp and Yorktown get early electronics. |
| Japanese cruisers | **MEASURED** Japanese heavy cruisers use the heavy-cruiser name group and Wichita uses the spelling of its current hull. Maya and Chokai keep their original torpedo capacity. **DERIVED** Maya's 1943 work avoids applying a five-turret design to her [four-turret 1944 conversion](https://www.combinedfleet.com/maya_t.htm). Furutaka and Kako have six mandatory single-gun slots. The [actual three twins](https://www.combinedfleet.com/furuta_t.htm) are represented by the same six guns in the existing layout. |
| Timing | **MEASURED** Early Japanese versions omit radar, as does Maya's 1943 fit. Italy gets radar only on the Littorio class. **DERIVED** For Littorio the [Italian radar history](https://www.marinai.it/comunica/roma/roma/radar.pdf#page=13) places operational equipment in September 1942. [Navypedia](https://www.navypedia.org/ships/italy/it_bb_vittorio_veneto.htm) describes earlier work in spring. Roma's August date also has a June alternative. |
| Class limits | **DERIVED** Several historical classes use one WA hull. Nevada and Oklahoma use New York. Tennessee and California use New Mexico. The Northampton group uses Pensacola. The base secondary armament, turret layouts, armour and light gun counts can differ from the real ships. Radar and fire control represent broad capability levels. No individual hulls or new technology were added. |

## Deliberate omissions

| Ships | Reason |
|---|---|
| USS Arkansas | **DERIVED** The old replacement assigned New York. The current hull requires five twin 14-inch batteries, incompatible with [Arkansas's twelve 12-inch guns](https://en.wikipedia.org/wiki/USS_Arkansas_%28BB-33%29). Reusing it would repeat the calibre problem. |
| USS Wyoming, Augusta and Hornet | **MEASURED** No matching individual replacement in the old US roster for these hulls. Wyoming and Augusta share other classes' equipment in today's fleet. The old Hornet entry is a later carrier. |
| USS Vincennes | **MEASURED** The old roster included the heavy cruiser. There is no corresponding heavy cruiser in the current starting roster or capital launches. |
| Hiei, Conte di Cavour and Giulio Cesare | **MEASURED** The Japanese focus and events .225, .117 and .118 already introduce them on the rebuild dates or in the rebuild months. **DERIVED** Charging those rebuilds again would duplicate their cost. The legacy Cavour design also downgrades deck armour and reverts to older casemate guns. |
| Soryu and Hiryu | **DERIVED** [Soryu's record](https://www.combinedfleet.com/soryu.htm) shows minor maintenance before Midway. [Hiryu's](https://www.combinedfleet.com/hiryu.htm) records docking, with no matching radar upgrade. Radar is the only design change on Hiryu. No supported major refit matching those packages was found before either ship sank. |
| No. 111, Shinano, Impero and other hulls | **DERIVED** No historical completion as a matching capital ship with that refit. The starting Japanese old armoured cruisers and later US classes also lack corresponding replacement designs. No carrier conversion is scripted. |

## Observer campaign fde73f3c

**MEASURED** Local BHU observer, WA Beta GITHUB, build 1.20.2.1.0f3f (92f9), DLC mask 519679. The save ID is `fde73f3c-6a35-4557-9648-a8aa9bc0d3ce`. The local capital ship files were saved before the game launched from a working tree based on `ca04d55071`. New event IDs, ships and designs in the saves identify the extension.

| Check | Evidence |
|---|---|
| Calendar and fleet | **MEASURED** Through November 1, 1940, all 40 due events were in `fired_event_names`. New ship histories match the day and name. The saved equipment matches all 541 installed module slots across 15 UK, 12 Japanese, ten Italian and three US ships. |
| Winter groups | **MEASURED** All five Italian ships scheduled for December 31, 1937 and both on December 31, 1939 were replaced. The first group had 114 penalty days on December 1 and 124 on January 1. **DERIVED** The group added 41 days after 31 elapsed, consistent with charging all five during an active penalty. |
| May conversions | **MEASURED** The April and May copies, taken at 02:00, show Mogami and Mikuma changing from equipment 1652 to 3924 on the same hull. All five triple 155 mm mounts on each became twin Type 3 Mod 2 mounts. Suzuya and Kumano retained design 3924. Japan had 37 capitals in both saves. Japan's active penalty changed from 20 days to 27. **DERIVED** The previous penalty expired before May 1. |
| Wartime charges | **DERIVED** Britain went from 318 to 301 to 276 days on November 1, December 1 and January 1, implying +13 days for Valiant and +6 for Hawkins. The monthly Japanese timers show +10 for Kako, +46 for Akagi, +15 for Suzuya and +15 for Kumano. Overlapping construction and short penalties prevent isolating every charge. |
| Air groups | **MEASURED** Akagi went from 90/90 to 0/90 immediately after her August 1938 refit. In March 1940, her original wing #287 held 91 B4Ys in Kanto. No free B4Y or B5N stock was recorded. In May only five bombers were aboard. Kaga and Soryu were full in February but newly built Hiryu, Shokaku and Zuikaku also had nearly empty decks. Furious went from 29/50 to 29/50 on replacement wings with zero experience, then 35/50 by May. **DERIVED** Reassembly of the air group failed on Akagi. These saves do not isolate the reason for the slow recovery. |
| Other launches | **MEASURED** `error.log:217,270,816` records missing variants for Bismarck, Tirpitz and Hiei on February 14 and April 1, 1939 and January 31, 1940. These are the existing construction events .2, .3 and .225. |
| Germany | **MEASURED** No `ger_battleship_3` in the German technology records around either event. No hull 3 equipment or either ship in May 1940. February through May 1939 penalty days were 1, 355, 661, 631. **DERIVED** `naval_ger.txt:2904-2964` requires battleship research eligibility. `WA_AI_RESEARCH_naval.txt:65-75` and `WA_AI_CONFIG.txt:452-482` exclude Germany from that route. The two construction events in `WA_AI_Capitals.txt:143-188` call the penalty before creation, billing 48,322 IC combined. |
| Rotation | **MEASURED** January through March 1940 autosave renames failed in `error.log` while the campaign report was reading live autosaves. The December, January and February snapshots were observed before being overwritten. April through November rotated successfully. **DERIVED** File locks from the concurrent reads may have interfered. Subsequent checks used separate copies made with rename sharing enabled. The campaign digest covers only May 1938 through November 1939. |
| Hiei | **MEASURED** The May save contains .225 in the fired events but only Kongo #1908, Haruna #1777 and Kirishima #3055 among Japan's battlecruisers. The hull record has an obsolete base frame and the Kirishima refit variant. The campaign's .225 omitted a variant name. **DERIVED** The January penalty increase of 18 days is consistent with Hiei's attempted launch. **DERIVED** The exact name check in build 1.20.2.1 (`14036af80.c:113-182`) rejects the empty design name before ship naming. The April save retains both the original Kongo hull and the Kirishima refit. |
| Italy | **MEASURED** RN Caio Duilio #1054 became #4979 on July 15. All 14 fitted slots matched, including the ten 320 mm guns in two triple and two twin mounts. All other 14 Italian capital IDs and equipment remained unchanged. The July and August penalties were 88 and 101 days. **DERIVED** 44 days were added across the interval. |
| Hood and losses | **MEASURED** Hood #108 became #4931 on June 12. All 16 installed slots matched. Britain went from 481 days on June 1 to 462 on July 1. **DERIVED** This adds 11 days. **MEASURED** Battle #37505 recorded the losses of Royal Sovereign, Queen Elizabeth and Ramillies on June 20–22. Battle #38286 recorded Courageous and Furious sunk June 28. **DERIVED** The February 20, October 15 and November 30, 1941 events can test absent names. |
| US pair | **MEASURED** September and October 1940 had 42 US capitals. Only Northampton and Yorktown changed IDs, with all 23 fitted slots matching. The penalty went from 147 to 134 days. **DERIVED** The two launches added 17 days in aggregate. **MEASURED** Yorktown went from 30/90 aircraft on September 1 to nine empty wings on October 1. The old wings #328 and #330 were ashore at Los Angeles with one fighter and 30 bombers. Akagi now had 20/90 aircraft and her former wing #287 had 93 bombers in Kanto. |
| October refits | **MEASURED** October 1 to November 1. Houston, Kinugasa and Andrea Doria matched all 38 slots. All same-hull sisters retained their IDs and equipment. US penalty 134 to 107, Italian 40 to 53, Japanese 70 to 174. **DERIVED** These changes imply +4, +44 and +135 days respectively. The last figure includes Musashi's launch. |
| Air group follow-up | **MEASURED** November 1. Yorktown had one bomber out of 90 spaces. Her original bomber wing #330 held 37 ashore in western Pennsylvania and fighter wing #328 had one in Los Angeles. No free matching TBD or F2A stock recorded. Akagi had 22/90 aircraft. Wing #287 retained 93 bombers in Kanto. **DERIVED** The replacement hulls did not recover those operational wings. This is a material risk for scheduled carrier refits. |
| Cleanup | **MEASURED** In 58 monthly observations from February 1936 through November 1940 AIU and Haiti had empty fleets and no residual access or docking rights with the four owners. The monthly observations cannot show every intermediate transfer or exclude momentary access changes. |

### Individual replacements

**MEASURED** The monthly saves record the following original and replacement ship IDs. Dates come from each replacement’s saved ship history.

| Event | Date | Ship | ID change |
|---|---|---|---|
| .301 | 1936-04-30 | HMS Repulse | 109 → 3028 |
| .302 | 1936-07-31 | HMS Cumberland | 385 → 3242 |
| .303 | 1936-08-31 | HMS Royal Oak | 105 → 3262 |
| .304 | 1936-12-31 | HMS Suffolk | 250 → 3345 |
| .305 | 1936-12-31 | HMS Malaya | 318 → 3343 |
| .306 | 1937-06-30 | HMS Warspite | 316 → 3469 |
| .307 | 1937-12-31 | HMS Cornwall | 398 → 3621 |
| .308 | 1938-05-25 | HMS Kent | 397 → 3769 |
| .309 | 1938-06-30 | HMS Effingham | 224 → 3803 |
| .310 | 1938-11-30 | HMS Berwick | 374 → 3952 |
| .311 | 1939-05-31 | HMS Furious | 102 → 4191 |
| .312 | 1939-08-28 | HMS Renown | 110 → 4287 |
| .313 | 1939-11-25 | HMS Valiant | 153 → 4511 |
| .314 | 1939-12-23 | HMS Hawkins | 155 → 4569 |
| .315 | 1940-06-12 | HMS Hood | 108 → 4931 |
| .401 | 1940-09-30 | USS Northampton | 2226 → 5077 |
| .402 | 1940-09-30 | USS Yorktown | 3014 → 5075 |
| .403 | 1940-10-31 | USS Houston | 2227 → 5144 |
| .501 | 1936-06-08 | Kirishima | 1909 → 3055 |
| .502 | 1936-09-07 | Hyuga | 1968 → 3271 |
| .503 | 1936-09-30 | Mutsu | 1845 → 3288 |
| .504 | 1937-03-23 | Ise | 1967 → 3408 |
| .505 | 1937-12-27 | Kako | 1973 → 3613 |
| .506 | 1938-08-31 | Akagi | 1910 → 3855 |
| .507 | 1939-04-30 | Furutaka | 1972 → 4156 |
| .508 | 1939-09-30 | Suzuya | 1971 → 4374 |
| .509 | 1939-10-20 | Kumano | 3305 → 4430 |
| .510 | 1940-05-01 | Mogami | 1969 → 4846 |
| .511 | 1940-05-01 | Mikuma | 1970 → 4848 |
| .512 | 1940-10-30 | Kinugasa | 1872 → 5141 |
| .601 | 1937-12-31 | RI Zara | 1056 → 3625 |
| .602 | 1937-12-31 | RI Gorizia | 1057 → 3627 |
| .603 | 1937-12-31 | RI Fiume | 1058 → 3629 |
| .604 | 1937-12-31 | RI Pola | 1105 → 3631 |
| .605 | 1937-12-31 | RI Bolzano | 1108 → 3623 |
| .606 | 1938-12-31 | RI San Giorgio | 1063 → 3997 |
| .607 | 1939-12-31 | RI Trento | 1109 → 4577 |
| .608 | 1939-12-31 | RI Trieste | 1110 → 4579 |
| .609 | 1940-07-15 | RN Caio Duilio | 1054 → 4979 |
| .610 | 1940-10-26 | RN Andrea Doria | 1055 → 5103 |

## Historical Hard pairs

| Rule | Evidence |
|---|---|
| Launch | **MEASURED** Each new build in `events/WA_AI_Capitals.txt` calls `WA_AI_Capital_Ship_prepare_spawn_ship` once. Only `WA_AI_DIFFICULTY_is_historical_hard` adds another ship with the same hull and design. The manufacturer also receives just one award. |
| Names | **DERIVED** The 227 events have 454 distinct scripted names. 216 copies add II. The first Ark Royal, Yorktown, Wasp, Hornet and Princeton add the class in parentheses before II to distinguish them from the later ships. The six names already ending in II get a III sister. |
| Refits | **MEASURED** The 20 events matching a launch by both name and hull call `WA_AI_Capital_Ship_plan_refit_pair` once. Each pass runs its own selection, hull check, replacement, fallback and cleanup. `WA_AI_Capital_Ship_pay_paired_refit` remembers the first successful charge for that event only. The other 98 events remain single. |
| Offline tests | **DERIVED** The script simulation checked 4,540 launch combinations and 5,460 Hard refit cases, including either ship missing, failed launches, wrong hulls and access recovery. With all eligible ships present the 88 US, Japanese and Italian events made 108 replacements on Hard, with the same 88 charges as Normal. The 30 British events stayed single. |
| Limitation | **ASSUMED** The engine's selection order when a name is missing still needs a live check. A temporary transfer can move a surviving ship to another fleet. Inspect ship IDs and designs as well as the total count. |

### Yorktown console test

**MEASURED** `event wa_test_capital_queue.8 USA` in `events/wa_test_capital_queue.txt` uses the real launch .127 and refit .402 one day apart. Both are one-shot events. Use a disposable paused 1936 observer save with an AI USA. Reload the starting save between tests. Read the scope controls and Yorktown lines in `logs/game.log`.

| Test | Expected outcome |
|---|---|
| Historical Hard | **ASSUMED** The launch adds USS Yorktown and USS Yorktown (Yorktown Class) II. Advance one day. Each gets the Yorktown Class (Yorktown). design. Both passes show `removed=1` and only the first shows `billed=1`. |
| One survivor | **ASSUMED** Remove either ship between launch and refit and repeat for the opposite ship. Only the survivor changes design. Its pass shows `billed=1` even when it is the second pass. |
| Neither survives | **ASSUMED** Remove both before the refit. No other carrier should be replaced. Both passes show `removed=0` and `billed=0`. |
| Historical Normal | **ASSUMED** Only USS Yorktown launches. One pass, one successful refit and one refit charge. |
| Every case | **ASSUMED** Compare the dockyard timer with the single launch and single refit costs, accounting for the elapsed day. Verify fleet totals across each refit, AIU and AIZ empty, previous military access preserved and no extra ship on a failed lookup. |

### AIZ helper and launch checks

**MEASURED** `WA_AI_Capital_Ship_effects.txt` uses AIU and AIZ. `history/states/1110.txt` assigns AIZ a level 1 port in province 14587. Both helpers use sea province 2287 in `map/buildings.txt`.

| Check | Evidence or expected result |
|---|---|
| Launch names | **DERIVED** All 227 new builds in `WA_AI_Capitals.txt` match the English names in `afo_naval_l_english.yml`. Hiei and the 50 Casablanca launches now specify their designs. |
| Refits | **DERIVED** With DOM as the second helper, the offline simulation of 118 refits passed 2,124 isolated cases and 30,208 military access cases. Earlier live tests cover Haiti only. |
| Launch retest | **ASSUMED** In a disposable Historical Normal observer game, run `event WA_AI_Capitals.225 JAP` and `event WA_AI_Capitals.169 USA` from separate copies of the starting save. Expect Hiei on `Kongo Class` and USS Casablanca on `Casablanca Class` with one new ship each and no missing variant in `error.log`. |
| Helper retest | **ASSUMED** Reload the same baseline for each of `event wa_test_capital_queue.5 ENG`, `event wa_test_capital_queue.6 ENG` and `event wa_test_capital_queue.7 ENG`. Expect no replacement or charge in .5 and .7 and four replacements with one charge each in .6. Check `AIU=0 AIZ=0`, unchanged owner fleet size and restored military access after each exchange. |

## Observer campaign 51da9a0a

**MEASURED** Campaign `51da9a0a-a6e3-4fd8-aff3-aff445d51223`, WA Beta GITHUB, game `1.20.2.1.0f3f (8c47)`. The 38 monthly saves span February 1, 1936 to March 1, 1939. The save difficulty is `normal`, mapped to Historical Normal in `WA_AI_CONFIG.txt`.

| Check | Evidence |
|---|---|
| Schedule | **DERIVED** Compared ship histories, names, hulls and installed modules against `WA_KDE_AI_effects.txt`, `WA_AI_Capitals.txt` and `WA_AI_Capital_Ship_effects.txt`. Every scheduled refit matched, including all 302 installed modules. Britain had 10, Japan 6 and Italy 6. No US refit was due. |
| Ship identity | **MEASURED** Repulse changed from 109 to 3030 on April 30, 1936. Berwick changed from 374 to 3947 on November 30, 1938. San Giorgio changed from 1063 to 3986 on December 31, 1938. **DERIVED** No unexpected starting capital disappeared from the three refitting fleets. |
| Helper cleanup | **MEASURED** AIU and AIZ owned states 1107 and 1110 with level 1 ports. Both had zero ships in all 38 saves. No military or docking access remained between either helper and Britain, Japan, Italy, the US or DOM. |
| Dockyards | **MEASURED** Britain's remaining penalty rose from 0 to 5 days across Berwick's refit and Italy's from 0 to 5 across San Giorgio's. Italy's five December 31, 1937 refits took the timer from 118 days on December 1 to 133 on January 1. **DERIVED** That adds 46 days after accounting for 31 elapsed days. Monthly observations cannot separate each charge or capture every short penalty, including Kent's. |
| Launches | **DERIVED** All 21 scheduled launches matched names, hulls, designs, fitted modules and dates. No extra scripted launches. **MEASURED** The March save records Richelieu on January 17, Bismarck on February 14 and HMS King George V on February 21. From February to March, Germany's remaining penalty rose from 0 to 330 days and Britain's from 0 to 95. |
| Carrier aircraft | **MEASURED** Before the August 31, 1938 refit, Akagi (1910) carried 90 naval bombers. Akagi (3844) had nine empty wings in every monthly save from September to March. Wing 287 appeared ashore with 90 bombers in Chugoku in September and 91 in Kanto in March. Hiryu carried one aircraft in March. **DERIVED** Empty decks also affected a new launch. These saves do not establish why the AI failed to fill them. |
| Game log | **MEASURED** No capital event, helper transfer or refit errors appeared in `error.log` through March 1. Six ship design errors on October 8 in 1937 and 1938 point to `common/decisions/POR.txt` lines 564–566, which create British submarines. |
| Remaining tests | **ASSUMED** Historical Hard pairs, rejected transfers, missing or sunk targets and restoration of pre-existing access still need separate checks with AIZ. Hiei and USS Casablanca were outside this window. |

### May 1940 follow-up

**MEASURED** The 52 monthly saves in campaign `51da9a0a` now extend to May 1, 1940 at 02:00 (`153536.hoi4`). **DERIVED** Ship histories and equipment compared with the same scripts give the following results.

| Check | Evidence |
|---|---|
| Refit identities | **DERIVED** 33 of 33 due refits matched their names, dates, hulls and all 450 fitted modules. Britain 14, Japan 11, Italy 8, US none due. No other tracked capital ship disappeared. |
| Wartime | **MEASURED** Britain was at war with Germany when Valiant changed from 153 to 4432 on November 25 and Hawkins from 155 to 4474 on December 23, 1939. **DERIVED** Their monthly penalty timers imply 13 and 5 added days after decay. |
| Same-day replacements | **MEASURED** At 01:00 on May 1, Mogami changed from 1969 to 4769 and Mikuma from 1970 to 4771. Both used design 4006 with 14 fitted modules each. |
| Helpers | **MEASURED** AIU and AIZ had zero ships and no residual military or docking access with the four refitting countries or DOM across all 52 saves. Japan's penalty had 29 days remaining an hour after the May refits. |
| Launches | **DERIVED** All 34 calendar launches and Hiei matched. **MEASURED** Japan queued Hiei via its focus. Ship 4543 launched January 31, 1940 with the Kongo Class design and 15 fitted modules. **DERIVED** Japan's timer went from 92 to 80 days over 31 days, implying 19 added days. |
| USS Long Island | **MEASURED** The May save has no ship, queued event or fired event 148. `common/decisions/USA.txt` requires the US conversion decision to schedule the launch. **ASSUMED** The reason the AI did not take it remains unverified. |
| Aircraft | **MEASURED** Akagi carried zero through November 1939, one in December and five in May 1940. Its old wing held 91 bombers in Chugoku. Hiryu, Shokaku and Zuikaku had 4, 3 and 0 aircraft in May. Furious had 29 before and after refit and 35 in May. |
| Errors and limits | **MEASURED** No capital ship script or refit failures in the logs. A separate April 7 ship design error came from the Portuguese light cruiser decision at `common/decisions/POR.txt` line 1086. **DERIVED** These saves cannot verify a failed transfer, a missing target, every individual charge or Historical Hard pairs. |

### July 1943 follow-up

**MEASURED** Campaign `51da9a0a` on Historical Normal, 90 monthly saves from February 1, 1936 to July 1, 1943 at 02:00 (`161538.hoi4`). **DERIVED** Compared the yearly calendar, individual launch decisions and events with the first monthly records after each date, including ship IDs, design modules, ship histories and loss records. Names alone would count later US namesakes twice.

| Fleet | Scheduled refits | Replaced | Sunk beforehand |
|---|---:|---:|---|
| **DERIVED** Britain | 28 | 22 | 6. Resolution, Queen Elizabeth, Ramillies, Rodney, Revenge and Royal Sovereign sank August 5-11, 1940. |
| **DERIVED** US | 16 | 16 | 0 |
| **DERIVED** Japan | 21 | 20 | 1. Haruna sank August 30, 1942. |
| **DERIVED** Italy | 12 | 10 | 2. Littorio and Vittorio Veneto sank March 4, 1941. |
| **DERIVED** Total | 77 | 68 | 9. No substitute sister disappeared across the nine scheduled dates. |

| Check | Evidence |
|---|---|
| Sunk after refit | **MEASURED** Caio Duilio's design flag dates to July 15, 1940. She sank July 18 with refitted design 4773 before the next save recorded her new ship ID. Andrea Doria received the same design October 26 and sank November 12. **DERIVED** Counting only surviving ships would miss these two refits. |
| Equipment | **DERIVED** All 930 explicitly requested modules matched. **MEASURED** Nelson 6197 also carried the torpedo mount from `ship_hull_heavy.txt` line 7426. The refit leaves that slot unspecified. All three main battery slots use `eng_ship_super_heavy_battery_4_x3`. |
| Costs | **MEASURED** Rodney's May 1942 event left Nelson 6197 intact. The UK penalty was zero in May and June. Haruna's April 1, 1943 event left Kongo 6425 intact with no new payment flag. Concurrent Japanese charges prevent isolation. Vittorio Veneto's June 30 event fired without its payment flag and Italy had zero penalty days on July 1. **DERIVED** No charge was evident for those sunk ships. By comparison Italy gained 47 penalty days after decay across Caio Duilio's successful refit. |
| Helpers | **MEASURED** Across 90 monthly saves AIU and AIZ held zero ships with no residual military access. Britain and AIZ had docking rights from December 16, 1941. **DERIVED** This separate agreement began in a month with no refits. The refit code at `WA_AI_Capital_Ship_effects.txt` lines 298-308 and 581-593 handles military access only. |
| Launches | **DERIVED** 63 calendar launches, 3 Japanese focus launches and 10 British and Japanese decision launches give 76 observed ships with the expected hulls. 72 had all their default modules. **MEASURED** The four British conversion ships launched June 27-28, 1943, after their original target dates and in the same month their enabling decisions appeared. **MEASURED** Germany controlled Paris and France had capitulated on all three dates for Joffre, Clemenceau and Gascogne. The triggers at `WA_AI_Capitals.txt` lines 1471, 1505 and 1539 require French control. |
| Essex | **MEASURED** USS Lexington, Bunker Hill, Yorktown II and Intrepid each lacked the first two anti-aircraft mounts. `common/units/equipment/ship_hull_carrier.txt` lines 4379-4380 originally used undefined `usa_ship_2_anti_air_2_20x1`. **DERIVED** `usa_ship_3_anti_air_2_20x1` at `common/units/equipment/modules/usa_ship_modules.txt` line 4599 fits the required category for both slots. **MEASURED** All six Casablanca-class ships matched. |
| Names | **MEASURED** Both USS Lexington IDs 6183 and 6478 and both USS Quincy IDs 6280 and 6912 were active in July. The later ships are Essex and Baltimore class. **DERIVED** The scripted builds share their names with surviving refitted ships. |
| Conversion decisions | **MEASURED** No US conversion decision fired. The US was at war with Germany and Italy from December 1941. In September 1942 it had 24.81 political power and carrier technologies 1-3. **DERIVED** That meets the visible war, technology and 10-point cost requirements for Long Island, Bogue and Independence. Their decisions cover 23 ships whose target dates had passed by July 1943. **MEASURED** `common/decisions/USA.txt` sets AI weight to zero when the enemy naval strength ratio is below 0.1. **ASSUMED** The reason these decisions remained unused is unresolved because that ratio was unobserved. |
| Carrier aircraft | **MEASURED** The July save has Akagi 43, Hiryu 37, Shokaku 9, Zuikaku 4, Taiho 4, Furious 40, Yorktown 52 and Yorktown II 49. Akagi's former air wing 287 had 100 bombers ashore on Saipan. The six Casablanca-class ships carried 12 to 15 aircraft each. |
| Limits | **MEASURED** No capital ship event or refit failure messages in the campaign logs. **DERIVED** Monthly observations cannot isolate every charge or show a temporary transfer that resolved before the next save. Historical Hard pairs remain untested in this run. |

## Verification

| Check | Outcome |
|---|---|
| Script review | **DERIVED** All 88 event IDs are unique and queued once for the matching country and non-leap offset. The two preferred names, hull removal, paid design and fallback agree. The four reused US names, Northampton, Lexington, Quincy and Chicago, are scheduled before their successors. All 47 fitted variants on 34 hulls passed module existence, slot category and required-slot checks. The read-only parser supplied a missing final brace in the existing US and generic module files in memory. |
| Simulation | **DERIVED** A local script simulation passed 1,584 isolated cases and 22,528 access combinations. It tested present, absent and wrong-hull ships, disabled and human owners, occupied helpers, failed grants, wartime exclusions, failed transfers, launch failure and preservation of prior grants. Running each nation's events in both directions gave the same cost totals with all targets available, 110,389 US, 89,368 Japanese and 33,447 Italian IC. |
| UK regression | **DERIVED** The previous 540 isolated cases and 7,680 access combinations passed. The 30 British opportunities still cost 68,420 IC if all succeed. Reversing the engine's assumed fallback selection order in the negative control still substitutes a sister. Simulation cannot prove engine ordering. |
| Owner console | **ASSUMED** The separate owner console tests remain pending. Pause a fresh disposable historical AI game in observer mode. Save a baseline and reload it for each test below. These commands consume real one-shot events. Inspect ship IDs, equipment, the penalty duration, both helper navies and military access immediately before and after. |

| Positive command | Expected replacement | Absent target on the same 1936 baseline |
|---|---|---|
| `event WA_AI_Capitals.412 USA` | USS New York, 2,804 IC | `event WA_AI_Capitals.441 USA` for USS Alabama |
| `event WA_AI_Capitals.510 JAP` | Mogami, 2,902 IC and five twin 203 mm mounts | `event WA_AI_Capitals.517 JAP` for Chikuma |
| `event WA_AI_Capitals.609 ITA` | RN Caio Duilio, 7,811 IC and ten 320 mm guns | `event WA_AI_Capitals.613 ITA` for RN Roma |

**ASSUMED** Each positive test should change exactly one ship ID, preserve the name and total, and charge once. Absent targets should leave all IDs and costs unchanged. Both helpers should end empty with pre-existing rights preserved. On a normal run compare December 30, 1937 and January 1, 1938 for the five Italian events. Inspect the first subsequent Japanese and US events for a stranded ship or access grant. Check a wartime lost ship and a loaded carrier separately.
