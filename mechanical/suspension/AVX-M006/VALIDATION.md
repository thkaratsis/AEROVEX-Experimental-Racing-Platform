# AVX-M006 — CAD and Kinematic Validation

**Date:** 2026-12-20  
**Status:** Integrated digital prototype; static interface and manufacturing gates open.

## Evidence and method

- Author STEP: `AVX-M006 — Integrated Front Axle System(3).step`. Header: Autodesk Translation Framework v15.17.0.0, AP242, 2026-12-13T21:35:10+02:00; assembly root v5.
- Author native archive: `AVX-M006 — Integrated Front Axle System(1).f3z`; six ZIP entries (four F3D components and two JSON files); native Fusion timeline/joints were not opened or replayed. A separately supplied archive is not assumed byte-equivalent to the STEP state.
- CadQuery/OpenCASCADE: imported 36 individual solids in 33 leaf occurrences. All solid validity tests pass. Calculated exact positive common volumes for 39 bounding-box candidates of 630 total pairs. Coordinates and volumes exported to [CAD_MEASUREMENTS.csv](CAD_MEASUREMENTS.csv). Nominal mating contacts and numerical tolerances are not physical fits.

## Component integrity

| Component family | Quantity | Representative volume (mm³) |
|---|---:|---:|
| Upper / lower wishbone | 2 / 2 | 4442.07 / 6964.34 |
| Steering knuckle | 2 | 5236.25 |
| Pivot bracket | 8 | 1853.16 |
| 604ZZ bearing reference | 4 | 402.12 |
| Upper shock clevis / plate | 2 / 2 | 2550.29 / 1810.10 |
| Upper / lower / steering rod-end envelope | 2 / 2 / 2 | 468.42 / 468.24 / 468.53 |
| Metal horn reference solids | 2 | 1563.55 (off-axis), 1451.42 (centred) |
| Tie-rod reference | 2 | 473.64 |
| Dual servo horn adapter | 1 | 4662.73 |
| Servo housing / shaft | 1 / 1 | 30167.37 / 107.44 |
| Integrated base | 1 | 17644.20 |

Overall STEP envelope X −90 to +90, Y −37 to +31, Z16 to 84.7 mm (180 × 68 × 68.7 mm). Source assembly includes no wheel solids or damper bodies. The left/right wishbone and knuckle geometry remains mirrored, although the right steering rod end is slightly tilted in the exported pose.

## Static interference record

| Pair | Common volume (mm³) | Disposition |
|---|---:|---|
| FR knuckle / steering rod-end reference | 0.00006 | Small contact; verify real articulation and spacer |
| FR steering rod end / FR solid tie-rod reference | 71.02123 | Likely overlapping threaded reference envelopes; replace with actual thread/engagement interface |
| Off-axis metal horn / FL upper wishbone | 0.28036 | Resolve redundant/reference horn; not a clearance pass |
| Off-axis metal horn / FL upper fore pivot bracket | 21.72724 | Interference; suppress unused horn or rework before final assembly |
| FL steering rod end / FL solid tie-rod reference | 80.02486 | Likely thread-envelope overlap; verify actual physical joint |
| Centred horn / MG996R shaft | 28.50995 | Simplified shaft/spline interface does not demonstrate physical fit |

No other screened pair had reported common volume above 0.000001 mm³. Reference-envelope overlaps are reported, not silently waived. See [INTERFERENCE_CHECK.csv](INTERFERENCE_CHECK.csv) for indices.

## Dimensional checks and open issues

| Feature | Measured STEP geometry | Assessment |
|---|---|---|
| Upper/lower ball centres | FR (79.89, −1.312, 50), (84.11, 1.312, 20); FL reflected X | M005 hardpoints retained |
| Bearing stations | FR X74–78 and 86–90, Z35; FL mirrored | 4 × 12 × 4 mm reference; shaft/retention absent |
| Upper/lower insert pockets | Ø4 × 4; min distances to ~Ø12 seat 0.03433 / 0.03443 mm | **Fail: redesign before printing** |
| Suspension axes | Upper X±45, Z48; lower X±40, Z24; along Y | M005 positions retained |
| Central shaft axis | X0.10, Y2.95; Ø6; Z41.8–45.6 | Real spline/horn required; check actual servo |
| Central horn bore | Ø5 and Ø8 stepped region | Reference-model overlap with Ø6 shaft |
| Dual horn adapter | Ø3.2 pick-up holes at X±8, Y−32; Z31.1–37.1 | Inner tie-rod axis Z42.1; provide articulated stack |
| Tie rods | Ø3, nominal length 67.006 mm | Thread overlap not manufacturing geometry |
| Servo base | X±33, Y−36.2..24, Z16..67.3; front bracket Ø3.4 holes | Base bottom at chassis reference Z16; final chassis bolt plan open |
| Upper shock clevis/plate | Clevis top Z65.04; plate bottom Z65.3; plate Ø3.2 holes on 13 mm pitch along Y, X±17 | Nominal 0.26 mm separation; specify attachment/spacer |

### Critical knuckle pocket issue

Minimum surface distances to the bearing seat are 0.0343325 and 0.0344291 mm, measured independently from the right and mirrored left knuckle. The inherited M005 design is not suitable for load-bearing printing with this wall. Redesign the retention/boss around the joint while preserving the rigid steering-axis hardpoints; establish shaft, bearing, screw and spacer fits. No FEA, load calculation or running test is reported.

## Functional verification record

| Check | Evidence | Status |
|---|---|---|
| Solid validity and neutral inventory | STEP | Pass (36/36) |
| Mirrored wishbone and knuckle geometry | STEP bounding boxes, volume, hardpoints | Pass at neutral |
| Interference | Boolean sweep of static pose | Open: reference/fit overlaps |
| Knuckle ligament | Face-to-face CAD distance | Fail (redesign required) |
| Nominal damper length | M005 hardpoint sweep reproduced | 43.644–49.684 mm nominal; not full integrated motion |
| Ideal Ackermann | 260 mm wheelbase, 190 mm track | Analytical target only |
| Actual steering limits, toe and bump steer | Not measured | Open |
| Native Fusion joint chain and servo motion | Not independently replayed | Open |
| Motorized or physical load tests | No evidence | Open |

## Release gates

Before manufacturing: redesign both knuckles; resolve off-axis horn and actual servo/spline and threaded tie-rod interfaces; select spherical joints, spacers, steering fasteners, wheel spindle and retention; verify damper fit and actual wheel envelope. Before running: validate joint motion with all steering/bump combinations, bump steer and toe/camber, actuator torque and mechanical stops, printing tolerances, chassis loads, fatigue and collision clearance. This report does not certify physical operation.
