# AVX-M003 — Mechanical Differential

**Revision 0.1 | Kinematic prototype | AEROVEX — Experimental Racing Platform**  
**Design record:** 2026-12-05

![Carrier and ring gear in Fusion, before pinion installation](carrier_view.png)

## Purpose and scope

A compact open bevel-gear differential for the experimental rear drivetrain. The carrier accepts torque from a parallel-axis external spur gear pair and allows two coaxial output shafts to rotate at different speeds. The current CAD is a simulation-first prototype, not a released production design. The two inspection windows provide access and visibility; their effect on strength is not yet established.

## Architecture

| Subassembly | Quantity | Function |
|---|---:|---|
| Side bevel gears | 2 | Drive the two independent D-profile output axles |
| Spider bevel gears | 2 | Permit differential motion about the cross-pin |
| Cross-pin | 1 | Supports spider gears; held by removable cover arms |
| Output axles | 2 | Transfer torque to future wheel driveline |
| Carrier | 1 | Houses gears and integrated spider thrust supports |
| Removable covers | 2 | Close carrier; one includes cross-pin retaining arms |
| Side gear thrust washers | 2 | Limit outward axial travel |
| Spider thrust washers | 2 intended | One solid missing in the supplied STEP, see validation |
| Main ring gear | 1 | 60-tooth external spur input gear |
| Motor pinion | 1 | 30-tooth external spur gear with D bore |

## Nominal CAD targets

| Parameter | Value |
|---|---:|
| Internal bevel gears | 20 teeth each, module 1 mm, nominal pressure angle 20° |
| Bevel shaft angle | 90° |
| Carrier outside / inside diameter (before bosses) | 38 / 32 mm |
| Carrier axial length / cover thickness | 23 / 3 mm |
| Rotating carrier boss envelope | 50 mm nominal |
| Fastener pattern | Four Ø3.2 mm holes on nominal Ø42 mm bolt circle |
| Cross-pin | Ø3 × 37.5 mm |
| Output axles | Ø5 × 30 mm each |
| Side gear hub / cover opening | Ø10 / Ø10.4 mm |
| Side gear thrust washer | Ø10.4 ID × Ø15 OD × 0.5 mm |
| Spider thrust washer | Ø3.2 ID × Ø8 OD × 0.5 mm |
| Ring gear | 60T, module 1, nominal 20°, 6 mm face width, Ø62 mm tip diameter |
| Motor pinion | 30T, module 1, nominal 20°, 6 mm face width, Ø32 mm nominal tip diameter |
| Pinion D bore | Ø4.06 mm; flat offset 1.53 mm (design target) |
| Ring gear / pinion nominal center distance | 45 mm |
| Overall differential housing with ring gear | 35 mm axial length |
| Overall output axle span | 70 mm |
| External reduction | 2:1 |

The values above describe the intended design. Refer to [VALIDATION.md](VALIDATION.md) for independently inspected export dimensions and limitations.

## Operating principle

For an ideal symmetric open differential, using one common signed output axis:

`omega_left + omega_right = 2 * omega_carrier`

The external spur pair gives `omega_carrier = -omega_pinion / 2` with parallel positive axes. The negative sign denotes opposite rotation. If the pinion runs at 400 rpm, the carrier rotates at 200 rpm in magnitude. With nominal 70 mm wheels and straight-line travel, theoretical speed is approximately 2.64 km/h before load, slip and other losses. Ideal torque multiplication is two before transmission losses; actual allowable torque has not been determined.

| Motion case | Carrier | Output 1 | Output 2 |
|---|---:|---:|---:|
| Straight driving | 90° | 90° | 90° |
| Example cornering | 90° | 45° | 135° |
| One output stationary | 90° | 0° | 180° |

## Fusion motion configuration

The author reports successful fixed-carrier gear tests, a rotating-carrier test, a one-output-stationary test, and motor-to-carrier motion-link testing. Internal revolute relationships and 1:1 motion links were retained using the original test reference as part of the rotating carrier group. A separate stationary chassis reference and pinion revolute joint were added. The 2:1 link couples the pinion and carrier. The temporary axle lock is for testing only and must be suppressed for normal operation. These relationships are mathematical constraints, not contact or torque simulation. The native Fusion timeline has not been independently replayed.

![Internal components, STEP-derived geometry](internal_view.png)

## Outstanding engineering work

- Restore or verify the missing spider thrust washer in Fusion and re-export the STEP.
- Design carrier bearing journals and stationary chassis brackets; proposed two 6802-2RS bearings (15 × 24 × 5 mm), not finalized.
- Provide physical retention for the output axles and pinion; choose fasteners, washers and locknuts after stack measurement.
- Check gear flank clearance, backlash, contact over a complete rotation, and physical manufacturing fit. Nominal shaft/bore and cross-pin fits may need tolerance adjustments.
- Validate carrier openings, cross-pin, D connections, gear teeth, fastening and bearing interfaces under expected torque and shock loads. Choose material and lubrication.
- Verify packaging, including ring gear ground clearance: Ø62 mm gear at the axis of a nominal Ø70 mm wheel leaves only 4 mm theoretical clearance. Suspension/driveline integration may require redesign.

## Files

- [Native Autodesk Fusion assembly](AVX-M003-Differential.f3d)
- [STEP geometry](AVX-M003-Differential.step)
- [Validation report](VALIDATION.md)
- [STEP-derived assembly view](assembly_view.png)
- [Static gear interference check screenshot](gear_mesh_check.png)

The CAD files are unchanged copies of the supplied exports, renamed for repository organization. This component is independent experimental work and is not affiliated with any racing team or manufacturer.
