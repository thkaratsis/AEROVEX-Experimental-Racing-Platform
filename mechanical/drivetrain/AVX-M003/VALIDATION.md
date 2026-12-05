# AVX-M003 — CAD and Kinematic Validation

**Date:** 2026-12-05  
**Status:** Preliminary — kinematic tests reported successful; manufacturing release not approved.

## Evidence and method

- Source: supplied `AVX-M003 — Differential.step` and `AVX-M003 — Differential.f3d`.
- STEP inspection: OpenCASCADE XCAF assembly traversal using CadQuery, preserving component transforms; solid validity and bounding boxes in millimetres. Native archive member listing inspected; its embedded preview uses unsupported compression in this environment. No Autodesk Fusion runtime available to replay joints.
- Motion and interference evidence: author's Fusion screenshots and reported tests from the design session. No new full-assembly Boolean interference sweep or loaded-motion analysis performed.

## Component integrity and geometry

The STEP has 16 named mechanical components, of which 15 contain valid single solids. `Thrust_Washer_03` has no solid. Its opposite `Thrust_Washer_04` is present. This is an export/model completeness issue, not a proven failure of the original Fusion archive. Both simulation-only reference components are absent from the exported STEP mechanical geometry.

| Component | Solid count | Bounding dimensions X × Y × Z (mm) | Solid volume (mm³) |
|---|---:|---|---:|
| Side_Gear_01 | 1 | 21.414 × 21.414 × 10.220 | 1082.372 |
| Side_Gear_02 | 1 | 21.414 × 21.414 × 10.220 | 1082.372 |
| Spider_Gear_01 | 1 | 21.232 × 4.220 × 21.232 | 758.351 |
| Spider_Gear_02 | 1 | 21.232 × 4.220 × 21.232 | 758.351 |
| Differential_Cross_Pin | 1 | 3 × 37.5 × 3 | 264.516 |
| Output_Axle_01 | 1 | 5 × 5 × 30 | 575.416 |
| Output_Axle_02 | 1 | 5 × 5 × 30 | 575.416 |
| Differential_Carrier | 1 | 38 × 38 × 23 | 9894.281 |
| Carrier_Cover_01 | 1 | 38 × 44.6 × 17.5 | 4239.387 |
| Carrier_Cover_02 | 1 | 38 × 38 × 3 | 3600.237 |
| Thrust_Washer_01 | 1 | 15 × 15 × 0.5 | 45.883 |
| Thrust_Washer_02 | 1 | 15 × 15 × 0.5 | 45.883 |
| Thrust_Washer_03 | 0 | — | — |
| Thrust_Washer_04 | 1 | 8 × 0.5 × 8 | 21.112 |
| Differential_Ring_Gear | 1 | 62 × 62 × 6 | 15478.967 |
| Motor_Pinion_Gear | 1 | 31.894 × 32 × 6 | 4111.602 |

Bounding dimensions are in the exported pose, not necessarily maximum swept diameters. In this pose the cross-pin lies along Y (rather than the initial X reference); output and carrier axes remain along Z. The pinion's X envelope is slightly below its nominal 32 mm tip diameter due to tooth phase.

## Dimensional checks

| Check | Target | Observed export | Result |
|---|---:|---:|---|
| Carrier length | 23 | 23 | Matches |
| Cover 02 thickness | 3 | 3 | Matches |
| Cover 01 height including arms | 17.5 | 17.5 | Matches |
| Cross-pin length / diameter | 37.5 / 3 | 37.5 / 3 | Matches |
| Axle length / nominal maximum diameter | 30 / 5 | 30 / 5 | Matches |
| Axle span | 70 | 70 | Matches |
| Axle inner-end spacing | 10 | 10 | Matches |
| Ring gear diameter / face width | 62 / 6 | 62 / 6 | Matches |
| Pinion face width | 6 | 6 | Matches |
| Gear axial plane | Z −20.5 to −14.5 | Both gears match | Matches |
| Carrier + ring gear axial stack | 35 | 35 | Matches |
| Side thrust washer thickness | 0.5 | 0.5 both | Matches |
| Spider thrust washer thickness | 0.5 | 0.5 for #04 only | Missing #03 |

Bounding geometry does not establish exact tooth profile, backlash, machining tolerances or individual hole sizes. The specified 45 mm gear center spacing is the design target; the pinion bounds are consistent with that location. The side gear back faces at ±10.884 mm and cover inner faces at ±11.5 mm yield a nominal 0.616 mm unshimmed gap; with 0.5 mm shims the residual is 0.116 mm per side. Actual contact and assembly tolerance remain to be checked.

## Functional verification record

| Test | Evidence | Status |
|---|---|---|
| Fixed-carrier internal motion | Author report | Reported pass |
| Carrier and ring gear rotate together | Author report | Reported pass |
| One stationary axle, 90° carrier / 180° opposite output | Author report | Reported pass |
| Spur gear static interference | Fusion screenshot, two selected bodies | No interference at sampled pose |
| Motor pinion to carrier 2:1 motion | Author reports working animation | Reported pass |
| Full angular interference sweep | Not performed independently | Open |
| Bearing mounts, shaft retention, structural and fatigue tests | Not completed | Open |

![Static interference screenshot](gear_mesh_check.png)

## Release gates

Before a powered vehicle trial: correct the missing washer; verify all joints and remove the temporary axle lock; define physical shaft and pinion retention; design bearings, journals and brackets; check clearance through motion, gear backlash and contact; establish load limits, material and lubrication; validate fastening, carrier openings and printed-part tolerances; resolve chassis packaging. No claims of torque capacity or physical reliability are made.
