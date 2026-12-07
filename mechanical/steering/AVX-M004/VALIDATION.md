# AVX-M004 — CAD and Kinematic Validation

**Date:** 2026-12-07  
**Status:** Preliminary — author-reported motion pass; hardware fit and manufacturing gates open.

## Evidence and method

- Source: `AVX-M004 — Ackermann Steering(2).step` and `AVX-M004 — Ackermann Steering(2).f3z`, supplied by the author. STEP header identifies Autodesk export dated 2026-12-07; product name identifies v24.
- F3Z: outer ZIP integrity check passed. Manifest identifies the root design at version 24 and linked servo v5 and metal horn v4; all three F3D members are present. Inner preview compression is not supported by the inspection environment; no native Fusion runtime was available to replay joints or assess timeline health.
- STEP: CadQuery/OpenCASCADE import, six named component occurrences and six valid solids. Bounds, cylindrical face radii, centres and axial extents measured in assembly coordinates. Pairwise solid intersections (15 pairs) checked at the exported pose; no intersection volume above 0.00001 mm³. This is not a dynamic collision check and does not include omitted hardware.
- Motion evidence: author's report that the redesigned mechanism steers correctly. No current-revision motion video or measured angle log was supplied. The independent mathematical sweep is a nominal rigid-planar model, not a replay of Fusion.

## Component integrity

| STEP component | Bounding dimensions X × Y × Z (mm) | Volume (mm³) |
|---|---:|---:|
| Steering_Arm_Left | 21.580 × 36.482 × 5.000 | 1582.30 |
| Steering_Tie_Rod | 187.840 × 15.000 × 6.000 | 8703.93 |
| Front_Axle_TEST_REFERENCE | 202.000 × 12.000 × 5.000 | 11654.94 |
| Servo_Hub | 22.000 × 22.000 × 8.000 | 1450.97 |
| Steering_Arm_Right2 | 21.580 × 36.482 × 5.000 | 1582.30 |
| Servo_HUB_CONNECTOR | 31.000 × 37.500 × 6.000 | 2456.32 |

Assembly envelope: 206.000 × 41.982 × 19.980 mm, excluding hidden servo, bearings, fasteners, wheels and suspension. Dimensions are at the exported neutral pose; not swept envelopes.

## Dimensional checks and open issues

| Feature | Measured STEP geometry | Assessment |
|---|---|---|
| Kingpin centres | X ±95, Y 130 | 190 mm spacing matches target |
| Tie rod centres | X ±86.4202, Y 106.5184 | 172.840 mm spacing |
| Steering arm centre distance | 25.000 mm | Matches nominal geometry |
| Kingpin bearing pockets | Ø12, 4 mm total seat depth incl. 0.5 mm entrance chamfer; Ø6 bottom clearance | Nominal 604ZZ size; verify actual bearing shoulders and seating tolerance |
| Arm housing / thickness | Ø16 outer at kingpin; 5 mm total; 1 mm floor | Less than earlier Ø19 / 6 mm proposal. 2 mm nominal radial wall before chamfer; strength and retention open |
| Tie rod bearing pockets | Ø10, 4 mm total seat depth incl. 0.5 mm entrance chamfer; Ø6 clearance | Nominal 623ZZ size; verify outer-ring support |
| Tie rod housing / thickness | Ø15 outer; 6 mm total; 2 mm floor | 2.5 mm nominal radial wall before chamfer |
| Central bearing seat | Ø12, 4 mm total seat depth incl. 0.5 mm entrance chamfer; Ø6 clearance; 6 mm total thickness | Nominal 604ZZ; pocket opens toward servo hub in this export, not opposite it as previously proposed |
| Central bearing housing | Ø15 circular region; 1.5 mm nominal radial wall before chamfer, with local arms/bosses | Reinforcement and retention need review |
| Central hub holes | Two Ø3 holes, centres X ±7.5, Y 130 | Ø12 pocket and Ø3 holes have zero nominal planar ligament at tangency (7.5 − 6 − 1.5 = 0 mm); entrance chamfer may worsen this. Revise before fabrication |
| Central slot | 5.000 mm width, approx. 13.395 mm overall length; end centres Y 104.000 and 112.395 | **6 mm MR63ZZ roller cannot fit.** Widen/reinforce or reselect roller/pin |
| Tie rod middle hole | Ø5 | Roller/pin mounting adapter required if using Ø3 shaft |
| Axle holes | Ø5.2 at each kingpin, Ø5 central | Not a direct locating fit for Ø4 shafts. Select shoulder fastener/adapter or revise holes |
| Arm tie rod holes | Ø3.2 | Candidate clearance for Ø3 hardware; fit and retention open |
| Hub axis and central pivot | Both X 0, Y 130 | Coaxial in STEP; actual servo shaft and mounting bracket absent |
| Axial nominal gaps | Arms to axle 1 mm; tie rod to arms 0.5 mm; central connector to axle 0.25 mm; tie rod to connector 0.25 mm; hub underside to connector top 0.73 mm | Positive nominal plane gaps, but spacer stack and contact with bearing rings not established |

The slot also contains a small residual cylindrical edge near its centre (observed around Y 106.5). Verify smooth straight sidewalls and end radii in Fusion before fitting a roller. Actual machining/printing tolerances are not known. Nominal face dimensions do not establish bearing fit or strength.

## Functional verification record

| Check | Evidence | Status |
|---|---|---|
| Restored linkage moves | Author report | Reported pass |
| Nominal geometry preserved | STEP measurements | Pass for measured planar centres |
| Ideal vs predicted Ackermann relationship | Analytical model; see [calculations](DESIGN_CALCULATIONS.md) | Calculated; approx. +2.15° outer angle error at target |
| Static solid overlap | STEP Boolean intersections | Pass at one pose only |
| Actual inner/outer angle measurements and bilateral limits | Not supplied | Open |
| Slot roller fit | Ø5 slot versus Ø6 proposed roller | Fail / redesign required |
| Central mounting ligament and axial retention | Geometry review | Open / redesign required |
| Bearing fits, shaft support, physical clearances | No physical tests | Open |
| Loaded servo drive / full range interference | No completed test supplied | Open |
| Suspension articulation / bump steer / wheel and tyre clearance | AVX-M005 | Open |
| FEA, load cases, fatigue and shock | Not performed | Open |

## Release gates

Before manufacturing or powered motion: resolve slot hardware and central hole ligament; verify actual bearing fits and retention; specify steel pins and spacer stack; confirm servo coaxiality, bracket stiffness and limits; measure inner/outer angle and toe in both directions; sweep for interference with all hardware; integrate independent suspension and verify bump steer through 10–15 mm target travel; establish material, wheel-load cases and strength. No physical durability, load capacity or manufacturing approval is claimed.
