# AVX-M007 — Integrated Rear Suspension and Differential System

**Revision 03 (author mounting update) | Integrated digital prototype — physical validation pending | AEROVEX — Experimental Racing Platform**  
**Design record:** 2026-12-20 · Review baseline: latest author STEP

![AVX-M007 assembly](assembly_view.png)

## Purpose and scope

M007 combines the M003 differential, M001 540 brushed motor and a two-stage external spur-gear train with bilateral independent double-wishbone rear suspension. The differential is fixed to the chassis-side structure while the wheels articulate through steel dogbone driveshafts. Adapted M006 suspension components establish common wheel, bearing and pivot interfaces. The module includes the motor cradle, differential support towers, toe links, dampers, driven hubs and provisional wheels.

The current assembly is a **digital development baseline**, not a released production design. M008 replaces or finalizes the reference wheel system; subsequent electronics packaging and chassis design complete the platform. This report preserves the author's latest geometry rather than implementing new changes.

## Architecture

| Subsystem | Function |
|---|---|
| M001 540-size 35T brushed motor | Traction power; aligned parallel to the rear axle |
| M003 18T pinion, 24T idler, 60T ring gear | 3.333:1 overall reduction; two external meshes |
| Bevel differential and two carrier bearings | Splits drive between independently rotating outputs |
| Two outdrive cups and 51 mm dogbones | Torque transfer with articulation and axial plunge |
| Two driven axle/cup assemblies | Transfer drive to outer wheel flanges |
| Upper and lower wishbones, uprights and fixed toe links | Independent rear wheel guidance |
| Two adjustable damper references | Suspension spring/damper packaging |
| Motor cradle, idler shaft supports, left and right towers | Fixed structural and bearing interfaces |
| Driven flanges, rim/tyre references and mounting hardware | Provisional wheel interface for M008 |

![Rear view](rear_view.png)

## Geometry and operating principle

Coordinate frame: X lateral, Y forward, Z up; coordinates are local to the rear module and all dimensions are in mm.

| Parameter | Nominal value / basis |
|---|---|
| Wheel-centre track / vehicle wheelbase target | 190 / 260 |
| Wheel centres | (±95, 0, 35) |
| Reference tyre | Ø70 × 25; outside tyre span 215 |
| Rear axle/differential centre | Y0, Z49; axis X |
| Idler centre | Y42.100, Z49.000; axis X |
| Motor/pinion centre | Y62.858, Z52.785; axis X |
| Gear system | Module 1, 20° pressure angle, 6 mm common working face |
| Mesh centre distances | 42.100 / 21.100 |
| Overall reduction | 60/18 = 3.333:1 |
| Upper / lower inner pivot axes | X ±45, Z57.5 / X ±40, Z24; along Y |
| Static damper eye length | 46.312 |
| Differential carrier bearings | 2 × 6702ZZ, 15 × 21 × 4 |
| Upright and idler bearings | 6 × 604ZZ, 4 × 12 × 4 (4 wheel + 2 idler) |
| Steel dogbones | 51 overall nominal; CAD ball-centre span 45.498 |
| Chassis top interface | Z16; final chassis not included |

The parallel-axis motor drives an idler, which drives the differential ring. The differential lets the two output shafts turn at different speeds; each dogbone is captured by a cup at the differential and at the driven axle. A rear toe link takes the place of the active M006 steering linkage. The final body shell is intended to provide general enclosure; local drivetrain protection remains an integration and access check, not an additional CAD cover in this module.

## Validation and release status

- Latest author R03 STEP: 128/128 valid solids. Complete static common-volume screen: 330 bounding-box candidates of 8128 possible solid pairs, only four approximately 0.00001 mm³ axle/bearing contacts, negligible at the CAD tolerance level.
- Earlier R03 work corrected gear positioning, left lower arm position, differential support and idler support. The latest author changes add chassis-mount interfaces.
- The latest left tower pad includes two Ø3.2 holes on 4.57 mm pitch; use one provisionally or redesign for hardware clearance. Suggested use of outer holes on the right pad and 6 mm left pad thickness are design recommendations, **not implemented changes**.
- Gear rotation, real tooth backlash, damper motion with the final mount geometry, ASA fatigue/heat response, fastener fit and chassis rigidity have not been physically validated. A speed target of 25 km/h requires approximately 6316 motor rpm under load with the 70 mm reference tyre; it is not a measured vehicle speed.

See [VALIDATION.md](VALIDATION.md) for limitations and [CHASSIS_MOUNTING.csv](CHASSIS_MOUNTING.csv) for the actual mounting-hole layout.

## Files

- [Latest STEP assembly](AVX-M007-Rear-Suspension-R03.step) · [Source checksums](SHA256SUMS.txt)
- [Design calculations](DESIGN_CALCULATIONS.md) · [Reproducible script](rear_axle.py) · [Drivetrain sweep](drivetrain_sweep.csv) · [Historical travel samples](rear_travel_reference.csv)
- [Validation](VALIDATION.md) · [CAD measurements](CAD_MEASUREMENTS.csv) · [Static intersection record](INTERFERENCE_CHECK.csv)
- [Bill of materials](BOM.md) · [CSV](BOM.csv) · [Chassis mounting coordinates](CHASSIS_MOUNTING.csv) · [Tower-to-base interfaces](MOTOR_BASE_INTERFACES.md)
- [Assembly concept](ASSEMBLY.md) · [Revision history](CHANGELOG.md)
- [Top view](top_view.png) · [Calculated speed curve](drivetrain_curve.png) · [Rear travel reference plot](suspension_curve.png)

The STEP is a byte-for-byte copy of the latest author export, with a normalized filename. A matching native Fusion archive was not available at this review; no outdated native design is included. Illustrative preview colours are generated from STEP. Refer to the repository licensing and disclaimer documents.
