# AVX-M007 — Design Calculations

**Basis:** R03 geometry, author mounting update dated 2026-12-20, earlier R02/R03 engineering records and vehicle targets. Units mm unless specified. Coordinates X lateral, Y forward, Z up.

## 1. Gear train geometry

| Gear | Teeth | Pitch diameter | Nominal outside diameter | Axis (Y,Z) |
|---|---:|---:|---:|---|
| Motor pinion | 18 | 18 | 20 | 62.85782, 52.78455 |
| Idler | 24 | 24 | 26 | 42.10000, 49.00000 |
| Differential ring | 60 | 60 | 62 | 0, 49 |

Module m=1, pressure angle 20°. The standard centre distances are m(18+24)/2=21 and m(24+60)/2=42. The R03 distances are 21.100 and 42.100 respectively, adding 0.100 mm per mesh. The common face range is X=−20.5..−14.5 (6 mm). During the R03 correction the idler phase changed +0.5° and the pinion phase −2° about +X, independently. Earlier sampled profile sweeps indicated minimum radial gaps of ~0.113 mm (pinion/idler) and ~0.084 mm (idler/ring); these are **not tangential backlash** or measured physical running clearance.

The intermediate gear cancels from the reduction: i=(24/18)(60/24)=60/18=3.333. The motor and ring have the same direction of rotation about a consistently oriented X axis. Ideal ring torque is 3.333 times motor torque, less losses; an ideal open differential splits torque between outputs, limited by available traction and component strength. The idler changes packaging but does not increase overall reduction.

## 2. Speed target

For equal wheel speeds in straight-line motion and diameter D=0.070 m:

- Wheel rpm = motor rpm / i
- Vehicle speed (km/h) = motor rpm × πD × 60 / (1000i)
- At 25 km/h: wheel rpm = 1894.70; motor rpm = 6315.67.

| Motor rpm under load | Ideal speed (km/h) |
|---:|---:|
| 3000 | 11.88 |
| 5000 | 19.79 |
| 6316 | 25.00 |
| 8000 | 31.67 |
| 10000 | 39.58 |

![Speed versus motor rpm](drivetrain_curve.png)

The 35T brushed 540 is the selected motor type, not a confirmed torque/speed curve. Battery voltage, ESC, motor winding, loaded radius, rolling loss, slip and vehicle mass are not finalized. Do not equate no-load rpm to achieved road speed. [rear_axle.py](rear_axle.py) regenerates [drivetrain_sweep.csv](drivetrain_sweep.csv).

## 3. Rear suspension and dogbone hardpoints

| Point | Right side (X,Y,Z) | Left side |
|---|---|---|
| Upper inner pivot axis | 45, along Y, 57.5 | mirrored X |
| Lower inner pivot axis | 40, along Y, 24 | mirrored X |
| Upper ball | 79.89, −1.312, 59.5 | mirrored X |
| Lower ball | 84.11, 1.312, 20 | mirrored X |
| Differential cup ball centre | 42, 0, 49 | mirrored X |
| Outer cup ball centre | 85.29, 0, 35 | mirrored X |
| Rear toe link inner eye | 39, −24, 44 | mirrored X |
| Rear toe link outer eye | 74.5, −24, 44 | mirrored X |
| Damper upper eye | 36, −36.5, 76 | mirrored X |
| Damper lower eye | 54, −36.5, 33.3294 | mirrored X |
| Reference wheel centre | 95, 0, 35 | mirrored X |

Static eye-to-eye damper length sqrt(18²+42.6706²)=46.312 mm. The steel dogbone reference is 51 mm overall (CAD: ~45.50 mm ball-centre span); delta X=43.29 and delta Z=−14 give sqrt(43.29²+14²)=45.498 mm, shaft incline ~17.92° from horizontal. Nominal cup OD12.5; entrance Ø10.3 tapering to Ø6 over 4.65; slot width 2.3; shaft Ø3, ball Ø5.5 and cross-pin Ø2 × 7.5. Physical commercial dogbones must be measured before finalizing cups; overall length alone is insufficient.

The earlier R02 ideal linkage sweep sampled ±7.5 mm wheel vertical displacement and showed ~43.69–49.087 mm damper length, camber +1.368° to −1.739°, and nominal dogbone plunge change +1.073 to −1.046 mm (the sign follows the original model). These are archived reference calculations, not a new R03 motion replay. Final suspension joints, damper end stops, toe stability, cup engagement and wheel/body clearance must be validated with actual parts.

![Earlier nominal suspension sweep](suspension_curve.png)

## 4. Driven wheel and bearing interfaces

At ride height the right rim/tyre spans X82.5..107.5. Inside rim barrel Ø61; rim OD64. Outer bearing X97.79..101.79, spacer X101.79..103.50 (length 1.71), rim disc X103.50..107.50, drive flange Ø22 × 4 at X107.50..111.50. Mirror X for left. Four Ø3.4 rim holes on Ø16 pitch circle mate with four nominal M3 holes in the flange. D-bore is Ø4.06 with flat distance 1.63; axle Ø4 with flat distance 1.60. Shaft end is an M3 × 0.5 thread reference. R02 nominal rim-to-upright clearance = 1.64 mm, head clearance = 0.91 mm with 0.8 mm head envelope. These are carried-over nominal wheel checks, not new swept verification. Outer tyre span = 190+25 = 215; axle-tip span = 234. Do not design M008 wheel width or body clearance from tyre span alone.

## 5. Chassis interface and load validation

Chassis top reference Z16; a proposed 4 mm chassis plate has underside Z12, nominal 12 mm clearance from the ground plane at Z0 with Ø70 tyres. Loaded deflection, screws and final wheel radius affect clearance. Use the actual hole centres in [CHASSIS_MOUNTING.csv](CHASSIS_MOUNTING.csv); these coordinates are not a completed chassis plate design. The left pad measures 20 × 15.95 × 4.5 in bounding envelope. Two Ø3.2 holes at Y−21.13 and −16.56 are only 4.57 apart; typical M3 hardware must be selected for space. The left pad was checked against the nominal ring rotational envelope; radial separation is ~2.00 mm. A proposed 6 mm pad thickness is not in the supplied export.

No load-case forces, torque limits, safety factor or fatigue life are claimed. ASA is the initial test-print material; gear strength, wear, motor temperature and layer orientation require physical tests before increasing load or material selection.
