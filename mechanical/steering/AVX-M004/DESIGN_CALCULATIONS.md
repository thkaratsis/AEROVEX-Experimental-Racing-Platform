# AVX-M004 — Design Calculations

## Basis

Nominal planar geometry: wheelbase L = 260 mm, track T = 190 mm, steering arm length a = 25 mm, steering axes at X = ±95 mm. The analytical model assumes the effective track equals the kingpin spacing and zero toe at neutral. This is a preliminary approximation; actual wheel offsets and suspension geometry may change the result.

Rear-facing arms point inward toward the rear axle centre in the neutral design. The construction angle is

`alpha = atan(T / (2 L)) = 20.071526°`.

Each arm's inward offset is `a sin(alpha) = 8.579824 mm`; its rearward offset is `a cos(alpha) = 23.481623 mm`. The neutral tie rod length is `T − 2 a sin(alpha) = 172.840352 mm`. These are consistent with the STEP geometry.

## Ideal Ackermann

For inside steering angle delta_i and outside angle delta_o:

`cot(delta_o) − cot(delta_i) = T / L`.

`delta_o = atan(1 / (cot(delta_i) + T / L))` for a positive turn; both angles are zero at neutral. At delta_i = 35°, ideal delta_o = 24.853°. The ideal rear-axle midpoint turning radius is `L / tan(35°) + T/2 = 466.32 mm` (no slip, idealized track and wheelbase).

## Four-bar prediction

For a prescribed left (inner) arm angle, rotate the left arm vector about its kingpin. Find the right joint by intersecting the circle of radius a about the right kingpin with the circle of radius tie-rod length about the left joint. Select the rearward, neutral-continuous branch. The rotation of the right arm from neutral gives the predicted outer angle. By symmetry, right turns have the same magnitudes in the nominal model.

| Inner angle (deg) | Ideal outer (deg) | Predicted outer (deg) | Predicted − ideal (deg) | Slot radius (mm) | Central angle (deg) |
|---:|---:|---:|---:|---:|---:|
| 0.000 | 0.000 | 0.000 | 0.000 | 23.482 | 0.000 |
| 5.000 | 4.701 | 4.830 | 0.129 | 23.469 | 4.915 |
| 10.000 | 8.878 | 9.335 | 0.457 | 23.431 | 9.667 |
| 15.000 | 12.630 | 13.525 | 0.896 | 23.369 | 14.263 |
| 20.000 | 16.040 | 17.401 | 1.361 | 23.281 | 18.701 |
| 25.000 | 19.177 | 20.952 | 1.775 | 23.164 | 22.976 |
| 30.000 | 22.099 | 24.161 | 2.062 | 23.014 | 27.080 |
| 35.000 | 24.853 | 27.004 | 2.151 | 22.826 | 31.002 |

At 35° inner steering, the model predicts 27.004° outer steering, approximately 2.151° above ideal. This is approximate Ackermann, not exact Ackermann throughout the range. No actual angle measurement is inferred from this result.

## Pin-slot motion

With the pin at the midpoint of the rigid tie rod, the central connector angle is the angle of the vector from central pivot to midpoint relative to rearward neutral. The pin centre radius varies from 23.482 mm at neutral to 22.826 mm at the nominal 35° inner limit: about 0.656 mm inward travel. The exported slot's semicircular end centres are at radial distances 17.605 and 26.000 mm from the pivot. This indicates nominal longitudinal room for the point-centre path, but the **5 mm width is incompatible with a Ø6 MR63ZZ roller**. Actual clearance, remaining wall, roller retention and sweep must be checked after hardware selection. Do not equate central connector angle (31.002° at the nominal target) with inner wheel angle or validated servo limits.

## Reproduction

Run `python ackermann.py` (Python standard library only) to regenerate [steering_sweep.csv](steering_sweep.csv). Values are idealized calculations, not measured CAD motion. The chart below is generated from that calculation.

![Nominal Ackermann comparison](steering_curve.png)

## Pending load analysis

A complete calculation requires vehicle mass and front axle load, tyre friction and scrub radius, impacts, actual servo torque/current and linkage mechanical advantage. Stall torque is not a continuous rating. Size pins, bearings, printed walls and mounting interfaces only after these inputs are established. The AVX-M005 suspension study must reassess the steering axis and bump steer before any final print or procurement gate.
