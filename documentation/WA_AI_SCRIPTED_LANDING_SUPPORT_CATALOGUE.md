# Support-zone catalogue for every scripted invasion

**DERIVED — 78 landing events reachable from the calendar studied: 74 direct calls and the four D-Day variants.** The last column compares the sea the event tests at launch with the seas that actually border its beaches. [KDE calendar](../common/scripted_effects/WA_KDE_AI_effects.txt) · [Events](../events/WA_AI_invasions.txt) · [Integration spec](WA_AI_SCRIPTED_LANDING_SUPPORT_SPEC.md)

| Reading | Convention |
|---|---|
| Date and scope | **DERIVED** — Theoretical date computed from 1 January of the calendar year plus its day offset. Events can retry later. Each date link opens the source call. For the four variants, the link opens the shared launch. |
| Naval dominance | **DERIVED** — The numbers are the regions of the **sea** provinces that share a pixel edge with a valid amphibious landing province. Lakes, diagonal contacts and impassable pairs are excluded. The map's east-west seam is taken into account. Strait crossings between two land provinces and assumed routes from a departure port add no regions. [Province map](../map/provinces.bmp) · [Province types](../map/definition.csv) · [Special crossings](../map/adjacencies.csv) |
| Strategic bombing | **DERIVED** — For each target province, paradrops included, the ID of its strategic region. An island can belong to the region of the sea around it, so the two columns are sometimes identical. A priority names a candidate region; whether a bombable target exists and whether planes are assigned is checked in game. [Regions](../map/strategicregions) · [English display names](../localisation/english/strategic_region_names_l_english.yml) |
| Waves and coalitions | **MEASURED** — The unit creator distinguishes paratrooper templates 6 and 14 and gives the units to the current country. **DERIVED** — The table groups countries only when their zone lists are identical. Each country stays subject to its own branch of the event. [Division creator](../common/scripted_effects/WA_AI_DIVISION_CREATOR_effects.txt#L2656) |
| Geographic filter † | **DERIVED** — The priority columns use the provinces that belong to the declared spawn state. Mismatches and their raw IDs are listed under "Geographic decisions". They do not block the valid beaches of the same operation. [WA states](../history/states) |
| Coverage check | **DERIVED** — 164 spawn calls and 295 distinct target provinces in the 78 reachable events, before mismatch filtering. Each province list is read at its spawn call, with the country, state and template active in that branch. Disabled operations are listed at the end. [Events](../events/WA_AI_invasions.txt) |

## Germany · 4 direct calls

| Event and operation | Scheduled date | Landing countries | Naval dominance · ID and name | Bombing · ID and name | Sea tested at launch · ID |
|---|---|---|---|---|---|
| **DERIVED** [.3](../events/WA_AI_invasions.txt#L322) Weserubung | [1940-04-09](../common/scripted_effects/WA_KDE_AI_effects.txt#L101) | GER | 173 Norwegian Trench · 174 Voring Plateau · 242 German Bight · 250 Skagerrak | 11 Southern Norway · 191 Northern Norway · 297 Central Norway | 250 |
| **DERIVED** [.40](../events/WA_AI_invasions.txt#L624) Mercury | [1941-05-20](../common/scripted_effects/WA_KDE_AI_effects.txt#L135) | GER | 202 Aegean Sea · 327 Levantine Basin | 202 Aegean Sea | 202 |
| **DERIVED** [.38](../events/WA_AI_invasions.txt#L459) Beowulf | [1941-09-09](../common/scripted_effects/WA_KDE_AI_effects.txt#L136) | GER | 9 Upper Baltic Sea | 37 Northern Baltics | 206 |
| **DERIVED** [.39](../events/WA_AI_invasions.txt#L542) Gogland | [1942-03-26](../common/scripted_effects/WA_KDE_AI_effects.txt#L179) | GER | 9 Upper Baltic Sea · 321 Gulf of Finland | 326 Southern Karelia | 321 |

## Japan · 30 direct calls

| Event and operation | Scheduled date | Landing countries | Naval dominance · ID and name | Bombing · ID and name | Sea tested at launch · ID |
|---|---|---|---|---|---|
| **DERIVED** [.6](../events/WA_AI_invasions.txt#L735) Canton Operation | [1938-10-12](../common/scripted_effects/WA_KDE_AI_effects.txt#L54) | JAP | 75 South China Sea | 253 Southern China | 75 |
| **DERIVED** [.7](../events/WA_AI_invasions.txt#L820) Hainan Island Operation | [1939-02-09](../common/scripted_effects/WA_KDE_AI_effects.txt#L78) | JAP | 75 South China Sea | 253 Southern China | 75 |
| **DERIVED** [.8](../events/WA_AI_invasions.txt#L913) Chinese Port Cities | [1939-04-09](../common/scripted_effects/WA_KDE_AI_effects.txt#L79) | JAP | 75 South China Sea · 76 East China Sea | 164 South Eastern China · 253 Southern China | 75 |
| **DERIVED** [.9](../events/WA_AI_invasions.txt#L1031) Malaya | [1941-12-08](../common/scripted_effects/WA_KDE_AI_effects.txt#L124) | JAP | 73 Gulf of Thailand | 188 Malaya | 73 |
| **DERIVED** [.10](../events/WA_AI_invasions.txt#L1111) Guam | [1941-12-08](../common/scripted_effects/WA_KDE_AI_effects.txt#L125) | JAP | 350 Mariana Islands | 350 Mariana Islands | 350 |
| **DERIVED** [.11](../events/WA_AI_invasions.txt#L1191) Wake Island | [1941-12-08](../common/scripted_effects/WA_KDE_AI_effects.txt#L126) | JAP | 351 Wakean Atoll | 351 Wakean Atoll | 351 |
| **DERIVED** [.12](../events/WA_AI_invasions.txt#L1269) Gilbert Islands | [1941-12-09](../common/scripted_effects/WA_KDE_AI_effects.txt#L127) | JAP | 227 Micronesian Islands | 227 Micronesian Islands | 227 |
| **DERIVED** [.13](../events/WA_AI_invasions.txt#L1350) North Luzon | [1941-12-10](../common/scripted_effects/WA_KDE_AI_effects.txt#L128) | JAP | 75 South China Sea · 230 Northern Philippine Sea | 160 Philippines | 75 |
| **DERIVED** [.14](../events/WA_AI_invasions.txt#L1432) Legazpi | [1941-12-12](../common/scripted_effects/WA_KDE_AI_effects.txt#L129) | JAP | 78 S. Philippine Sea · 80 Sulu Sea · 230 Northern Philippine Sea | 160 Philippines | 75 |
| **DERIVED** [.15](../events/WA_AI_invasions.txt#L1517) Borneo | [1941-12-16](../common/scripted_effects/WA_KDE_AI_effects.txt#L130) | JAP | 231 Riau Archipelago · 252 Selat Karimata | 159 Southern Borneo · 234 Northern Borneo | 231 |
| **DERIVED** [.16](../events/WA_AI_invasions.txt#L1605) Luzon / Dagupan | [1941-12-19](../common/scripted_effects/WA_KDE_AI_effects.txt#L131) | JAP | 75 South China Sea | 160 Philippines | 75 |
| **DERIVED** [.17](../events/WA_AI_invasions.txt#L1686) Mindanao | [1941-12-19](../common/scripted_effects/WA_KDE_AI_effects.txt#L132) | JAP | 78 S. Philippine Sea | 160 Philippines | 280 |
| **DERIVED** [.19](../events/WA_AI_invasions.txt#L1856) Tarakan | [1942-01-11](../common/scripted_effects/WA_KDE_AI_effects.txt#L157) | JAP | 280 Celebes Sea | 159 Southern Borneo | 280 |
| **DERIVED** [.20](../events/WA_AI_invasions.txt#L1936) Manado | [1942-01-11](../common/scripted_effects/WA_KDE_AI_effects.txt#L158) | JAP | 78 S. Philippine Sea · 93 Banda Sea · 280 Celebes Sea | 93 Banda Sea | 280 |
| **DERIVED** [.86](../events/WA_AI_invasions.txt#L2016) Pontianak | [1942-01-20](../common/scripted_effects/WA_KDE_AI_effects.txt#L160) | JAP | 252 Selat Karimata | 159 Southern Borneo | 252 |
| **DERIVED** [.21](../events/WA_AI_invasions.txt#L2096) Balikpapan | [1942-01-23](../common/scripted_effects/WA_KDE_AI_effects.txt#L161) | JAP | 309 Java Sea | 159 Southern Borneo | 309 |
| **DERIVED** [.22](../events/WA_AI_invasions.txt#L2176) Rabaul and Kavieng | [1942-01-23](../common/scripted_effects/WA_KDE_AI_effects.txt#L162) | JAP | 83 Solomon Islands · 84 Bismarck Sea · 354 Solomon Sea | 84 Bismarck Sea | 84 |
| **DERIVED** [.23](../events/WA_AI_invasions.txt#L2259) Kendari | [1942-01-24](../common/scripted_effects/WA_KDE_AI_effects.txt#L163) | JAP | 93 Banda Sea | 93 Banda Sea | 93 |
| **DERIVED** [.24](../events/WA_AI_invasions.txt#L2340) Ambon | [1942-01-30](../common/scripted_effects/WA_KDE_AI_effects.txt#L164) | JAP | 93 Banda Sea | 93 Banda Sea | 93 |
| **DERIVED** [.84](../events/WA_AI_invasions.txt#L2419) Makassar | [1942-02-10](../common/scripted_effects/WA_KDE_AI_effects.txt#L165) | JAP | 93 Banda Sea · 309 Java Sea | 93 Banda Sea | 93 |
| **DERIVED** [.25](../events/WA_AI_invasions.txt#L2500) Palembang | [1942-02-14](../common/scripted_effects/WA_KDE_AI_effects.txt#L166) | JAP | 252 Selat Karimata | 187 Sumatra | 252 |
| **DERIVED** [.41](../events/WA_AI_invasions.txt#L3008) Timor | [1942-02-19](../common/scripted_effects/WA_KDE_AI_effects.txt#L167) | JAP | 92 Timor Sea · 93 Banda Sea | 158 Sunda Islands | 92 |
| **DERIVED** [.26](../events/WA_AI_invasions.txt#L2588) Java | [1942-03-01](../common/scripted_effects/WA_KDE_AI_effects.txt#L168) | JAP | 252 Selat Karimata · 309 Java Sea · 364 Java Trench | 187 Sumatra · 287 Java | 309 |
| **DERIVED** [.27](../events/WA_AI_invasions.txt#L2679) Lae | [1942-03-08](../common/scripted_effects/WA_KDE_AI_effects.txt#L169) | JAP | 84 Bismarck Sea · 354 Solomon Sea | 167 New Guinea | 354 |
| **DERIVED** [.28](../events/WA_AI_invasions.txt#L2762) Sumatra | [1942-03-12](../common/scripted_effects/WA_KDE_AI_effects.txt#L170) | JAP | 72 Straits of Malacca · 335 Andaman Sea | 187 Sumatra | 72 |
| **DERIVED** [.29](../events/WA_AI_invasions.txt#L2850) Andaman | [1942-03-23](../common/scripted_effects/WA_KDE_AI_effects.txt#L171) | JAP | 335 Andaman Sea | 335 Andaman Sea | 335 |
| **DERIVED** [.42](../events/WA_AI_invasions.txt#L3101) Christmas Island | [1942-03-31](../common/scripted_effects/WA_KDE_AI_effects.txt#L172) | JAP | 364 Java Trench | 364 Java Trench | 364 |
| **DERIVED** [.43](../events/WA_AI_invasions.txt#L3185) the Solomon Islands | [1942-05-03](../common/scripted_effects/WA_KDE_AI_effects.txt#L173) | JAP | 83 Solomon Islands · 354 Solomon Sea | 83 Solomon Islands | 83 |
| **DERIVED** [.44](../events/WA_AI_invasions.txt#L3275) Nauru | [1942-05-11](../common/scripted_effects/WA_KDE_AI_effects.txt#L174) | JAP | 227 Micronesian Islands | 227 Micronesian Islands | 227 |
| **DERIVED** [.30](../events/WA_AI_invasions.txt#L2930) Attu Island | [1942-06-07](../common/scripted_effects/WA_KDE_AI_effects.txt#L175) | JAP | 95 N.E. Emperor Chain | 95 N.E. Emperor Chain | 95 |

## United Kingdom · 5 direct calls

| Event and operation | Scheduled date | Landing countries | Naval dominance · ID and name | Bombing · ID and name | Sea tested at launch · ID |
|---|---|---|---|---|---|
| **DERIVED** [.87](../events/WA_AI_invasions.txt#L4355) Ironclad † | [1942-05-05](../common/scripted_effects/WA_KDE_AI_effects.txt#L182) | ENG | 60 West Indian Ocean · 85 South West Indian Ocean · 102 East African Coast | 181 Madagascar | 103 |
| **DERIVED** [.46](../events/WA_AI_invasions.txt#L3883) Torch East | [1942-11-08](../common/scripted_effects/WA_KDE_AI_effects.txt#L183) | ENG | 68 Algerian Coast · 249 Alboran Sea | 126 Algeria | 48 |
| **DERIVED** [.47](../events/WA_AI_invasions.txt#L3990) Husky East | [1943-07-09](../common/scripted_effects/WA_KDE_AI_effects.txt#L210) | ENG | 29 Strait of Sicily · 218 Ionian Sea | 238 Southern Italy | 29 |
| **DERIVED** [.31](../events/WA_AI_invasions.txt#L3455) Slapstick | [1943-09-09](../common/scripted_effects/WA_KDE_AI_effects.txt#L212) | ENG | 168 Adriatic Sea · 169 Tyrrhenian Sea · 218 Ionian Sea | 238 Southern Italy | 218 |
| **DERIVED** [.50](../events/WA_AI_invasions.txt#L4268) Dracula | [1945-04-30](../common/scripted_effects/WA_KDE_AI_effects.txt#L362) | ENG | 335 Andaman Sea | 189 Burma | 335 |

## United States · 30 direct calls

| Event and operation | Scheduled date | Landing countries | Naval dominance · ID and name | Bombing · ID and name | Sea tested at launch · ID |
|---|---|---|---|---|---|
| **DERIVED** [.51](../events/WA_AI_invasions.txt#L5111) Watchtower | [1942-08-07](../common/scripted_effects/WA_KDE_AI_effects.txt#L188) | USA | 83 Solomon Islands · 354 Solomon Sea | 83 Solomon Islands | 83 |
| **DERIVED** [.4](../events/WA_AI_invasions.txt#L4572) Torch West | [1942-11-08](../common/scripted_effects/WA_KDE_AI_effects.txt#L189) | USA | 48 African Coast | 182 Morocco | 48 |
| **DERIVED** [.96](../events/WA_AI_invasions.txt#L8907) Early D-Day | [1943-01-02](../common/scripted_effects/WA_KDE_AI_effects.txt#L218) | USA, ENG, CAN | 18 English Channel | 239 Northern France | 18 |
| **DERIVED** [.52](../events/WA_AI_invasions.txt#L5196) Nassau Bay | [1943-06-30](../common/scripted_effects/WA_KDE_AI_effects.txt#L220) | USA | 354 Solomon Sea | 167 New Guinea | 354 |
| **DERIVED** [.5](../events/WA_AI_invasions.txt#L4454) Husky West | [1943-07-09](../common/scripted_effects/WA_KDE_AI_effects.txt#L219) | USA | 29 Strait of Sicily · 169 Tyrrhenian Sea | 238 Southern Italy | 29 |
| **DERIVED** [.54](../events/WA_AI_invasions.txt#L5369) Postern | [1943-09-04](../common/scripted_effects/WA_KDE_AI_effects.txt#L223) | USA | 354 Solomon Sea | 167 New Guinea | 354 |
| **DERIVED** [.35](../events/WA_AI_invasions.txt#L4805) Avalanche | [1943-09-09](../common/scripted_effects/WA_KDE_AI_effects.txt#L222) | USA | 169 Tyrrhenian Sea | 238 Southern Italy | 169 |
| **DERIVED** [.55](../events/WA_AI_invasions.txt#L5461) Cherryblossom | [1943-11-01](../common/scripted_effects/WA_KDE_AI_effects.txt#L224) | USA | 83 Solomon Islands · 354 Solomon Sea | 83 Solomon Islands | 83 |
| **DERIVED** [.56](../events/WA_AI_invasions.txt#L5549) Galvanic | [1943-11-20](../common/scripted_effects/WA_KDE_AI_effects.txt#L225) | USA | 227 Micronesian Islands | 227 Micronesian Islands | 227 |
| **DERIVED** [.36](../events/WA_AI_invasions.txt#L4922) Shingle | [1944-01-22](../common/scripted_effects/WA_KDE_AI_effects.txt#L282) | USA | 169 Tyrrhenian Sea | 23 Central Italy | 169 |
| **DERIVED** [.58](../events/WA_AI_invasions.txt#L5723) Flintlock | [1944-01-31](../common/scripted_effects/WA_KDE_AI_effects.txt#L283) | USA | 97 Marshall Islands | 97 Marshall Islands | 97 |
| **DERIVED** [.59](../events/WA_AI_invasions.txt#L5809) Catchpole | [1944-02-18](../common/scripted_effects/WA_KDE_AI_effects.txt#L284) | USA | 97 Marshall Islands | 97 Marshall Islands | 97 |
| **DERIVED** [.60](../events/WA_AI_invasions.txt#L5894) Brewer | [1944-02-29](../common/scripted_effects/WA_KDE_AI_effects.txt#L285) | USA | 84 Bismarck Sea | 84 Bismarck Sea | 84 |
| **DERIVED** [.62](../events/WA_AI_invasions.txt#L6066) Reckless/Persecuter | [1944-04-22](../common/scripted_effects/WA_KDE_AI_effects.txt#L288) | USA | 84 Bismarck Sea | 167 New Guinea | 84 |
| **DERIVED** [.77](../events/WA_AI_invasions.txt#L7463) Oboe 1 and 6 | [1944-05-01](../common/scripted_effects/WA_KDE_AI_effects.txt#L287) | USA | 231 Riau Archipelago · 280 Celebes Sea | 159 Southern Borneo · 234 Northern Borneo | 231 |
| **DERIVED** [.64](../events/WA_AI_invasions.txt#L6243) Forager — Saipan and Tinian | [1944-06-15](../common/scripted_effects/WA_KDE_AI_effects.txt#L301) | USA | 350 Mariana Islands | 350 Mariana Islands | 350 |
| **DERIVED** [.65](../events/WA_AI_invasions.txt#L6328) Forager — Guam | [1944-07-21](../common/scripted_effects/WA_KDE_AI_effects.txt#L302) | USA | 350 Mariana Islands | 350 Mariana Islands | 350 |
| **DERIVED** [.66](../events/WA_AI_invasions.txt#L6420) Globetrotter | [1944-07-30](../common/scripted_effects/WA_KDE_AI_effects.txt#L303) | USA | 78 S. Philippine Sea · 84 Bismarck Sea · 93 Banda Sea | 167 New Guinea | 84 |
| **DERIVED** [.37](../events/WA_AI_invasions.txt#L5015) Dragoon | [1944-08-15](../common/scripted_effects/WA_KDE_AI_effects.txt#L304) | USA | 219 Baleric Sea | 20 Southern France | 219 |
| **DERIVED** [.67](../events/WA_AI_invasions.txt#L6505) King II | [1944-08-17](../common/scripted_effects/WA_KDE_AI_effects.txt#L305) | USA | 78 S. Philippine Sea · 80 Sulu Sea | 160 Philippines | 78 |
| **DERIVED** [.68](../events/WA_AI_invasions.txt#L6591) Stalemate II | [1944-09-15](../common/scripted_effects/WA_KDE_AI_effects.txt#L306) | USA | 78 S. Philippine Sea | 78 S. Philippine Sea | 78 |
| **DERIVED** [.69](../events/WA_AI_invasions.txt#L6677) Tradewind | [1944-09-15](../common/scripted_effects/WA_KDE_AI_effects.txt#L307) | USA | 78 S. Philippine Sea · 93 Banda Sea | 93 Banda Sea | 93 |
| **DERIVED** [.85](../events/WA_AI_invasions.txt#L6764) Market Garden (paradrop) | [1944-09-17](../common/scripted_effects/WA_KDE_AI_effects.txt#L308) | USA | — | 5 Benelux Region | — |
| **DERIVED** [.70](../events/WA_AI_invasions.txt#L6836) Love III | [1944-12-13](../common/scripted_effects/WA_KDE_AI_effects.txt#L309) | USA | 75 South China Sea · 80 Sulu Sea | 160 Philippines | 80 |
| **DERIVED** [.71](../events/WA_AI_invasions.txt#L6923) Mike I | [1945-01-09](../common/scripted_effects/WA_KDE_AI_effects.txt#L365) | USA | 75 South China Sea | 160 Philippines | 75 |
| **DERIVED** [.74](../events/WA_AI_invasions.txt#L7190) Detachment | [1945-02-19](../common/scripted_effects/WA_KDE_AI_effects.txt#L366) | USA | 94 W. Mariana Region | 94 W. Mariana Region | 94 |
| **DERIVED** [.72](../events/WA_AI_invasions.txt#L7010) Victor III and IV | [1945-02-28](../common/scripted_effects/WA_KDE_AI_effects.txt#L367) | USA | 75 South China Sea · 80 Sulu Sea · 231 Riau Archipelago · 280 Celebes Sea | 160 Philippines | 80 |
| **DERIVED** [.73](../events/WA_AI_invasions.txt#L7104) Victor I and II | [1945-03-18](../common/scripted_effects/WA_KDE_AI_effects.txt#L368) | USA | 80 Sulu Sea | 160 Philippines | 80 |
| **DERIVED** [.75](../events/WA_AI_invasions.txt#L7286) Iceberg | [1945-04-01](../common/scripted_effects/WA_KDE_AI_effects.txt#L369) | USA | 94 W. Mariana Region · 230 Northern Philippine Sea · 240 South Sea of Japan | 240 South Sea of Japan | 94 |
| **DERIVED** [.76](../events/WA_AI_invasions.txt#L7376) Victor V | [1945-04-12](../common/scripted_effects/WA_KDE_AI_effects.txt#L370) | USA | 80 Sulu Sea · 280 Celebes Sea | 160 Philippines | 80 |

## Australia · 5 direct calls

| Event and operation | Scheduled date | Landing countries | Naval dominance · ID and name | Bombing · ID and name | Sea tested at launch · ID |
|---|---|---|---|---|---|
| **DERIVED** [.79](../events/WA_AI_invasions.txt#L7690) Postern | [1943-09-04](../common/scripted_effects/WA_KDE_AI_effects.txt#L215) | AST | 84 Bismarck Sea · 354 Solomon Sea | 167 New Guinea | 354 |
| **DERIVED** [.80](../events/WA_AI_invasions.txt#L7777) Appease | [1944-03-06](../common/scripted_effects/WA_KDE_AI_effects.txt#L276) | AST | 84 Bismarck Sea | 84 Bismarck Sea | 84 |
| **DERIVED** [.82](../events/WA_AI_invasions.txt#L7948) Oboe 1 and 6 | [1944-05-01](../common/scripted_effects/WA_KDE_AI_effects.txt#L277) | AST | 231 Riau Archipelago · 280 Celebes Sea | 159 Southern Borneo · 234 Northern Borneo | 231 |
| **DERIVED** [.83](../events/WA_AI_invasions.txt#L8040) Oboe 2 | [1944-07-01](../common/scripted_effects/WA_KDE_AI_effects.txt#L278) | AST | 309 Java Sea | 159 Southern Borneo | 159 |
| **DERIVED** [.81](../events/WA_AI_invasions.txt#L7862) Battleaxe | [1944-11-04](../common/scripted_effects/WA_KDE_AI_effects.txt#L279) | AST | 84 Bismarck Sea · 354 Solomon Sea | 84 Bismarck Sea | 84 |

## 1944 D-Day · four exclusive variants

**MEASURED** — The selection event records a single choice. The dispatcher calls one of the events below. British and Canadian waves have their own conditions. [Selection](../events/WA_AI_invasions.txt#L76) · [Launch](../events/WA_AI_invasions.txt#L221)

| Event and operation | Scheduled date | Landing countries | Naval dominance · ID and name | Bombing · ID and name | Sea tested at launch · ID |
|---|---|---|---|---|---|
| **DERIVED** [.88](../events/WA_AI_invasions.txt#L8153) D-Day — Normandy | [1944-06-06](../common/scripted_effects/WA_KDE_AI_effects.txt#L291) | USA, ENG, CAN | 18 English Channel | 239 Northern France | 18 |
| **DERIVED** [.89](../events/WA_AI_invasions.txt#L8347) D-Day — Brittany | [1944-06-06](../common/scripted_effects/WA_KDE_AI_effects.txt#L291) | USA | 18 English Channel · 42 Bay of Biscay | 290 Western France | 42 |
| **DERIVED** [.89](../events/WA_AI_invasions.txt#L8347) D-Day — Brittany | [1944-06-06](../common/scripted_effects/WA_KDE_AI_effects.txt#L291) | ENG, CAN | 42 Bay of Biscay | 290 Western France | 42 |
| **DERIVED** [.90](../events/WA_AI_invasions.txt#L8529) D-Day — Netherlands | [1944-06-06](../common/scripted_effects/WA_KDE_AI_effects.txt#L291) | USA | 242 German Bight · 310 Scheldt · 365 Southern Bight | 5 Benelux Region | 365 |
| **DERIVED** [.90](../events/WA_AI_invasions.txt#L8529) D-Day — Netherlands | [1944-06-06](../common/scripted_effects/WA_KDE_AI_effects.txt#L291) | ENG | 365 Southern Bight | 5 Benelux Region | 365 |
| **DERIVED** [.90](../events/WA_AI_invasions.txt#L8529) D-Day — Netherlands | [1944-06-06](../common/scripted_effects/WA_KDE_AI_effects.txt#L291) | CAN | 242 German Bight | 5 Benelux Region | 365 |
| **DERIVED** [.95](../events/WA_AI_invasions.txt#L8722) D-Day — French west coast | [1944-06-06](../common/scripted_effects/WA_KDE_AI_effects.txt#L291) | USA | 42 Bay of Biscay | 20 Southern France · 290 Western France | 42 |
| **DERIVED** [.95](../events/WA_AI_invasions.txt#L8722) D-Day — French west coast | [1944-06-06](../common/scripted_effects/WA_KDE_AI_effects.txt#L291) | ENG, CAN | 42 Bay of Biscay | 290 Western France | 42 |

## Geographic decisions

**MEASURED** — The four mismatches of the active operations are fixed in the waves. The [generator](../tools/gen/gen_ai_landing_support.py) now refuses any province outside the declared spawn state. [Fix plan](WA_AI_SCRIPTED_LANDING_SUPPORT_SPEC.md#prerequisite--fix-the-wave-provinces)

| Event | Fix applied | Consequence for support |
|---|---|---|
| .3 Weserübung | **MEASURED** — 3145 (Troms, state 878, region 191) has its own wave under state 878. Same template, same strength per province. [Event](../events/WA_AI_invasions.txt#L322) | **DERIVED** — Air 11, 191 and 297. Seas unchanged. |
| .14 Legazpi | **ASSUMED** — 4337 (Kazakhstan) replaced by 4377 (state 624, next to Legazpi 4228). The originally intended number is not documented. [Event](../events/WA_AI_invasions.txt#L1432) | **DERIVED** — Air 160, seas 78, 80 and 230, unchanged. |
| .28 Sumatra | **ASSUMED** — Paradrop 10502 (Uruguay) replaced by 10522 (state 672, next to Medan). [Event](../events/WA_AI_invasions.txt#L2762) | **DERIVED** — Air 187, seas 72 and 335, unchanged. |
| .41 Timor | **MEASURED** — The second wave (1355, 4358) is declared under state 1108, its real state since `e9f64a6f88`. [Event](../events/WA_AI_invasions.txt#L3008) | **DERIVED** — Seas 92 and 93, air 158, unchanged. |
| .8 Chinese ports | **MEASURED** — The three branches depend on who controls states 593, 595 and 596. [Branches](../events/WA_AI_invasions.txt#L938) | **DERIVED** — For 593, ask sea 75 and air 253. For 595, seas 75, 76 and air 164. For 596, sea 76 and air 164. Take the union of the open branches only. |
| .85 Market Garden | **MEASURED** — Both waves use paratrooper template 6. [Waves](../events/WA_AI_invasions.txt#L6675) | **DERIVED** — Air 5. No naval request. |
| .87 Ironclad | **MEASURED** — The launch test reads 103. The delay timer reads 60. Both landing lists name 5222. [Test](../events/WA_AI_invasions.txt#L4307) · [Timer](../events/WA_AI_invasions.txt#L4340) | **DERIVED** — The seas touching 5222 are 60, 85 and 102. Keep 103 as transit information to examine. The preparation rule must not treat every engine test as a beach. |
| Other tests outside the beach seas | **DERIVED** — Rows .14 (75), .17 (280), .38 (206), .46 (48) and .83 (159) test at launch an ID that is not among their beach seas. For Oboe 2, 159 contains the target's land provinces. [Oboe 2 example](../events/WA_AI_invasions.txt#L7922) | Add a naval corridor only with an operation-specific reason. For Oboe 2, use 309 for sea and 159 for air. |

## Inactive operations · zones on reserve

**MEASURED** — The first two definitions exist and their direct calendar call is commented out. The eleven others also have their event definition commented out. The dates are those of the old calendar lines. [Calendar](../common/scripted_effects/WA_KDE_AI_effects.txt)

| Event and operation | Scheduled date | Landing countries | Naval dominance · ID and name | Bombing · ID and name | Sea tested at launch · ID |
|---|---|---|---|---|---|
| **DERIVED** [.2](../events/WA_AI_invasions.txt#L4697) American D-Day (old version) | [1944-06-06](../common/scripted_effects/WA_KDE_AI_effects.txt#L292) | USA | 18 English Channel | 239 Northern France | 18 |
| **DERIVED** [.34](../events/WA_AI_invasions.txt#L3757) British Neptune (old version) | [1944-06-06](../common/scripted_effects/WA_KDE_AI_effects.txt#L271) | ENG, CAN | 18 English Channel | 239 Northern France | 18 |
| **DERIVED** [.18](../events/WA_AI_invasions.txt#L1767) Bataan | [1942-01-08](../common/scripted_effects/WA_KDE_AI_effects.txt#L159) | JAP | 75 South China Sea · 230 Northern Philippine Sea | 160 Philippines | 75 |
| **DERIVED** [.32](../events/WA_AI_invasions.txt#L3570) Avalanche | [1943-09-09](../common/scripted_effects/WA_KDE_AI_effects.txt#L211) | ENG | 169 Tyrrhenian Sea | 238 Southern Italy | 169 |
| **DERIVED** [.33](../events/WA_AI_invasions.txt#L3650) Shingle † | [1944-01-22](../common/scripted_effects/WA_KDE_AI_effects.txt#L272) | ENG | 169 Tyrrhenian Sea · 373 Ligurian Sea | 23 Central Italy | 169 |
| **DERIVED** [.45](../events/WA_AI_invasions.txt#L3359) Kiska | [1942-06-06](../common/scripted_effects/WA_KDE_AI_effects.txt#L176) | JAP | 88 Bering Sea · 114 North Pacific · 171 Alaskan Coast | 33 Alaska | 33 |
| **DERIVED** [.48](../events/WA_AI_invasions.txt#L4097) Battleaxe | [1944-11-04](../common/scripted_effects/WA_KDE_AI_effects.txt#L273) | ENG | 84 Bismarck Sea · 354 Solomon Sea | 84 Bismarck Sea | 84 |
| **DERIVED** [.49](../events/WA_AI_invasions.txt#L4187) Matador | [1945-01-21](../common/scripted_effects/WA_KDE_AI_effects.txt#L361) | ENG | 101 Bay of Bengal | 189 Burma | 335 |
| **DERIVED** [.53](../events/WA_AI_invasions.txt#L5281) Cottage | [1943-08-15](../common/scripted_effects/WA_KDE_AI_effects.txt#L221) | USA | 88 Bering Sea · 114 North Pacific · 171 Alaskan Coast | 33 Alaska | 33 |
| **DERIVED** [.57](../events/WA_AI_invasions.txt#L5635) Director/Backhander | [1943-12-15](../common/scripted_effects/WA_KDE_AI_effects.txt#L226) | USA | 84 Bismarck Sea · 354 Solomon Sea | 84 Bismarck Sea | 84 |
| **DERIVED** [.61](../events/WA_AI_invasions.txt#L5979) Appease | [1944-03-06](../common/scripted_effects/WA_KDE_AI_effects.txt#L286) | USA | 84 Bismarck Sea | 84 Bismarck Sea | 84 |
| **DERIVED** [.63](../events/WA_AI_invasions.txt#L6156) Biak | [1944-05-27](../common/scripted_effects/WA_KDE_AI_effects.txt#L289) | USA | 84 Bismarck Sea | 167 New Guinea | 167 |
| **DERIVED** [.78](../events/WA_AI_invasions.txt#L7555) Downfall | [1945-11-01](../common/scripted_effects/WA_KDE_AI_effects.txt#L371) | USA | 90 Coast of Japan · 240 South Sea of Japan · 316 Seto Naikai · 318 Tokyo Bay | 154 Southern Home Islands · 377 Northern Home Islands | 154 |

**MEASURED** — In the old British Shingle (.33), 13257 and 13259 are declared under state 2 and belong to state 856 (Rome). **DERIVED** — After filtering, the other waves still provide seas 169 and 373 and air 23. To split by state when the operation is re-enabled (spec, prerequisite step). [Commented event](../events/WA_AI_invasions.txt#L3650) · [Real state](../history/states/856-Rome.txt)

| Mentions without defined beaches | Handling |
|---|---|
| **MEASURED** — .91 Norway, .92 Denmark, .93 Baltic Germany, .94 Atlantic Germany appear as comments in the calendar. No matching definition exists in the invasions file. [Calendar lines](../common/scripted_effects/WA_KDE_AI_effects.txt#L297) · [Events](../events/WA_AI_invasions.txt) | No ID can be assigned from these mentions. |
| **MEASURED** — .1 removes a penalty. .100, .101 and .102 handle the Mulberry artificial harbours. `.random` and `.dday_launch` pick and dispatch the D-Day. [Penalty](../events/WA_AI_invasions.txt#L18) · [Harbours](../events/WA_AI_invasions.txt#L249) · [Dispatch](../events/WA_AI_invasions.txt#L221) | Support is carried by the events that create the waves. |
