# AVX-M006 — Design Calculations

**Basis:** nominal measured front STEP hardpoints, M005 geometry and vehicle design targets. Units mm, degrees; X right, Y forward, Z up. Wheel centres are targets, not solid centres in this export.

## 1. Hardpoints and interfaces

| Point | FR (X,Y,Z) | FL (X,Y,Z) |
|---|---|---|
| Upper ball A | 79.89, −1.312, 50 | −79.89, −1.312, 50 |
| Lower ball C | 84.11, 1.312, 20 | −84.11, 1.312, 20 |
| Upper pivot midpoint | 45, 0, 48 | −45, 0, 48 |
| Lower pivot midpoint | 40, 0, 24 | −40, 0, 24 |
| Upper shock eye U | 18, 0.533, 56.04 | −18, 0.533, 56.04 |
| Lower shock eye S | 58.92, 0.533, 33.329 | −58.92, 0.533, 33.329 |
| Outer steering joint centre | 74.515, −24.080, 43.805 | −74.5, −24, 44 |
| Inner steering rod-axis endpoint | 8, −32, 42.1 | −8, −32, 42.1 |
| Wheel centre target | 95, 0, 35 | −95, 0, 35 |

Servo output shaft axis X0.10, Y2.95; horn adapter central axis (0,3) nominal, centre offset sqrt(0.10²+0.05²) = 0.112 mm between model axes. The servo spline, hole and adapter clearance require physical fit. Inner joint axis endpoint is 5 mm above adapter top; a real pivot stack is not modelled.

## 2. Steering axis and link geometry

- Caster = atan(2.624/30) = 5.00°; KPI = atan(4.22/30) = 8.01°.
- Steering axis ball spacing = sqrt(30²+4.22²+2.624²) = 30.409 mm.
- Neutral tie rods are Ø3 models, each 473.6405 mm³; length = volume/(π × 1.5²) ≈ 67.006 mm. Outer rod-end reference and rod overlap in the STEP; a finished threaded length cannot be inferred.
- Adapter pick-up separation = 16 mm. Nominal radial offset from adapter centre to pick-up = sqrt(8²+35²) = 35.90 mm. Actual steering gain depends on the articulated joints and projected lever arms.

## 3. Ideal Ackermann steering target

For target wheelbase L=260 and wheel-centre track T=190, cot(outer angle) − cot(inner angle) = T/L. Thus outer angle = atan(L/(L/tan(inner)+T)). Turning radius at rear axle midpoint R = L/tan(inner)+T/2. For inner angle 35°, outer angle ≈ 24.85° and R ≈ 466.32 mm (target, ignoring slip and compliance).

![Calculated ideal steering](steering_curve.png)

The script [front_axle.py](front_axle.py) writes [steering_sweep.csv](steering_sweep.csv). This is an ideal relationship, **not an actuator sweep of M006**. Actual upright angles, servo travel, bump steer and wheel clearances require a native motion model.

## 4. Nominal inherited damper motion

M005 wishbone and eye hardpoints are unchanged in the M006 STEP. Installed eye distance = |S−U| = 46.800 mm. With author-measured 43–50 mm damper length, the nominal stroke is 7 mm. Rotating lower arm through ±10° and solving the upper rotation using the fixed steering-axis length gives the previously established 43.644–49.684 mm damper range and 15.319 mm lower-ball vertical span. These values are reproduced in [suspension_sweep.csv](suspension_sweep.csv). This does not account for steering restraint, wheel-centre travel, real damper stops or collision.

## 5. Structural limits and M008 integration

The chassis top reference remains Z16. At a 70 mm nominal tyre diameter and 35 mm hub height this yields a 16 mm suspension-mount plane above nominal ground. A future 4 mm plate would provide nominal 12 mm underside clearance before fastener heads and loaded suspension deflection. Front wheel fit must be developed in M008; no driven hub specification is inferred from this M006 STEP. Structural load cases, servo torque demand and fatigue are unresolved. The near-zero knuckle insert ligament and reported reference collisions prevent manufacturing release.
