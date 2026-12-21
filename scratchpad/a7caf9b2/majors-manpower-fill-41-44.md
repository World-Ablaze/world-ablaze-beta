# Majors Deployed Manpower Fill (1941.1 – 1944.11) — Campaign `a7caf9b2`

**DERIVED** Across 47 monthly saves (376 major-months) of baseline campaign `a7caf9b2`, only **3 of 8 majors** ever dropped below 90% on the domestic engine manpower-fill ratio (`deployed_mean_mp_pct` = exact domestic `puVar26`): **ENG** (5 months: 1941.1–1941.4, 1944.8), **FRA** (3 months: 1944.6, 1944.7, 1944.11; 6 months on total-weighted fill), and **SOV** (1 month: 1944.4). **GER, USA, ITA, JAP, and CHI never dropped below 90%** on any metric.

**MEASURED** Critical engine finding (`E:\Tools\ghidra_work\ger_train\141397080.c:539`, `14139e690.c:76-86`): in HOI4 1.20.2.1, training-line manpower fill (`iVar8`, `FUN_140d4edb0 / FUN_140d4edf0`) is gated by `if (0 < local_138)` — it runs **only** for colonial/subject template recruitment (`*param_2 > 0`). For domestic recruitment (`*param_2 == 0`, `local_138 == 0`), `iVar8` stays `0`, so `puVar26` compared against `NDefines.NAI.MIN_MANPOWER_TO_BUILD_UNITS` (`DAT_1433f5d50`, line 599) is **purely the unweighted mean of `army_manpower_value(own) / army_manpower_need(own)` across own deployed divisions**.

## 1. Campaign Verification, Engine Formula & Cross-Check

| Check | Evidence | Result |
| --- | --- | --- |
| Save series | **MEASURED** Headers of all 47 files (`1941.1_Jan.hoi4`–`1944.11_Nov.hoi4`) | 47/47 share `game_unique_id="a7caf9b2-0618-4252-a7c3-68dc9a0d0735"`, version `Operation Postern v1.20.2.1.0f3f (453e)`, 0 session inversions (single unbranched timeline). |
| Engine formula (deployed loop) | **MEASURED** `141397080.c:306-340`, `140cc9c90.c:1-34` | Iterates `FUN_140718210(local_128)` (own deployed divisions). If `*(int*)(FUN_140bf66d0(template)+0x5b8) != 0` and `need = FUN_140cca280(div+0x7a, local_120) > 0`, accumulates `lVar13 += (val << 30) / (need << 15)` (Q15 unweighted per-division ratio `army_manpower_value(own) / army_manpower_need(own)`) and increments `local_res20`. |
| Engine formula (training-line loop) | **MEASURED** `141397080.c:442-580`, `14139e690.c:76-86` | Domestic call passes `*param_2 == 0` -> `local_138 = 0`, `local_120 = own_tag`. Both Loop 2 (subject deployed divisions, line 362) and Loop 4 manpower accumulation (training lines, line 539) are gated by `if (0 < local_138)`, so **both are skipped for domestic recruitment** (`iVar8 == 0`). `puVar26 = (lVar13 << 15) / Q15(iVar8 + local_res20)` = domestic deployed unweighted mean. |
| Engine action when `< 0.90` | **MEASURED** `141397080.c:599-638` | When `puVar26 < DAT_1433f5d50` (`MIN_MANPOWER_TO_BUILD_UNITS`), loops over training lines and cancels lines where `cur_mp < need_mp` (`FUN_140d4edb0 < FUN_140d4edf0`, sparing lines at `>= 25%` progress unless it is the last line), then jumps to `LAB_141398685`, **skipping `FUN_1413aba30` (halts all new line creation/additions)**. Existing 100%-manned training lines are NOT cancelled. |
| Save fields used | **MEASURED** `1941.6_Jun.hoi4`, `1942.6_Jun.hoi4` | Every `units/division` stores `army_manpower/{army_manpower_value, army_manpower_need}` with per-tag `{tag, value}`. Every `deployment/.../military_deployment_line/military_deployment` stores the same two blocks (`amount=1` in 100% of lines across all 47 saves). `free_mp` = `sum(controlled states manpower_pool/available) + countries/TAG/manpower/current` (`140d62e70.c:15-41`). |
| Max-manpower cross-check | **MEASURED** `1941.6_Jun.hoi4` vs `common/units/*.txt` | Summed `manpower` of all `regiments + support + regimental_support` sub-units for all **819 deployed divisions** across all 8 majors: **0 mismatches, 0 men error (0.0000%)** against `army_manpower_need` (e.g., GER 169 divs = 2,823,300; SOV 328 divs = 5,697,600; ENG 62 divs = 1,071,400). GER `free_mp = 357,630` matches `ger-armor-training.md` exactly. |
| Unverified template filter | **ASSUMED** `141397080.c:313` | `FUN_140bf66d0` is not decompiled; `*(int*)(lVar22 + 0x5b8) != 0` is assumed true for all standard non-empty templates. Also, monthly saves (day 1, 02:00) cannot observe intra-month troughs that recover before month-end, and this baseline campaign ran under old defines (`DEPLOYED_UNIT_MANPOWER_RATIO_TO_BUFFER_WARTIME = 0.20`, `MIN_MANPOWER_TO_BUILD_UNITS = 0.70`). |

## 2. Per-Major Summary (47 Months: 1941.1 – 1944.11)

Columns compare **domestic engine `puVar26`** (`deployed_mean_mp_pct`, unweighted mean of own-tag deployed divisions), `deployed_total_mp_pct` (`sum(val)/sum(need)` across all deployed divisions), and hypothetical `with_queue_mean_mp_pct` (unweighted mean if domestic training lines were also averaged into `puVar26`).

| Major | Min `dep_mean` (= `puVar26`) | Date of Min | Free MP at Min | Law at Min | Min `dep_tot` | Min `with_queue` | Months `<90%` (`dep_mean` / `dep_tot` / `with_q`) | Months `90–93%` (`dep_mean` / `with_q`) | Min `free_mp` (date) |
| --- | ---: | --- | ---: | --- | ---: | ---: | :---: | :---: | --- |
| **GER** | 91.35% | 1941.11.1 | 649,428 | `service_by_requirement` | 91.35% (1941.11.1) | 92.34% (1941.11.1) | 0 / 0 / 0 | 1 / 1 | 357,630 (1941.6.1) |
| **SOV** | 89.52% | 1944.4.1 | 1,680,362 | `service_by_requirement` | 89.04% (1944.4.1) | 89.83% (1944.4.1) | 1 / 1 / 1 | 5 / 5 | 719,255 (1941.12.1) |
| **ENG** | 79.06% | 1941.2.1 | 482,511 | `extensive_conscription` | 79.95% (1941.2.1) | 80.69% (1941.2.1) | 5 / 5 / 3 | 2 / 4 | 217,807 (1941.6.1) |
| **USA** | 92.64% | 1944.7.1 | 625,781 | `extensive_conscription` | 92.19% (1944.7.1) | 92.71% (1944.7.1) | 0 / 0 / 0 | 3 / 2 | 155,101 (1944.5.1) |
| **ITA** | 92.91% | 1943.10.1 | 307,503 | `service_by_requirement` | 92.42% (1943.10.1) | 92.91% (1943.10.1) | 0 / 0 / 0 | 1 / 1 | 307,503 (1943.10.1) |
| **JAP** | 97.08% | 1941.2.1 | 1,279,371 | `extensive_conscription` | 97.12% (1944.6.1) | 97.27% (1941.2.1) | 0 / 0 / 0 | 0 / 0 | 156,763 (1942.4.1) |
| **FRA** | 83.17% | 1944.6.1 | 223,507 | `limited_conscription` | 79.34% (1944.6.1) | 86.91% (1944.6.1) | 3 / 6 / 2 | 4 / 4 | 95,453 (1941.3.1) |
| **CHI** | 96.12% | 1944.6.1 | 868,472 | `service_by_requirement` | 96.22% (1944.5.1) | 96.12% (1944.6.1) | 0 / 0 / 0 | 0 / 0 | 773,945 (1944.8.1) |

## 3. All `< 90%` Episodes (Chronological)

Every major-month where **any** of `deployed_mean_mp_pct` (domestic `puVar26`), `deployed_total_mp_pct`, or `with_queue_mean_mp_pct` dropped below 90.0%. All values **MEASURED** from savegame `units`, `deployment`, `states`, and `politics` blocks.

| Date | Major | Divs (own) | `dep_mean` (= `puVar26`) | `dep_tot` | `with_queue` | Queue lines (underfilled) | Divs `<90%` | Min div % | Free MP | Conscription Law | Cause / Notes |
| --- | --- | ---: | ---: | ---: | ---: | :---: | ---: | ---: | ---: | --- | --- |
| 1941.1.1 | **ENG** | 32 (30) | **89.67%** | **89.54%** | 91.15% | 5 (0) | 6 | 19.8% | 930,181 | `extensive_conscription` | Post-1940 rebuild / partial divisions; queue at 100% pulls `with_q` > 90% |
| 1941.2.1 | **ENG** | 61 (59) | **79.06%** | **79.95%** | **80.69%** | 5 (0) | 19 | 3.1% | 482,511 | `extensive_conscription` | +29 divs in 1 mo (13 `Reserve Divisíon` at 3–35% MP, never fought) |
| 1941.3.1 | **ENG** | 60 (58) | **85.31%** | **85.73%** | **86.48%** | 5 (0) | 18 | 2.6% | 405,075 | `extensive_conscription` | Reserve divisions reinforcing from Feb spawn wave |
| 1941.4.1 | **ENG** | 60 (58) | **89.84%** | **89.18%** | 90.65% | 5 (0) | 13 | 12.5% | 304,658 | `extensive_conscription` | Tail of Reserve div reinforcement; `with_q` > 90% |
| 1942.10.1 | **FRA** | 8 (8) | 90.62% | **87.42%** | 90.62% | 0 (0) | 1 | 25.0% | 140,315 | `limited_conscription` | Only `dep_tot` <90% (1/8 large 18.5k inf div partial); `puVar26` = 90.62% |
| 1942.11.1 | **FRA** | 8 (8) | 90.78% | **87.63%** | 90.78% | 0 (0) | 1 | 26.2% | 257,605 | `limited_conscription` | Only `dep_tot` <90% (1/8 large inf div partial); `puVar26` = 90.78% |
| 1943.2.1 | **FRA** | 7 (7) | 90.00% | **88.98%** | 90.00% | 0 (0) | 1 | 30.0% | 237,370 | `limited_conscription` | Only `dep_tot` <90% (1/7 large inf div partial); `puVar26` = 90.00% |
| 1944.4.1 | **SOV** | 461 (460) | **89.52%** | **89.04%** | **89.83%** | 14 (0) | 248 | 52.8% | 1,680,362 | `service_by_requirement` | Heavy Eastern Front combat: 248/460 divs <90% (last combat late Mar 1944) |
| 1944.6.1 | **FRA** | 7 (7) | **83.17%** | **79.34%** | **86.91%** | 2 (0) | 3 | 54.0% | 223,507 | `limited_conscription` | Free France (7 divs): 3 `Infantry template F` at 54–64% MP (last combat 1940.6) |
| 1944.7.1 | **FRA** | 7 (7) | **86.77%** | **88.05%** | **89.71%** | 2 (0) | 2 | 23.3% | 211,200 | `limited_conscription` | Free France (7 divs): 2 partial infantry divs |
| 1944.8.1 | **ENG** | 133 (127) | **89.05%** | **88.55%** | **89.62%** | 7 (0) | 35 | 8.8% | 1,235,046 | `all_adults_serve` | 35/127 divs <90% (mix of 1944 combat + newly spawned/upgraded inf/airborne) |
| 1944.11.1 | **FRA** | 7 (7) | **89.02%** | **86.72%** | 91.46% | 2 (0) | 1 | 23.2% | 513,963 | `limited_conscription` | Free France (7 divs): 1 partial div; 2 full queue lines lift `with_q` > 90% |

## 4. Near-Miss Band (`90.0% – 93.0%` on `dep_mean` or `with_queue`)

| Date | Major | Divs (own) | `dep_mean` (= `puVar26`) | `dep_tot` | `with_queue` | Queue lines | Divs `<90%` | Free MP | Law |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1941.1.1 | ENG | 32 (30) | 89.67% | 89.54% | 91.15% | 5 | 6 | 930,181 | `extensive_conscription` |
| 1941.4.1 | ENG | 60 (58) | 89.84% | 89.18% | 90.65% | 5 | 13 | 304,658 | `extensive_conscription` |
| 1941.9.1 | ENG | 64 (62) | 92.19% | 91.35% | 92.77% | 5 | 8 | 748,643 | `service_by_requirement` |
| 1941.10.1 | SOV | 442 (440) | 92.35% | 92.16% | 92.42% | 4 | 140 | 1,312,532 | `extensive_conscription` |
| 1941.11.1 | GER | 178 (178) | 91.35% | 91.35% | 92.34% | 23 | 68 | 649,428 | `service_by_requirement` |
| 1941.11.1 | SOV | 441 (439) | 90.13% | 90.03% | 90.17% | 2 | 165 | 969,808 | `extensive_conscription` |
| 1942.10.1 | FRA | 8 (8) | 90.62% | 87.42% | 90.62% | 0 | 1 | 140,315 | `limited_conscription` |
| 1942.11.1 | FRA | 8 (8) | 90.78% | 87.63% | 90.78% | 0 | 1 | 257,605 | `limited_conscription` |
| 1943.2.1 | FRA | 7 (7) | 90.00% | 88.98% | 90.00% | 0 | 1 | 237,370 | `limited_conscription` |
| 1943.9.1 | USA | 101 (101) | 92.93% | 93.07% | 93.79% | 14 | 16 | 1,815,136 | `USA_selective_service` |
| 1943.10.1 | SOV | 437 (436) | 92.03% | 91.63% | 92.25% | 12 | 204 | 4,095,281 | `service_by_requirement` |
| 1943.10.1 | ITA | 36 (36) | 92.91% | 92.42% | 92.91% | 0 | 5 | 307,503 | `service_by_requirement` |
| 1943.11.1 | FRA | 7 (7) | 92.32% | 95.90% | 94.62% | 3 | 1 | 203,910 | `limited_conscription` |
| 1944.5.1 | USA | 176 (176) | 92.77% | 92.72% | 92.81% | 1 | 49 | 155,101 | `extensive_conscription` |
| 1944.7.1 | ENG | 133 (127) | 90.74% | 90.44% | 91.02% | 4 | 23 | 1,149,305 | `all_adults_serve` |
| 1944.7.1 | USA | 209 (209) | 92.64% | 92.19% | 92.71% | 2 | 43 | 625,781 | `extensive_conscription` |
| 1944.8.1 | SOV | 466 (464) | 90.36% | 90.10% | 90.55% | 9 | 198 | 1,985,315 | `all_adults_serve` |
| 1944.10.1 | SOV | 465 (463) | 90.83% | 90.48% | 90.99% | 8 | 201 | 3,320,390 | `all_adults_serve` |
| 1944.11.1 | FRA | 7 (7) | 89.02% | 86.72% | 91.46% | 2 | 1 | 513,963 | `limited_conscription` |

## 5. Training Queue Underfill & Structural Observations

- **MEASURED** Across all **376 major-months**, only **3** observations had any training line below 100% manpower: `1941.2 SOV` (1/29 lines, `dep_mean=100.00%`), `1943.12 ITA` (1/3 lines, `dep_mean=96.97%`), and `1944.5 ENG` (2/3 lines, `dep_mean=96.56%`). **0** training lines were ever `< 25%` filled in any save.
- **MEASURED** Every single `< 90%` episode in the baseline campaign occurred with **large positive free manpower** (211k–1.68M men) and **0 underfilled training lines**. The causes were (a) newly spawned/upgraded divisions reinforcing up (`ENG 1941.1–4`, `ENG 1944.8`, `FRA`), or (b) intense front-line combat losses outpacing daily reinforcement throughput (`SOV 1944.4`, 248/460 divs `<90%`).
- **DERIVED** Consequence for `MIN_MANPOWER_TO_BUILD_UNITS = 0.9` + `DEPLOYED_UNIT_MANPOWER_RATIO_TO_BUFFER_WARTIME = 0.0`: in the baseline (buffer=0.20), the `< 90%` gate would have fired rarely (only 9 of 376 major-months on `puVar26`, 0 for GER/USA/ITA/JAP/CHI), temporarily halting new line additions during ENG's 1941 Reserve spawn wave (4 months), SOV's Apr 1944 offensive trough (1 month), ENG's Aug 1944 peak (1 month), and Free France's 7-div artifact (3 months) — while sparing all 100%-manned training lines already in queue. However, **ASSUMED** under `buffer = 0.0`, majors whose baseline `free_mp` dipped to 155k–358k (GER 1941.6 = 358k, ENG 1941.6 = 218k, JAP 1942.4 = 157k, USA 1944.5 = 155k, ITA 1943.10 = 308k) will train further down toward 0 free manpower; once free manpower hits 0 during active combat, deployed fill will drop faster and more frequently below 90% than observed in this buffered baseline.
- **MEASURED** Expeditionary / foreign-manpower divisions (`own_need == 0`) had negligible impact on unweighted means: max `|own_mean - all_mean|` was `0.000pp` (GER, USA, ITA, FRA), `0.062pp` (SOV), `0.122pp` (CHI), `0.327pp` (JAP), and `1.540pp` (ENG 1942.1, when both were >98%).

## 6. Full 47-Month Reference Matrix (`dep_mean% / with_q% | free_mp | law`)

Cell format: `dep_mean%` (`with_q%` if different by >=0.05pp) / `free_mp` (`law`). Bold = `< 90%` on `dep_mean`.

| Date | GER | SOV | ENG | USA | ITA | JAP | FRA | CHI |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1941.1.1 | 100.0% / 885k (extensive) | 100.0% / 2.69M (limited) | **89.7%**(91.1%) / 930k (extensive) | 100.0% / 1.34M (volunteer) | 96.8%(96.8%) / 996k (extensive) | 97.4%(97.5%) / 1.26M (extensive) | 100.0% / 104k (limited) | 97.6% / 1.30M (service_req) |
| 1941.2.1 | 100.0% / 697k (extensive) | 100.0% / 2.52M (limited) | **79.1%**(80.7%) / 483k (extensive) | 100.0% / 1.72M (volunteer) | 95.8%(95.8%) / 978k (extensive) | 97.1%(97.3%) / 1.28M (extensive) | 100.0% / 98k (limited) | 99.1% / 929k (service_req) |
| 1941.3.1 | 100.0% / 737k (extensive) | 100.0% / 2.47M (limited) | **85.3%**(86.5%) / 405k (extensive) | 100.0% / 1.69M (volunteer) | 95.8%(95.9%) / 974k (extensive) | 99.2%(99.3%) / 1.25M (extensive) | 100.0% / 95k (limited) | 99.8% / 1.13M (service_req) |
| 1941.4.1 | 100.0% / 584k (extensive) | 100.0% / 2.33M (limited) | **89.8%**(90.6%) / 305k (extensive) | 100.0% / 1.69M (volunteer) | 98.2%(98.3%) / 961k (extensive) | 99.7% / 1.43M (extensive) | 100.0% / 120k (limited) | 99.9% / 1.13M (service_req) |
| 1941.5.1 | 99.9% / 479k (extensive) | 100.0% / 2.27M (limited) | 93.1%(93.6%) / 255k (extensive) | 100.0% / 1.65M (volunteer) | 99.9% / 985k (extensive) | 99.7% / 1.73M (extensive) | 100.0% / 120k (limited) | 99.9% / 1.14M (service_req) |
| 1941.6.1 | 100.0% / 358k (extensive) | 100.0% / 2.25M (limited) | 98.2%(98.2%) / 218k (service_req) | 100.0% / 1.64M (volunteer) | 100.0% / 965k (extensive) | 99.7% / 2.02M (extensive) | 100.0% / 116k (limited) | 99.9% / 1.14M (service_req) |
| 1941.7.1 | 98.7% / 361k (extensive) | 98.9%(98.9%) / 811k (extensive) | 95.5%(95.7%) / 414k (service_req) | 100.0% / 1.64M (volunteer) | 100.0% / 965k (extensive) | 99.0%(99.1%) / 2.06M (extensive) | 100.0% / 115k (limited) | 99.9% / 1.14M (service_req) |
| 1941.8.1 | 98.9% / 447k (service_req) | 96.1%(96.1%) / 1.96M (extensive) | 95.3%(95.6%) / 557k (service_req) | 100.0% / 1.63M (volunteer) | 100.0% / 951k (extensive) | 99.5% / 2.05M (extensive) | 100.0% / 116k (limited) | 99.9% / 1.15M (service_req) |
| 1941.9.1 | 98.6% / 563k (service_req) | 94.3%(94.3%) / 1.63M (extensive) | 92.2%(92.8%) / 749k (service_req) | 100.0% / 1.61M (volunteer) | 100.0% / 1.05M (extensive) | 99.7% / 2.03M (extensive) | 100.0% / 116k (limited) | 99.9% / 1.15M (service_req) |
| 1941.10.1 | 94.7%(95.1%) / 580k (service_req) | 92.3%(92.4%) / 1.31M (extensive) | 96.1%(96.5%) / 873k (service_req) | 96.5%(97.0%) / 1.59M (volunteer) | 100.0% / 1.20M (extensive) | 99.7% / 1.98M (extensive) | 100.0% / 118k (limited) | 99.9% / 1.16M (service_req) |
| 1941.11.1 | 91.3%(92.3%) / 649k (service_req) | 90.1% / 970k (extensive) | 98.8%(98.9%) / 987k (service_req) | 98.6%(98.8%) / 1.57M (volunteer) | 100.0% / 1.19M (extensive) | 99.8% / 2.00M (extensive) | 100.0% / 120k (limited) | 99.9% / 1.17M (service_req) |
| 1941.12.1 | 99.5%(99.5%) / 639k (service_req) | 97.6% / 719k (service_req) | 98.8%(99.0%) / 1.13M (service_req) | 99.1%(99.3%) / 1.52M (volunteer) | 100.0% / 1.19M (extensive) | 98.2%(98.4%) / 1.99M (extensive) | 100.0% / 121k (limited) | 99.9% / 1.17M (service_req) |
| 1942.1.1 | 99.7% / 944k (service_req) | 99.8% / 1.38M (service_req) | 99.8% / 1.28M (service_req) | 99.9% / 1.95M (USA_sel_svc) | 100.0% / 1.18M (extensive) | 99.5% / 914k (extensive) | 100.0% / 123k (limited) | 99.9% / 1.17M (service_req) |
| 1942.2.1 | 99.8% / 1.16M (service_req) | 100.0% / 2.36M (service_req) | 99.7% / 1.47M (service_req) | 93.8%(94.7%) / 2.01M (USA_sel_svc) | 100.0% / 1.15M (extensive) | 99.8% / 548k (extensive) | 100.0% / 126k (limited) | 99.9% / 1.17M (service_req) |
| 1942.3.1 | 99.8% / 1.32M (service_req) | 100.0% / 3.11M (service_req) | 99.2%(99.3%) / 1.53M (service_req) | 93.1%(94.0%) / 1.94M (USA_sel_svc) | 100.0% / 1.15M (extensive) | 99.8% / 204k (extensive) | 100.0% / 126k (limited) | 99.9% / 1.18M (service_req) |
| 1942.4.1 | 99.8% / 1.33M (service_req) | 99.9% / 3.95M (service_req) | 96.8%(97.2%) / 1.39M (service_req) | 95.9%(96.4%) / 1.92M (USA_sel_svc) | 99.7% / 1.14M (extensive) | 100.0% / 157k (service_req) | 100.0% / 122k (limited) | 99.9% / 1.18M (service_req) |
| 1942.5.1 | 99.7% / 1.10M (service_req) | 99.9% / 4.99M (service_req) | 98.1%(98.3%) / 1.38M (service_req) | 97.8%(98.1%) / 1.90M (USA_sel_svc) | 100.0% / 1.14M (extensive) | 99.8% / 469k (service_req) | 100.0% / 131k (limited) | 99.9% / 1.19M (service_req) |
| 1942.6.1 | 99.8% / 773k (service_req) | 99.9% / 5.83M (service_req) | 99.4%(99.5%) / 1.36M (service_req) | 98.1%(98.3%) / 1.87M (USA_sel_svc) | 100.0% / 1.13M (extensive) | 100.0% / 438k (service_req) | 100.0% / 133k (limited) | 99.9% / 1.19M (service_req) |
| 1942.7.1 | 98.2%(98.3%) / 781k (service_req) | 97.6% / 6.47M (service_req) | 100.0% / 1.34M (service_req) | 98.3%(98.5%) / 1.86M (USA_sel_svc) | 100.0% / 1.11M (extensive) | 99.9% / 660k (service_req) | 100.0% / 134k (limited) | 99.9% / 1.19M (service_req) |
| 1942.8.1 | 95.0% / 725k (service_req) | 97.5% / 7.22M (service_req) | 100.0% / 1.31M (service_req) | 99.1%(99.2%) / 2.04M (USA_sel_svc) | 98.7% / 1.11M (extensive) | 99.3% / 851k (service_req) | 100.0% / 134k (limited) | 97.5% / 1.19M (service_req) |
| 1942.9.1 | 94.7% / 413k (service_req) | 97.2%(97.3%) / 7.84M (service_req) | 100.0% / 1.18M (service_req) | 99.5%(99.5%) / 2.58M (USA_sel_svc) | 99.1% / 1.10M (extensive) | 98.7% / 1.18M (service_req) | 100.0% / 136k (limited) | 99.5% / 1.14M (service_req) |
| 1942.10.1 | 99.7% / 542k (all_adults) | 99.8% / 7.35M (service_req) | 100.0% / 1.17M (service_req) | 99.2%(99.3%) / 2.99M (USA_sel_svc) | 99.8% / 1.08M (extensive) | 98.3% / 1.48M (service_req) | 90.6% / 140k (limited) | 99.1% / 1.14M (service_req) |
| 1942.11.1 | 99.7% / 834k (all_adults) | 97.5%(97.6%) / 7.09M (service_req) | 97.8%(98.2%) / 1.10M (service_req) | 99.5%(99.6%) / 2.85M (USA_sel_svc) | 98.9% / 1.26M (extensive) | 98.8% / 1.78M (service_req) | 90.8% / 258k (limited) | 99.7% / 1.13M (service_req) |
| 1942.12.1 | 99.5% / 818k (all_adults) | 99.3% / 6.69M (service_req) | 97.9%(98.2%) / 1.04M (service_req) | 99.1%(99.2%) / 2.81M (USA_sel_svc) | 99.5% / 1.25M (extensive) | 98.9% / 1.94M (service_req) | 96.6% / 250k (limited) | 99.9% / 1.13M (service_req) |
| 1943.1.1 | 99.4%(99.4%) / 963k (all_adults) | 98.4% / 7.20M (service_req) | 98.8%(99.0%) / 1.01M (service_req) | 100.0% / 2.73M (USA_sel_svc) | 100.0% / 1.23M (extensive) | 98.9% / 1.95M (service_req) | 100.0% / 245k (limited) | 99.9% / 1.13M (service_req) |
| 1943.2.1 | 98.3%(98.4%) / 1.26M (all_adults) | 95.6%(95.7%) / 7.15M (service_req) | 99.3%(99.4%) / 919k (service_req) | 99.3%(99.4%) / 2.65M (USA_sel_svc) | 100.0% / 1.22M (extensive) | 99.0% / 1.94M (service_req) | 90.0% / 237k (limited) | 99.9% / 1.14M (service_req) |
| 1943.3.1 | 99.0%(99.0%) / 1.52M (all_adults) | 98.7% / 6.82M (service_req) | 99.9% / 888k (service_req) | 96.7%(97.1%) / 2.53M (USA_sel_svc) | 100.0% / 1.22M (extensive) | 98.4% / 2.02M (service_req) | 94.3% / 224k (limited) | 99.7% / 1.14M (service_req) |
| 1943.4.1 | 97.7%(97.8%) / 1.71M (all_adults) | 98.2%(98.3%) / 6.29M (service_req) | 99.6% / 884k (service_req) | 98.1%(98.3%) / 2.43M (USA_sel_svc) | 100.0% / 1.21M (extensive) | 99.1% / 1.99M (service_req) | 98.6% / 218k (limited) | 99.9% / 1.14M (service_req) |
| 1943.5.1 | 97.7%(97.8%) / 1.83M (all_adults) | 95.3%(95.4%) / 6.16M (service_req) | 99.9% / 860k (service_req) | 98.2%(98.5%) / 2.32M (USA_sel_svc) | 100.0% / 1.20M (extensive) | 98.6% / 1.99M (service_req) | 100.0% / 217k (limited) | 99.9% / 1.15M (service_req) |
| 1943.6.1 | 98.8%(98.8%) / 2.05M (all_adults) | 95.6%(95.8%) / 5.56M (service_req) | 100.0% / 848k (service_req) | 99.7% / 2.51M (USA_sel_svc) | 100.0% / 1.19M (extensive) | 99.1% / 2.08M (service_req) | 100.0% / 218k (limited) | 99.9% / 1.15M (service_req) |
| 1943.7.1 | 98.6%(98.7%) / 2.06M (all_adults) | 97.1%(97.2%) / 5.17M (service_req) | 99.7% / 846k (service_req) | 99.7% / 2.35M (USA_sel_svc) | 100.0% / 1.19M (extensive) | 99.4% / 2.21M (service_req) | 100.0% / 219k (limited) | 99.9% / 1.15M (service_req) |
| 1943.8.1 | 98.5%(98.6%) / 1.82M (all_adults) | 96.8%(96.9%) / 4.68M (service_req) | 99.9% / 637k (service_req) | 95.9%(96.4%) / 1.97M (USA_sel_svc) | 99.8% / 1.17M (extensive) | 99.5% / 2.19M (service_req) | 100.0% / 199k (limited) | 99.9% / 1.16M (service_req) |
| 1943.9.1 | 98.1% / 1.83M (all_adults) | 94.8%(94.9%) / 4.37M (service_req) | 98.8% / 602k (service_req) | 92.9%(93.8%) / 1.82M (USA_sel_svc) | 99.6% / 1.16M (extensive) | 99.8% / 2.17M (service_req) | 100.0% / 202k (limited) | 99.9% / 1.16M (service_req) |
| 1943.10.1 | 96.3%(96.5%) / 1.52M (all_adults) | 92.0%(92.2%) / 4.10M (service_req) | 97.5% / 433k (service_req) | 94.2%(94.8%) / 1.45M (USA_sel_svc) | 92.9% / 308k (service_req) | 99.6% / 2.15M (service_req) | 100.0% / 204k (limited) | 99.9% / 1.17M (service_req) |
| 1943.11.1 | 96.1%(96.3%) / 1.37M (all_adults) | 93.3%(93.5%) / 3.45M (service_req) | 97.3% / 339k (service_req) | 94.5%(95.1%) / 1.34M (USA_sel_svc) | 93.4% / 415k (service_req) | 100.0% / 2.08M (service_req) | 92.3%(94.6%) / 204k (limited) | 99.9% / 1.17M (service_req) |
| 1943.12.1 | 95.7%(96.1%) / 1.03M (all_adults) | 93.5%(93.7%) / 2.98M (service_req) | 98.9% / 315k (all_adults) | 96.9%(97.2%) / 960k (USA_sel_svc) | 97.0% / 524k (service_req) | 99.9% / 2.08M (service_req) | 100.0% / 206k (limited) | 99.9% / 1.18M (service_req) |
| 1944.1.1 | 96.7%(96.9%) / 995k (all_adults) | 93.6%(93.7%) / 2.62M (service_req) | 98.7%(98.8%) / 412k (all_adults) | 98.1%(98.3%) / 827k (USA_sel_svc) | 98.6%(98.7%) / 544k (service_req) | 99.9% / 2.07M (service_req) | 100.0% / 210k (limited) | 99.9% / 1.18M (service_req) |
| 1944.2.1 | 99.0% / 908k (all_adults) | 97.5%(97.6%) / 2.04M (service_req) | 97.0%(97.1%) / 587k (all_adults) | 97.1%(97.2%) / 651k (USA_sel_svc) | 97.0%(97.2%) / 649k (service_req) | 100.0% / 2.06M (service_req) | 100.0% / 212k (limited) | 99.9% / 1.15M (service_req) |
| 1944.3.1 | 98.2% / 878k (all_adults) | 94.2%(94.4%) / 1.85M (service_req) | 95.7%(95.9%) / 691k (all_adults) | 96.7%(96.8%) / 445k (USA_sel_svc) | 98.2%(98.3%) / 691k (service_req) | 99.9% / 2.10M (service_req) | 100.0% / 214k (limited) | 99.9% / 1.17M (service_req) |
| 1944.4.1 | 95.7% / 867k (all_adults) | **89.5%**(89.8%) / 1.68M (service_req) | 96.1%(96.2%) / 865k (all_adults) | 96.3%(96.4%) / 397k (USA_sel_svc) | 100.0% / 903k (service_req) | 99.8% / 2.02M (service_req) | 100.0% / 220k (limited) | 99.9% / 1.18M (service_req) |
| 1944.5.1 | 97.1% / 640k (all_adults) | 94.7% / 935k (service_req) | 96.6% / 1.02M (all_adults) | 92.8% / 155k (extensive) | 100.0% / 1.23M (service_req) | 98.6%(98.7%) / 2.03M (service_req) | 100.0% / 221k (limited) | 96.2%(96.3%) / 1.16M (service_req) |
| 1944.6.1 | 98.3% / 571k (scraping) | 94.3% / 818k (all_adults) | 95.0%(95.1%) / 1.23M (all_adults) | 95.1% / 496k (extensive) | 99.2%(99.3%) / 1.30M (service_req) | 97.4%(97.5%) / 2.00M (service_req) | **83.2%**(86.9%) / 224k (limited) | 96.1% / 868k (service_req) |
| 1944.7.1 | 99.4% / 921k (scraping) | 99.8% / 1.04M (all_adults) | 90.7%(91.0%) / 1.15M (all_adults) | 92.6%(92.7%) / 626k (extensive) | 99.3%(99.4%) / 1.29M (service_req) | 98.2%(98.3%) / 1.47M (service_req) | **86.8%**(89.7%) / 211k (limited) | 98.5% / 810k (service_req) |
| 1944.8.1 | 96.0%(96.2%) / 1.17M (scraping) | 90.4%(90.5%) / 1.99M (all_adults) | **89.0%**(89.6%) / 1.24M (all_adults) | 94.9%(95.0%) / 406k (extensive) | 98.8%(98.9%) / 1.30M (service_req) | 98.9% / 1.42M (service_req) | 96.2%(97.0%) / 217k (limited) | 99.5% / 774k (service_req) |
| 1944.9.1 | 96.3%(96.5%) / 1.50M (scraping) | 99.9% / 2.21M (all_adults) | 95.3%(95.6%) / 1.18M (all_adults) | 94.2%(94.2%) / 481k (service_req) | 98.5%(98.7%) / 1.30M (service_req) | 99.3% / 1.35M (service_req) | 93.6%(95.0%) / 293k (limited) | 100.0% / 787k (service_req) |
| 1944.10.1 | 94.7%(95.0%) / 1.83M (scraping) | 90.8%(91.0%) / 3.32M (all_adults) | 97.8%(98.0%) / 1.07M (all_adults) | 96.3% / 809k (service_req) | 99.4% / 1.29M (service_req) | 99.0% / 1.32M (service_req) | 97.5%(98.0%) / 489k (limited) | 100.0% / 789k (service_req) |
| 1944.11.1 | 94.4%(94.7%) / 2.15M (scraping) | 94.8%(94.8%) / 3.77M (all_adults) | 99.1%(99.2%) / 984k (all_adults) | 97.2%(97.3%) / 1.17M (service_req) | 98.7%(98.7%) / 1.28M (service_req) | 98.8% / 1.32M (service_req) | **89.0%**(91.5%) / 514k (limited) | 100.0% / 793k (service_req) |
