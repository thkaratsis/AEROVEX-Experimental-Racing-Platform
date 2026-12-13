# AVX-M005 — Design Calculations

**Basis:** nominal hardpoints recovered from the current STEP and previous damper/wheel design record. Units mm, degrees. Global X right, Y forward, Z up; origin at front axle centre on the ground plane. The left side is reflected across X = 0.

## 1. Hardpoints

| Point | FR (X, Y, Z) | FL (X, Y, Z) | Basis |
|---|---|---|---|
| Upper ball A | 79.89, −1.312, 50 | −79.89, −1.312, 50 | STEP rod-end bore midpoint |
| Lower ball C | 84.11, +1.312, 20 | −84.11, +1.312, 20 | STEP rod-end bore midpoint |
| Steering ball | 74.5, −24, 44 | −74.5, −24, 44 | STEP rod-end bore midpoint |
| Upper pivot midpoint | 45, 0, 48 | −45, 0, 48 | STEP pivot axes; Y ±15 |
| Lower pivot midpoint | 40, 0, 24 | −40, 0, 24 | STEP pivot axes; Y ±18 |
| Upper shock eye U | 18, 0.533, 56.04 | −18, 0.533, 56.04 | STEP mount axis and nominal gap centre |
| Lower shock eye S | 58.92, 0.533, 33.329 | −58.92, 0.533, 33.329 | STEP mount axis and nominal gap centre |
| Wheel centre | 95, 0, 35 | −95, 0, 35 | Design target; wheel not exported |

## 2. Steering axis geometry

- Vertical separation = 30 mm.
- Positive caster = atan(2.624/30) = 5.00° (upper ball rearward).
- Inward KPI = atan(4.22/30) = 8.01° in front projection.
- Ball centre separation = sqrt(30² + 4.22² + 2.624²) = 30.409 mm.
- Bearing axis is horizontal; static camber in current CAD is 0°, not the −1° design target.

## 3. Damper stroke and nominal suspension motion

The author measured a 50 mm fully extended and 43 mm fully compressed eye-to-eye damper length, hence a 7 mm stroke. Installed length L = |S − U| = 46.800 mm, allowing 3.800 mm compression and 3.200 mm extension at neutral.

For each lower pivot angle θ, rotate C and S about the fixed longitudinal Y-axis through (40,0,24). Right-side positive θ gives droop. Solve upper angle φ by maintaining the rigid steering-axis length: |A(φ) − C(θ)| = |A(0) − C(0)|, on the branch near neutral. Shock length is |S(θ) − U|. The script [suspension.py](suspension.py) uses bisection and writes [suspension_sweep.csv](suspension_sweep.csv).

| Result | Nominal value |
|---|---:|
| Lower rotation range | −10° to +10° |
| Required upper rotation range | −12.512° to +12.296° |
| Lower ball Z excursion | −7.599 to +7.720 mm |
| Total lower ball excursion | 15.319 mm |
| Damper length range | 43.645–49.684 mm |
| Damper stroke used | 6.039 mm |
| Remaining compression margin | 0.645 mm |
| Remaining extension margin | 0.316 mm |
| Average shock/lower-ball displacement ratio | 0.394 |

![Calculated damper curve](suspension_curve.png)

Upper ±13° and lower ±10° are preliminary simulation limits, not mechanical stops. The calculation does not determine steering angle, wheel-centre displacement, spring forces, shock eye articulation or collisions. Small stroke margins warrant physical verification.

## 4. Integration implications

M004 used nominal planar kingpin spacing of 190 mm and a 172.840 mm cross-link. M005's upper/lower ball axes and steering rod ends are in 3D. The M005 neutral outer steering ball spacing is 149 mm (not a final tie-rod length), and the M004 fixed axle cannot simply be retained. Use articulated links with a chassis-fixed steering actuator and optimize the inner link hardpoints to minimize toe change with bump/droop. Verify the 35° inner steering target and the outer angle against the 260 mm wheelbase and 190 mm target track; do not assume the previous planar sweep remains valid.

## 5. Structural limits

No vehicle mass, corner load, spring rate, impact case, material data or fatigue requirement has been finalized. No load or strength result is claimed. The near-zero knuckle insert-to-bearing-seat ligament in the current export is a manufacturing blocker independently of the nominal motion calculation.
