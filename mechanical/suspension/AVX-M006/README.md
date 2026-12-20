# AVX-M006 — Integrated Front Axle System

**Revision 0.1 (documentation baseline) | Integrated digital prototype — manufacturing gates open | AEROVEX — Experimental Racing Platform**  
**Design record:** 2026-12-13 · STEP assembly v5 · Documentation review: 2026-12-20

![AVX-M006 assembly](assembly_view.png)

## Purpose and scope

M006 integrates the M005 bilateral independent double-wishbone suspension with an M002 MG996R servo, a centrally actuated steering linkage, a front support structure and elevated shock mounting plates. It replaces the fixed-height planar steering reference of M004 with an integrated three-dimensional front axle and establishes the interfaces to the future chassis and M008 wheel system.

This is a **digital development baseline, not a manufacturing release**. The supplied STEP contains the front mechanism, not the finished wheel/tyre assemblies, axle spindles, physical dampers or final chassis. Red in the preview identifies an off-axis reference horn that requires disposition.

## Architecture

| CAD component | Quantity | Function |
|---|---:|---|
| Upper / lower wishbones | 2 / 2 | Independent wheel articulation |
| Steering knuckles | 2 | Inclined steering axes and bearing housings |
| Chassis pivot brackets | 8 | Double-shear suspension supports |
| 604ZZ bearing references | 4 | Wheel spindle support |
| Upper shock clevises / mounting plates | 2 / 2 | Damper hardpoint supports |
| Spherical rod-end references | 6 | Upper, lower and steering articulation |
| Steering tie-rod references | 2 | Actuator-to-knuckle links |
| MG996R servo reference | 1 | Housing and output shaft, 2 solids |
| Metal horn references | 2 solids | Centred horn and off-axis reference (review/remove unused body) |
| Dual servo horn adapter | 1 | Opposed steering pick-ups |
| Integrated front servo base | 1 | Chassis-fixed suspension/servo support |

36 solids are present in 33 leaf occurrences, including two shock plates grouped with the right knuckle occurrence and two solids in the metal horn occurrence. These are geometric references; threads, splines and bearings are simplified.

## Geometry and operating principle

| Parameter | Value / basis |
|---|---|
| Vehicle wheelbase / wheel-centre track | 260 / 190 mm target; wheels not in this STEP |
| Front wheel centre | (±95, 0, 35) mm target |
| Upper / lower arm pivot axes | X ±45, Z48 / X ±40, Z24; along Y |
| Caster / KPI | +5.00° / 8.01° from M005 ball hardpoints |
| Static camber | 0° nominal, horizontal bearing axis |
| Servo shaft centreline | X0.10, Y2.95, along Z; Ø6 shaft envelope |
| Adapter pick-ups | X ±8, Y −32; Ø3.2 holes; 16 mm transverse pitch |
| Tie-rod reference | 2 × Ø3 × 67.006 mm nominal solid rods |
| Inner rod axis height | Z42.1; adapter top Z37.1; actual joint/spacer stack required |
| Shock eye distance / stroke | ~46.800 mm static; inherited nominal 7 mm stroke |
| Target inner steering angle | 35°; ideal outer ~24.85° at target wheelbase/track |

![Front view](front_view.png)

The servo rotates the dual-ended adapter to move the two articulated links independently. Rod ends allow the wishbones and steering knuckles to move in three dimensions. The neutral CAD pose is not a measured Ackermann solution; steering limits and bump steer remain integration tasks.

## Development and validation status

- Retained M005 ball and bearing geometry; added servo base, elevated shock plates, servo references and tie rods.
- Reopened the supplied STEP: 36/36 valid solids. Static screening tested 39 candidate pairs; five positive-volume intersections above 0.001 mm³ and one very small contact were identified. Several involve simplified reference/fastening interfaces; they are not acceptable evidence of real hardware fit.
- **Manufacturing blocker:** the M005 Ø4 insert pockets retain a minimum ~0.034 mm ligament to the bearing seat. Redesign before fabrication. The off-axis horn also overlaps the left upper arm/bracket; resolve the reference body's role. See [VALIDATION.md](VALIDATION.md).
- Ideal steering and inherited suspension calculations are analytical baselines only. Native Fusion joints, wheel travel with steering, hardware fit, bump steer and strength have not been independently replayed or physically tested.

## Files

- [Native Fusion archive (F3Z)](AVX-M006-Integrated-Front-Axle-System.f3z) · [STEP geometry](AVX-M006-Integrated-Front-Axle-System.step)
- [Design calculations](DESIGN_CALCULATIONS.md) · [Reproducible script](front_axle.py) · [Ideal steering sweep](steering_sweep.csv) · [Nominal damper sweep](suspension_sweep.csv)
- [Validation report](VALIDATION.md) · [CAD measurements](CAD_MEASUREMENTS.csv) · [Static intersection record](INTERFERENCE_CHECK.csv)
- [Provisional bill of materials](BOM.md) · [CSV](BOM.csv)
- [Assembly concept](ASSEMBLY.md) · [Revision history](CHANGELOG.md) · [Source checksums](SHA256SUMS.txt)
- [Top view](top_view.png) · [Calculated steering curve](steering_curve.png) · [Nominal damper curve](suspension_curve.png)

CAD files are byte-for-byte copies of the supplied exports with normalized names. The F3Z archive and STEP were supplied separately; native-to-STEP equivalence is not independently established. Illustrative preview colours are generated from STEP. Refer to the repository licensing and disclaimer documents.
