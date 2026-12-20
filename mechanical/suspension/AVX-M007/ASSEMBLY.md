# AVX-M007 — Assembly Concept

**Revision:** R03 author mounting update. This is a proposed assembly sequence for the digital prototype; exact hardware, printed fits and load-carrying interfaces must be checked before assembly.

## 1. Preparation

1. Open the complete STEP at the rear-module origin. Do not insert another R01/R02 assembly on top of it. Restore joints in the native design as needed.
2. Print dimensioned test coupons for bearings, D-bores and inserts using ASA before printing the complete load-bearing parts. Measure real bearings, dogbones, motor and hardware. Ream or revise the parts to actual fit rather than forcing bearings into prints.
3. Deburr and check gear pitch alignment, shaft bores, cup slots and swept clearance before attaching the motor.

## 2. Differential and fixed support

1. Assemble the M003 bevel differential with cross shaft, spider gears, side gears and output shafts. Ensure both outputs rotate freely relative to the carrier.
2. Locate the ring on its carrier and fit the integrated Ø15 journals into two 6702ZZ bearings (15 × 21 × 4). Place the carrier into the left and right tower seats while confirming shoulder endplay and alignment about the X axis.
3. Fit the outdrive cups on the Ø5 output shafts; align Ø2 cross-pin locations at |X|30.5 and use an appropriate retained steel pin. Fit real parts per their measured geometry.
4. Support the idler on the Ø4 D-flat axle with two 604ZZ bearings, inner-race spacers and suitable retaining clips. Select actual groove and clip dimensions; the STEP envelopes are not groove fabrication drawings.

## 3. Motor and gears

1. Secure the printed motor cradle to the fixed tower interfaces. Confirm physical motor body clearance, ventilation, terminal access and screw depth for the selected 540 motor.
2. Fit the 18T pinion to its shaft and retain it using suitable hardware; confirm the real motor shaft fit and torque capacity. Mesh with the 24T idler, which meshes with the 60T ring.
3. Locate the pinion axis at Y62.85782, Z52.78455 and idler at Y42.1, Z49.0; axes parallel to X. Align the 6 mm tooth faces and set actual backlash using the available adjustment.
4. Turn the ring and both output shafts by hand over multiple revolutions. Confirm no hard spots before mounting the motor electrically. Avoid contact between body/enclosure, fasteners, wiring and gears.

## 4. Suspension corners

1. Attach the upper and lower arms to mirrored chassis-side pivot brackets; align the nominal axes at X±45/Z57.5 and X±40/Z24. Retain the pivot shafts without binding.
2. Inspect each upright's bearing and rod-end interface. Fit two 604ZZ wheel bearings and the inner-race spacer per side, then insert the driven axle/cup.
3. Attach upper/lower spherical rod ends; fit the fixed rear toe link between the chassis-side and upright eyes. The rear toe links are not driven by a servo.
4. Insert one steel 51 mm nominal dogbone per side between cups; check engagement throughout intended suspension travel. Do not use the unverified printed reference as a high-speed steel replacement.
5. Fit dampers to their upper and lower eyes (static distance ~46.31). Check actual travel and loaded ride height. Verify no binding when articulating one side or both sides.

## 5. Provisional driven wheel stack

Right-side positions are mirrored on the left. Attach each Ø22 × 4 drive flange to the outer rim face with four M3 × 8 ultra-low-head screws (model head height 0.8 mm). Fit the 1.71 mm spacer against the outer bearing inner race, align the D-flat, slide the wheel onto the axle and secure with washer and M3 locknut. Check actual flange thread engagement, retention and runout; do not over-tighten against the bearings. M008 will finalize the wheel architecture.

## 6. Chassis mounting

- Use datum Z16 for the chassis top; the plate thickness and outline are future design choices.
- Locate all vertical pilots using [CHASSIS_MOUNTING.csv](CHASSIS_MOUNTING.csv). Use the recommended outer two right tower positions and one left hole provisionally; redesign if the load case demands more fasteners. The three base holes form the motor-cradle mounting line.
- Choose metal hardware and retention to suit actual access. Printed thread/insert pilot dimensions depend on the insert design, not just the nominal M3 diameter. Verify no screw reaches the gear path or motor internals.
- The intended overall car cover is not included in this STEP. Ensure the final enclosure protects the rotating assembly as well as enabling inspection and airflow.

## 7. Acceptance before powered testing

Run through bearing free motion, gear backlash, cup engagement at bump/droop, wheel retention, fastener clearance, cable routing and mounted alignment. Low-speed unloaded testing precedes any on-ground load test. See [VALIDATION.md](VALIDATION.md) for the remaining release gates.
