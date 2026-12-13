# AVX-M005 — Front Independent Suspension

**Revision 0.1 (proposed documentation baseline) | Kinematic prototype — motion tested (author report) | AEROVEX — Experimental Racing Platform**  
**Design record:** 2026-12-13 · bilateral Fusion assembly

![AVX-M005 assembly](assembly_view.png)

## Purpose and scope

A Formula-inspired double-wishbone front suspension for the AEROVEX RC platform. The module establishes independent left/right wheel motion, inclined steering axes, commercial spherical rod-end interfaces, bearing-supported uprights and spring/damper mounting geometry. It replaces the fixed-height front axle reference used in AVX-M004 and provides the mechanical foundation for AVX-M006 — Integrated Front Axle System.

This is a **digital development baseline, not a manufacturing release**. The steering linkage, wheel hubs and final chassis are outside the current module.

## Architecture

| CAD component | Quantity | Function |
|---|---:|---|
| Upper wishbone with connector | 2 | Upper suspension link |
| Lower wishbone with connector | 2 | Lower suspension link and damper attachment |
| Steering knuckle with steering mounting pad | 2 | Bearing housing and steering axis support |
| Chassis-side pivot brackets | 8 | Double-shear wishbone pivot supports |
| 604ZZ bearing references | 4 | Wheel shaft support |
| Upper shock mounts | 2 | Fixed damper attachment reference |
| Upper, lower and steering rod-end references | 6 | Articulated linkage interfaces |

The STEP contains 26 solids, 13 per side, in the mirrored neutral configuration. The simplified commercial rod ends are reference geometry, not supplier-certified CAD. Wheel, shock absorber, separate ball spheres, fasteners, final chassis and Ackermann linkage are not included in the exported STEP.

## Geometry and operating principle

| Parameter | Value / basis |
|---|---|
| Vehicle wheelbase | 260 mm target |
| Wheel-centre track | 190 mm target; wheel centres absent from STEP |
| Upper/lower pivot spacing (longitudinal) | 30 / 36 mm, measured |
| Caster / kingpin inclination | +5.00° / 8.01°, calculated from measured ball centres |
| Static camber | 0° in exported bearing axis; −1° target remains open |
| Lower wishbone testing range | ±10°; upper approximately ±13° required |
| Lower ball vertical excursion | 15.319 mm, nominal analytical sweep |
| Damper length / stroke | 43–50 mm / 7 mm, author measurements |
| Installed damper length | 46.800 mm, nominal hardpoint distance |
| Calculated damper stroke | 6.039 mm over sampled range |
| Target inner steering angle | 35°, to validate in M006 |

![Front view](front_view.png)

Each wishbone rotates about a longitudinal chassis pivot axis. Two spherical joints connect the wishbones to the knuckle, allowing suspension travel and steering rotation. The steering rod end remains independent of the knuckle group and will be connected to the articulated M006 linkage. Without that linkage, toe is unconstrained.

## Development and validation status

- Right-side geometry developed, connector bosses and mounting brackets added, knuckle blocks trimmed and insert pockets aligned; components mirrored across X = 0.
- Author reports coordinated Fusion motion on both sides after correcting an unintentionally grounded upper wishbone.
- Independent STEP inspection: 26 valid solids, no positive-volume overlaps above 0.00001 mm³ at the exported pose (bounding-box screened). Native Fusion relationships were not replayed.
- Nominal damper stroke calculation stays within the measured 43–50 mm range. Actual wheel travel, dynamic interference and bump steer remain open.
- **Critical manufacturing issue:** both Ø4 × 4 mm knuckle insert pockets approach a bearing-seat cylindrical surface to approximately 0.034 mm. Redesign the retention interface before printing or fitting hardware. See [VALIDATION.md](VALIDATION.md).
- Actual rod-end thread, articulation, strength, insert dimensions and bearing retention remain unverified. M006 can proceed as digital integration, with these issues tracked.

## Files

- [Native Fusion design (F3D)](AVX-M005-Front-Independent-Suspension.f3d)
- [STEP geometry](AVX-M005-Front-Independent-Suspension.step)
- [Design calculations](DESIGN_CALCULATIONS.md) · [reproducible script](suspension.py) · [calculated sweep](suspension_sweep.csv)
- [Validation report](VALIDATION.md) · [CAD measurements](CAD_MEASUREMENTS.csv)
- [Provisional bill of materials](BOM.md) · [CSV](BOM.csv)
- [Assembly concept and M006 interface](ASSEMBLY.md)
- [Revision history](CHANGELOG.md) · [Source checksums](SHA256SUMS.txt)
- [Top view](top_view.png) · [Damper stroke curve](suspension_curve.png)

CAD files are byte-for-byte copies of the supplied exports, renamed to match repository conventions. Previews are generated from STEP geometry with illustrative colors. Refer to the repository's existing licensing and disclaimer documents.
