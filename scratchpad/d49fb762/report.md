# Aircraft production in observer campaign d49fb762

**MEASURED** WA Beta GITHUB, game 1.20.2.0 (f2ed). Autosaves 1936.02.01 through 1941.01.01, 60 consecutive months, campaign d49fb762-5e93-43a0-8c69-f2f9bbc8d798. The user is assigned to --- at both endpoints. Save dates identify the snapshots because autosave filenames rotate.

**DERIVED** Each production line was joined to the same save?s equipment registry by equipment_variant_index. The comparison uses occupied module slots against 73 land CAS and 73 heavy fighter or attacker definitions. An observation means one line in one monthly save. Active means at least one assigned factory. Counts do not measure aircraft delivered.

| Country | Airframe | Equipment ID | Loadout | First active | Last active | Active observations | Inactive observations | Peak factories |
|---|---|---:|---|---|---|---:|---:|---:|
| **DERIVED** ENG | ENG_gordon_airframe | 3191 | cas | 1936.2 | 1936.2 | 1 | 0 | 1 |
| **DERIVED** FRA | FRA_br_691_airframe | 3745 | standard | - | - | 0 | 12 | 0 |
| **DERIVED** FRA | FRA_br_693_airframe | 4003 | standard | 1940.2 | 1940.5 | 4 | 4 | 3 |
| **DERIVED** GER | GER_bf_110_b1_airframe | 3808 | interceptor | 1939.4 | 1940.6 | 15 | 3 | 5 |
| **DERIVED** GER | GER_bf_110_c4_airframe | 4275 | interceptor | 1940.7 | 1940.10 | 4 | 3 | 27 |
| **DERIVED** GER | GER_hs_123_airframe | 3193 | cas | 1936.2 | 1937.4 | 15 | 0 | 3 |
| **DERIVED** GER | GER_ju_87_a2_airframe | 3375 | cas | 1937.5 | 1938.5 | 13 | 0 | 10 |
| **DERIVED** GER | GER_ju_87_b2_airframe | 3646 | cas | 1938.6 | 1941.1 | 32 | 0 | 63 |
| **DERIVED** ITA | ITA_ba_65_airframe | 3352 | cas | 1937.2 | 1940.5 | 40 | 0 | 21 |
| **DERIVED** ITA | ITA_ba_88_airframe | 4124 | interceptor | 1940.5 | 1941.1 | 9 | 1 | 2 |
| **DERIVED** ITA | ITA_ca_307_airframe | 3196 | cas | 1936.2 | 1937.1 | 10 | 2 | 2 |
| **DERIVED** JAP | JAP_ki_3_airframe | 3192 | cas | 1936.8 | 1937.11 | 16 | 6 | 4 |
| **DERIVED** SOV | SOV_r_5sh_airframe | 3195 | cas | 1936.2 | 1940.5 | 52 | 0 | 12 |
| **DERIVED** SOV | SOV_su_2_airframe | 4246 | cas | 1940.6 | 1941.1 | 8 | 0 | 39 |
| **DERIVED** VIC | FRA_br_693_airframe | 4303 | standard | 1940.7 | 1941.1 | 7 | 0 | 1 |

**DERIVED** First and last active dates need not be continuous. All 187 active CAS observations and 28 interceptor observations match the scripted variant. All 11 active standard observations match the original loadout. Every active restricted line had a separate base ID without an obsolete flag. No escort line appeared.

**MEASURED** Britain registered Beaufighter Mk I IDs 4718 and 4719 in November 1940. Italy?s Ba.65 ID 3352 carried obsolete=yes while factories remained assigned from July 1938 through May 1940.

**DERIVED** In [the monthly data](production.csv), target means the exact restricted design and both means the standard target equals the base. The [saved registry](registry.json) contains the alternatives. The [expected module lists](targets.json) were read from the working tree. Monthly snapshots cannot rule out switches between saves or identify which rule drove the selection.
