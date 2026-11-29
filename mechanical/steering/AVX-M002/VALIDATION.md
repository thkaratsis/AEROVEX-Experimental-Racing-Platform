# AVX-M002 — Preliminary CAD Validation

- Date: 2026-11-29
- Input: `AVX-M002-MG996R-Servo (~recovered).step`
- Method: CadQuery / OpenCASCADE solid validity, bounding boxes, analytic cylindrical and planar faces, and pairwise Boolean intersections.
- Comparison basis: agreed CAD targets, not a certified manufacturer drawing.
- Reporting: dimensions in mm, to 0.001 mm. Pass denotes agreement at the reported precision; no manufacturing tolerance is inferred.

## Dimensional inspection

| Parameter | Target | CAD | Result |
|---|---:|---:|---|
| Housing length | 40.7 | 40.700 | Pass |
| Housing width | 19.7 | 19.700 | Pass |
| Housing height | 36.6 | 36.600 | Pass |
| Overall mounting length | 53.6 | 53.600 | Pass |
| Tab extension | 6.45 | 6.450 | Pass |
| Tab thickness | 2.5 | 2.500 | Pass |
| Tab underside height | 26.6 | 26.600 | Pass |
| Mounting hole diameter (4 holes) | 3.5 | 3.500 | Pass |
| Longitudinal hole spacing | 49.5 | 49.500 | Pass |
| Transverse hole spacing | 10 | 10.000 | Pass |
| Shaft support diameter | 12 | 12.000 | Pass |
| Shaft support height | 2.5 | 2.500 | Pass |
| Shaft center from nearest short end | 10 | 10.000 | Pass |
| Shaft diameter | 6 | 6.000 | Pass |
| Shaft height | 3.8 | 3.800 | Pass |
| Height without horn | 42.9 | 42.900 | Pass |
| Horn length | 40 | 40.000 | Pass |
| Horn width | 10 | 10.000 | Pass |
| Horn thickness | 3 | 3.000 | Pass |
| Horn corner radius (4 corners) | 2.5 | 2.500 | Pass |
| Linkage hole diameter (2 holes) | 2.5 | 2.500 | Pass |
| Linkage hole separation | 30 | 30.000 | Pass |
| Linkage hole lateral offset from shaft axis | 0 | 0.150 | Deviation |
| Height with horn | 45.9 | 45.900 | Pass |

23 of 24 checks agree with nominal values at the reported precision.

## Horn positioning

In STEP coordinates, the shaft axis is X = -9.85, Y = 30.7. The linkage hole axes are X = -10.000000149, Y = 15.7 and 45.7. Both holes have a lateral offset of approximately -0.15 mm; longitudinal offsets are exactly ±15 mm. Their radial distance from the shaft axis is approximately 15.00075 mm. Recommend centering both holes on the horn's longitudinal centerline before detailed linkage optimization; no change was made to the submitted geometry.

## Geometry inspection

| Solid | Volume (mm³) | Valid |
|---|---:|---|
| Housing | 30167.371 | Yes |
| Output shaft | 107.442 | Yes |
| Horn | 1154.452 | Yes |

All three pairwise positive-volume intersection tests returned 0 mm³. Touching faces are expected at the shaft interfaces. This is a static check at the exported pose, not a collision sweep or structural validation.

The F3D archive directory is readable but its compression method is not supported by the inspection environment; native archive integrity, design history, joint configuration and motion limits could not be independently checked. Motion testing is reported by the project author. The input files are unchanged, apart from renaming the copies for the repository.

## Outstanding verification

- Actual supplier housing, shaft, spline, mounting tab and screw dimensions.
- Cable clearance, retaining screw and spline fit.
- Nominal 0.3 mm outer mounting-hole edge ligament: reference geometry only; check physical slots and mounting strength.
- Real servo travel, torque under load, current draw, actual mass and inertia.
- Correct horn hole centerline before final linkage design.

**Disposition:** Suitable for preliminary packaging and linkage design. Not released for manufacture or physical fit certification.
