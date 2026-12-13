# AVX-M005 — Assembly and Integration Concept

**Digital assembly instructions only.** Do not fabricate the current knuckle: its insert-to-bearing-seat ligament is inadequate. The hardware below remains provisional.

## 1. CAD files and neutral pose

Open the native F3D in Fusion to retain authored relationships. The STEP is neutral solid geometry only and does not encode Fusion joints. The provided filenames have been normalized for repository organization without changing bytes. Do not insert a duplicate copy into the same active assembly. Verify the native document opens, save a backup, and resolve any joint warnings before reuse.

## 2. Rigid groups and joints

Use the FR prefix on the right and FL on the mirrored left. Per side:

| Relationship suffix | Components / setting |
|---|---|
| `_Chassis_Rigid_Group` | Four pivot brackets and upper shock mount; fix one member only |
| `_Upper_Arm_Group` | Upper wishbone and its rod-end reference |
| `_Lower_Arm_Group` | Lower wishbone and its rod-end reference |
| `_Knuckle_Group` | Knuckle and two bearing reference solids |
| `_Upper_Pivot` | Revolute, upper wishbone to upper chassis bracket; axis global Y at X ±45, Z48 |
| `_Lower_Pivot` | Revolute, lower wishbone to lower chassis bracket; axis global Y at X ±40, Z24 |
| `_Upper_Ball_Joint` | Ball, upper rod end to knuckle at actual head midpoint |
| `_Lower_Ball_Joint` | Ball, lower rod end to knuckle at actual head midpoint |
| `_Steering_Ball_Joint` | Ball, steering rod end to knuckle; steering rod end remains independent |

Intended total: eight rigid groups, ten motion joints and two temporary fixed chassis references. This is the intended relationship scheme, not a verified enumeration of the native file.

Start with neutral positions and only chassis grounding. Check independent wishbone revolute motion before closing the two-ball linkage. Use one revolute joint per wishbone; both inner bosses share its axis. Joint local Z is not necessarily global Y: verify rotation with Drive Joint. Use exact ball-centre coordinates from [DESIGN_CALCULATIONS.md](DESIGN_CALCULATIONS.md), rather than top/bottom bore edges. Leave ball limits open initially, then set physical articulation limits from actual hardware. Preliminary lower/upper rotation limits ±10°/±13°. Test ±1°, ±3°, then full intended range. Do not rigidly attach the steering rod end to the knuckle; do not lock both arms together. An accidentally grounded upper wishbone previously prevented motion.

## 3. Physical interface concept (not assembly approval)

- Fit smooth pivot pins/shoulder fasteners in the double-shear brackets with suitable axial spacers and positive retention. Do not clamp rotating wishbones between bracket ears. Check countersunk inner fastener clearance against the damper.
- Use confirmed threaded studs, jam nuts and appropriately specified inserts for rod-end-to-wishbone connections. Confirm insertion depth, adjustment and sufficient material around the boss.
- Redesign upper/lower knuckle ball fastener retention before physical assembly. Seat screw/spacer against the spherical inner race only, permitting the outer rod-end housing to articulate. Do not insert fasteners into bearing cavities.
- Use the 604ZZ outer-ring seating and a suitable shaft/spacer/retention arrangement; physical bearings have independent rings even though CAD uses a rigid annular reference.
- Restore measured shock reference geometry when assessing dynamic clearance; do not rigidly connect its two ends with a solid cylinder. A telescopic model is optional; eye-distance checks remain necessary.

## 4. M006 integration

![Top view](top_view.png)

Bring M004 and the bilateral M005 design into a new front axle assembly. Preserve the M005 global coordinate convention; reconcile M004's earlier axle origin and planar reference with the current front axle. Fix actuator support relative to the chassis, remove/disable incompatible fixed-axle references and adapt the linkage with articulated tie rods. Use the actual steering ball centres at X ±74.5, Y −24, Z44. A free steering DOF while the suspension moves is expected until the links are constrained. Check independent left/right bump and droop, combined steering and travel, toe/camber changes, actuator travel, bearing/slot hardware, spring/tyre envelopes and bump steer. Do not add a redundant kingpin revolute joint to the two-ball suspension loop.

Final chassis supports, wheel hubs/shafts, wheel rim packaging and load validation are subsequent work. Resolve the manufacturing blocker independently of the M006 digital integration.
