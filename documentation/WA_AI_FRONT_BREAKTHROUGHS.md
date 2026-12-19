# Open tank corridors and the battle planner

**DERIVED** The first isolated experiment should shorten the discovery interval
from 72 to 24 hours in a test build, leaving attack policy and geometry alone.
The planner can raise the priority of positions around a potential cut. The
traced path supplies no order to seize a specific empty province. A faster
refresh has no demonstrated benefit if the planner already sees the cut.
No planner or global tuning change ships with the home hub work.

## Evidence boundary

**MEASURED** The existing read-only Ghidra project is HOI4 1.20.2.0, SHA-256
`7c0be4eabf7dff4b9f0196850587325668f383180ae27a6d50623ce307683ecf`.
The installed files are 1.20.2.1, SHA-256 of the executable
`d4584fdaf6593ca08696715c8fb773a87bde28727c92b6b7f796c9b01aab16fe`.
The owner requested the earlier project. All addresses below belong to .0.
The configuration numbers and strategy documentation are from the .1 install
and WA. `descriptor.mod` replaces strategies and leaves defines layered.

**ASSUMED** The two executables share these mechanisms. No dated save or
recording of a tester's breakthrough establishes the army, active orders,
unit readiness, frontage or the branch taken. No cause is assigned to an incident.

## What the planner does

| Stage | Evidence |
|---|---|
| Refresh | **MEASURED** The .0 loader `1407da400.c:47` binds `HOURS_BETWEEN_ENCIRCLEMENT_DISCOVERY` to `1433f27ac`. Its identified reader is `1415766f0.c:343–348` (caller `140c4ade0.c:95`). The counter decrements at line 76 and resets to at least one. Lines 93–100 require order type 2, expiry, a resolved object and a further successful check before clearing and rebuilding the points. Expiry alone is insufficient. |
| Geometry | **MEASURED** `1415766f0.c:127–184,188–247` collects endpoint pairs from **two** routines. `140f74400.c:29–43,72–89,129–180` requires an index span of at least eight before evaluating the first shape test. It compares an overall ratio with the upper threshold and local ratios with a multiple of that overall ratio. `1407d4e30.c:46` and `1407d4c20.c:46` identify the two settings. |
| Second path | **MEASURED** `140f74090.c:35–62,78–118` has its own span and neighbour checks. One branch uses `FRONT_CUTOFF_MIN_EDGE_PROXIMITY` on both ends of the index range (`1407d5040.c:46`). **DERIVED** A short segment can fail the first test independently of the second. The tested indices are not a measured minimum tank penetration depth. |
| Distribution | **MEASURED** `1415766f0.c:266–272` calls `1415745a0.c:125–129`. In `141579c20.c:440–519`, an assertion names `_EncirclementPoints`. Matching a point or meeting the nearby-distance condition reaches a doubling of the local value. The same routine reads the front priority distribution settings at lines 692–721 (`1409701c0.c:47`, `14096ffb0.c:47`). **DERIVED** This can change the weighting of front positions. It does not imply twice the divisions or a movement order. |
| Attack selection | **MEASURED** `1415745a0.c:169–178` dispatches separately to `141575730.c:365–386`. A candidate path calls `14156a490.c:165–193,266–284`, with mode-dependent score limits, a fort test and a special small-pocket condition. The last reads `PLAN_MIN_AUTOMATED_EMPTY_POCKET_SIZE` (`14096d460.c:47`). The low organisation threshold has a separate reader at `140c48f10.c:9` called by `141575730.c:48`. **DERIVED** Recognition alone cannot establish that a division will attack. |
| Debug observation | **MEASURED** The .0 command registration at `140003760+0x1b78` (string reference `1400052d8`) names `highlight_encirclements`. `140279d50.c:53–73` toggles display flags read by `140e8e410.c:68,80`. **ASSUMED** Its overlay corresponds to the relevant army's live point set on the tester build. Validate with a visible positive control before interpreting a blank overlay. |

## Configuration and regression risk

| Lever | Evidence and consequence |
|---|---|
| Detection | **MEASURED** Installed `common/defines/00_defines.lua:2712,2921–2923` sets 72 hours per army, upper ratio 1.5, lower multiplier 0.95 and edge proximity 2. WA has no matching override. **DERIVED** Changing the interval affects every eligible army, including other countries and other fronts. It can raise CPU cost. Reducing the upper ratio broadens the first shape test. Lowering the lower multiplier tightens its local comparison. Neither change commands a cut. |
| Pocket cleanup | **MEASURED** WA `common/defines/05_defines.lua:1445–1446` already sets `MICRO_POCKET_SIZE` to 6 and `POCKET_DISTANCE_MAX` to 10000. Installed `00_defines.lua:1037` sets the empty-pocket value to 2. **DERIVED** A corridor still connected to its source is a different test case. Changing pocket cleanup has no demonstrated effect on the two discovery routines above. |
| Broad attack permission | **MEASURED** Installed `common/ai_strategy/_documentation.md`, sections `front_control`, `front_unit_request` and `force_concentration_target_weight`, describe front execution, manual attacks, troop requests and target scoring. They expose no command in those sections for a division to occupy a specified neck province. **DERIVED** A state trigger can match a much longer front. Raising priority or forcing execution risks general attacks. |
| WA safeguards | **MEASURED** `WA_AI_MILITARY_DEFAULT_FRONT_control.txt:29–72` blocks both execution and manual attacks at priorities 10000 and 500 under equipment safeguards. `WA_AI_MILITARY_DEFAULT_FRONT_posture.txt:26–111` uses 340/350. `WA_AI_MILITARY_COUNTRY_SOV_FRONT.txt:714–817` permits manual attacks in several modes. France's Saar safeguard includes a Germany-area block against both at `WA_AI_MILITARY_COUNTRY_FRA_FRONT.txt:289–353`. China's Japan blocks set execution off at `WA_AI_MILITARY_COUNTRY_CHI_FRONT.txt:48–154`. **DERIVED** Execution off alone does not establish a ban on manual attacks. Inspect the active winner on the affected front. |
| Home reserves | **MEASURED** `WA_AI_MILITARY_sov_hubs.txt` walks state neighbours once a week and requests local reserves. **DERIVED** Those reserves can contest a destination but can also reduce the troops available to close a corridor. A thin penetration within a single state may create no new seed. |

## Discriminating test on the tester build

1. Save immediately before the breakthrough. Record the version, checksum, active mods, date,
   player, army, orders and province IDs for both shoulders, the neck and the objective.
   Use a connected one-province-wide corridor with an empty neck, a defended neck, a
   straight front, and an already sealed pocket as separate cases.
2. Run two unchanged controls from the same save. Record observations at 0, 12, 24, 48
   and 72 hours. Use `highlight_encirclements` and `imgui show ai-strategy` where
   available. Record first visible detection, adjacent defenders, organisation and
   strength, their orders, first move into the neck, actual closure, pocket destruction,
   other front gaps, losses and time per game day. A move at the tip is not a closure.
3. **ASSUMED** Late discovery is limiting. If a valid marker already precedes a missed
   cut, this explanation fails for that incident. Otherwise test only
   `NDefines.NAI.HOURS_BETWEEN_ENCIRCLEMENT_DISCOVERY = 24` in a separate build.
   Hold the hub profiles fixed. Compare two runs per build on at least two dates.
4. **ASSUMED** Geometry excludes the neck. A marker on the correct shoulder refutes
   that explanation. If absent despite a positive control, compare a long front with
   a short split front and an edge-adjacent penetration before changing any thresholds.
5. **ASSUMED** The active strategy blocks intervention. A ready adjacent unit with
   manual attacks permitted and no execution veto weakens this hypothesis. If a stop
   wins, document its trigger and equipment state. Keep the low-equipment and Saar
   safeguards. Do not apply a blanket execution override.
6. **ASSUMED** No force is available. Compare the same snapshot with only that country's
   hub switch changed and the plan refreshed. A ready adjacent unit on a front order
   provides a counterexample. Compare destination coverage as well as closure.
7. Reject a tuning change if closure does not improve beyond control variation, if
   ordinary fronts gain wasteful attacks, if port or hub coverage drops materially,
   or if simulation time deteriorates. Record unresolved overlap as inconclusive.
