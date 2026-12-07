# AVX-M004 — Ackermann Steering

**Revision 0.2 | Kinematic prototype — motion tested (author report) | AEROVEX — Experimental Racing Platform**  
**Design record:** 2026-12-07 · Fusion document version 24

![AVX-M004 assembly](assembly_view.png)

## Purpose and scope

A planar front-steering test assembly for the Formula-inspired AEROVEX RC platform. The aim is to produce unequal inside/outside steering angles, develop a compact servo-driven mechanism and replace direct plastic pivot interfaces with bearing-supported joints. This is a digital reference for the next design stage, AVX-M005 front independent suspension; it is **not a manufacturing release**.

## Architecture

| CAD component | Quantity | Function |
|---|---:|---|
| `Steering_Arm_Left` / `Steering_Arm_Right2` | 2 | Mirrored steering arms, recessed main bearing housings |
| `Steering_Tie_Rod` | 1 | Rigid cross-link, recessed end bearing pockets |
| `Front_Axle_TEST_REFERENCE` | 1 | Stationary planar test reference; not final suspension |
| `Servo_HUB_CONNECTOR` | 1 | Central rotating bellcrank with longitudinal slot and hub mounting holes |
| `Servo_Hub` | 1 | Direct-drive metal servo hub reference |

The native archive also carries the linked AVX-M002 MG996R servo and earlier AVX-M002A metal horn designs; these are not solid components in the supplied STEP. The current concept uses the round hub instead of the earlier articulated servo drive. Final servo mounting is deferred until chassis packaging.

## Geometry and operating principle

| Parameter | Value / basis |
|---|---|
| Wheelbase | 260 mm, vehicle design target |
| Track / test kingpin spacing | 190 mm, nominal; kingpin spacing confirmed in STEP |
| Arm length / inward angle | 25 mm / 20.072°, measured geometry consistent with nominal design |
| Tie rod joint spacing | 172.840 mm, measured |
| Target inner steering angle | 35°, vehicle requirement |
| Ideal outer angle at inner 35° | 24.853° |
| Predicted outer angle at inner 35° | 27.004°, nominal four-bar calculation, not Fusion measurement |

The left and right arms and the rigid tie rod form a four-bar linkage. The central connector rotates about the axle midpoint. Its longitudinal slot allows the midpoint of the tie rod to change its radial distance from the central pivot. The final direct drive must share a common axis with the central support bearing; duplicate constraints can lock the mechanism.

![Top view](top_view.png)

## Bearing concept

The proposed initial hardware is two 604ZZ kingpin bearings, one 604ZZ central support, and two 623ZZ tie rod bearings. The intended MR63ZZ slot roller **does not fit the current 5 mm slot**. Bearings, metal shafts, spacers, screw lengths and retention are not finalized. See [BOM.md](BOM.md), [ASSEMBLY.md](ASSEMBLY.md) and [VALIDATION.md](VALIDATION.md) for measured geometry and required corrections.

## Development and validation status

- Original planar linkage redesigned with recessed bearing housings and simplified slotted central connector.
- Author reports the revised mechanism steers correctly in Fusion after restoring joints. This is a qualitative motion test, not a measured steering sweep.
- Independent STEP inspection: six valid solids, no positive-volume overlaps at the exported pose within the numerical threshold used. Native Fusion joints were not replayed.
- Unresolved: slot/roller compatibility, bearing seat thickness and fits, central mounting-hole ligament, shaft retention, actual steering limits, loads and full motion clearance.
- Servo-to-chassis mounting and loaded servo integration are deferred. The fixed axle and rigid cross-link will need to be reconsidered with independently moving uprights and articulated steering links in AVX-M005.

## Files

- [Native Fusion archive (F3Z)](AVX-M004-Ackermann-Steering.f3z)
- [STEP geometry](AVX-M004-Ackermann-Steering.step)
- [Design calculations](DESIGN_CALCULATIONS.md) · [reproducible script](ackermann.py) · [calculated sweep](steering_sweep.csv)
- [Validation report](VALIDATION.md) · [CAD measurements](CAD_MEASUREMENTS.csv)
- [Provisional bill of materials](BOM.md) · [CSV](BOM.csv)
- [Assembly concept and suspension interface](ASSEMBLY.md)
- [Revision history](CHANGELOG.md) · [Source checksums](SHA256SUMS.txt)

CAD files are byte-for-byte copies of the supplied exports, renamed for repository organization. Previews are generated from STEP geometry with illustrative colors. No physical parts have been qualified. Refer to the repository's existing licensing and disclaimer documents.
