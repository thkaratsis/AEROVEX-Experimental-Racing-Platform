# AVX-M007 — CAD and Kinematic Validation

**Date:** 2026-12-20  
**Status:** Integrated digital prototype; static screening complete; physical and dynamic release gates open.

## Evidence and method

- Latest author file: `AVX-M007-Rear-Suspension-R03(2).step`. Exact supplied geometry copied to the repository filename and reimported with CadQuery/OpenCASCADE.
- 128 individual solid bodies, 128 valid; 8128 possible unordered pairs. Calculated exact Boolean intersections for 330 bounding-box candidates. The [CAD measurement table](CAD_MEASUREMENTS.csv) lists every solid, its bounds, volume and face count. Names reflect the exported component labels; multiple solids can represent one real component.
- Latest source includes R03 drivetrain/carrier fixes and the author's later motor/tower mounting updates. A matching editable Fusion archive and joint timeline were not available; the STEP is a static assembly.
- R02 dynamic and R03 earlier gear-profile sweep records are used only as historical engineering evidence.

## Component integrity and interference

| Subsystem | Solids | Assessment |
|---|---:|---|
| Differential incl. carrier bearings | 17 | Valid solid geometry |
| Motor and pinion | 6 | Valid solid geometry |
| Idler, base, shaft, spacers, bearings and retention references | 9 | Valid solid geometry |
| Right rear corner incl. wheel and tower | 48 | Valid solid geometry |
| Left rear corner incl. wheel and tower | 48 | Valid solid geometry |
| Total | 128 | 128/128 valid |

Full static screening returned only four common volumes near 0.00001 mm³, one at each driven axle/bearing interface. No other reported common volume above 0.000001 mm³. These contacts are numerical-scale artifacts at the nominal mating station, not evidence of intentional press fit.

| Pair (solid indices) | Approx. common volume (mm³) |
|---|---:|
| 34 / 37 — right axle / inner bearing | 0.00001 |
| 34 / 38 — right axle / outer bearing | 0.00001 |
| 82 / 85 — left axle / inner bearing | 0.00001 |
| 82 / 86 — left axle / outer bearing | 0.00001 |

See [INTERFERENCE_CHECK.csv](INTERFERENCE_CHECK.csv) for machine-readable record. Static coincidence does not establish movement under load, running tolerance, or strength.

## Drivetrain checks

| Feature | Measured / recorded result | Assessment |
|---|---|---|
| Ring/idler / idler/pinion centre distance | 42.100 / 21.100 mm | CAD layout correct for nominal module 1 with +0.1 mm allowance |
| Shared gear face | X−20.5..−14.5 | 6 mm working overlap |
| Earlier R03 gear sweep | ~0.084 / ~0.113 mm minimum sampled radial gap | Not measured backlash; recheck printed gears through full rotation |
| Carrier journals / seats | Ø15 / Ø21; 2 × 6702ZZ | Trial bearing fit; journal/shoulder tolerances unresolved |
| Carrier shoulder endplay allowance | 0.05 mm each side | Nominal design allowance; real stack-up must be measured |
| Idler support | Ø4 D-flat axle, 2 × 604ZZ; 3.5 / 0.6 spacers | Verify shaft, bearing/seat fit and retaining clips |
| Dogbones and cups | 51 mm overall reference; articulated joint envelopes | Verify actual ball, pin, plunge and engagement |
| Gear material | ASA test prototype planned | No torque, wear, fatigue or thermal rating established |

Earlier R03 correction removed 0.915 mm³ ring/idler and 5.722 mm³ motor/idler interference and six left lower-arm overlaps (~483 mm³ total) from the 121-solid R02(1) source. Current static screen confirms no meaningful residual positive-volume interference in these pairs.

## Wheel and suspension checks

- Latest wheel reference centres at X±95, Y0, Z35; tyre reference Ø70 × 25. Shaft-tip span 234 mm.
- R02 static nominal measurements: rim-upright distance 1.64 mm; ultra-low screw head-upright distance 0.91 mm. R02 sampled rotational envelope across seven nominal vertical displacements from −7.5 to +7.5 mm with ideal linkage assumptions. Those are historical results; the final R03 damper, bracket and chassis sweep is **not** independently verified.
- Current static damper eye-to-eye length ~46.312 mm. Earlier ideal linkage sweep produced the travel reference table; actual spring rate, damper travel and full dynamic clearances remain open.
- Inspect adapted upright insert and bearing-seat wall thickness, especially because the related M006 inherited knuckle ligament issue is unresolved. A valid solid alone does not establish a safe printed part.

## Chassis mounting review

| Item | Latest source geometry | Recommendation |
|---|---|---|
| Right tower pad | X16.3741, Y−5.5/0/+5.5; Ø3.2; Z16..21 | Prefer outer two holes, check physical washers/heads |
| Left tower pad | X−7.75, Y−21.13/−16.56; Ø3.2; Z16..20.5; R2 corner fillet | Use Y−21.13 provisionally; hole pitch 4.57 mm; strengthen/space as needed |
| Motor base | X−6.76/9.50/25.75, Y42; Ø3.2; Z16..24.5 | Use chassis screws with chosen retention, check accessibility |
| Left tower / motor base | Horizontal X axis screw interfaces; see mounting CSV | Confirm insert geometry, engagement and access |
| Rotating ring / latest left pad | ~2.00 mm gap against Ø62 envelope | Nominal clearance pass |
| Proposed 6 mm thick left pad | Added material trial checked without interference; not saved in author STEP | Consider upward thickening to Z22 and verify structure |

The chassis plate is not yet designed. Mount hole coordinates are local to M007 and have to be transformed to vehicle assembly datums. Do not claim chassis attachment fatigue resistance or assume all adjacent holes can accept washers simultaneously.

## Release gates

| Gate | State |
|---|---|
| Import integrity and static CAD interference | Pass (nominal model, tolerance-scale contacts noted) |
| Final physical bearing, insert, dogbone and thread fits | Open |
| Full rotation and loaded gear mesh, current limits and thermal behaviour | Open |
| Full bump/droop and cup engagement, rear toe/camber, wheel runout and tyre retention | Open |
| Fastener and printed support strength, durability and vibration | Open |
| Chassis, body enclosure and electronics integration | Open |
| 25 km/h target verified on finished vehicle | Open |

Start validation with the drivetrain unloaded and unpowered for hand rotation. For powered checks, restrain the module safely, keep hands and wiring away from rotating parts, begin with low throttle and appropriate current protection, and stop if binding or overheating occurs. Do not run high speed until retention, shielding and assembly integrity have been verified.
