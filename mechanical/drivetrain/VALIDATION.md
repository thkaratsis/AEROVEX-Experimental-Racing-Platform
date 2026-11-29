# AVX-M001 — CAD Validation

| Inspection item | Record |
|---|---|
| Component | AVX-M001 |
| Revision | 1.0 (documentation baseline) |
| Date | 2026-11-29 |
| CAD software | Autodesk Fusion |
| Inspected file | `AVX-M001-DC-Gearmotor-25mm.step` |
| Inspection tools | CadQuery / OpenCASCADE |
| Status | Preliminary external reference model; nominal geometry checks passed |

## Dimensional inspection

Dimensions were rechecked from the imported STEP solid geometry using bounding extents and analytic cylindrical surfaces. Values are in mm; differences are rounded to 0.001 mm. PASS means agreement with the modeling target, not confirmation of the manufactured motor's dimensions or tolerances.

| Parameter | Target | CAD | Deviation | Result |
|---|---:|---:|---:|---|
| Gearbox diameter | 25.000 | 25.000 | 0.000 | PASS |
| Gearbox length* | 23.000 | 23.000 | 0.000 | PASS |
| Motor diameter | 24.400 | 24.400 | 0.000 | PASS |
| Motor length | 30.800 | 30.800 | 0.000 | PASS |
| Shaft diameter | 4.000 | 4.000 | 0.000 | PASS |
| Shaft length | 10.000 | 10.000 | 0.000 | PASS |
| D-flat thickness | 3.500 | 3.500 | 0.000 | PASS |
| D-flat length | 10.000 | 10.000 | 0.000 | PASS |
| Collar diameter | 7.000 | 7.000 | 0.000 | PASS |
| Collar length | 2.500 | 2.500 | 0.000 | PASS |
| Total shaft protrusion | 12.500 | 12.500 | 0.000 | PASS |
| Mounting recess diameter* | 3.000 | 3.000 | 0.000 | PASS |
| Mounting recess depth* | 2.000 | 2.000 | 0.000 | PASS |
| Mounting hole spacing | 17.000 | 17.000 | 0.000 | PASS |
| Terminal width* | 3.000 | 3.000 | 0.000 | PASS |
| Terminal thickness* | 0.500 | 0.500 | 0.000 | PASS |
| Terminal protrusion* | 3.500 | 3.500 | 0.000 | PASS |
| Terminal spacing | 18.300 | 18.300 | 0.000 | PASS |
| Overall length* | 69.800 | 69.800 | 0.000 | PASS |

\* Provisional or simplified CAD dimensions; not verified physical specifications.

## Geometry and alignment

| Check | Result |
|---|---|
| Valid solids | 5 of 5 |
| Pairwise volumetric intersections | 0 of 10 pairs have positive intersection volume |
| Motor, gearbox, collar and shaft axes | Coaxial |
| Mounting hole centers | ±8.5 mm from center |
| Terminal centers | ±9.15 mm from center |

| Body (identified by geometry) | Modeled volume (mm³) |
|---|---:|
| Gearbox and collar | 11358.036 |
| Motor housing | 14401.915 |
| Output shaft | 116.597 |
| Terminal 1 | 5.250 |
| Terminal 2 | 5.250 |
| Total | 25887.048 |

Volume describes the simplified solids, not the physical motor's material volume. No mass estimate is inferred from it.

## Outstanding verification

- Confirm actual gearbox length and net motor mass.
- Confirm usable M3 thread depth and permitted screw engagement; recesses are not real threaded holes.
- Confirm terminal shape and dimensions, plus wiring clearance.
- Obtain continuous operating torque and loaded speed data.
- Check native sketch constraints in Fusion if needed; STEP does not preserve design history.
- Verify fit and physical performance after the project passes digital review.

## Conclusion

The model agrees with the agreed nominal geometry and is suitable for preliminary vehicle packaging and mechanical assembly design. It is not released for manufacturing or validated against a physical sample.
