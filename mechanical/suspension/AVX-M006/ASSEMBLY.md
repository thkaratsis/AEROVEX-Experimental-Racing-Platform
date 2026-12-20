# AVX-M006 — Assembly and Integration Concept

**Digital assembly instructions only.** Resolve the knuckle retention and steering-interface blockers in [VALIDATION.md](VALIDATION.md) before fabrication.

## 1. CAD files and neutral pose

Open the provided native F3Z in Fusion to retain authored component relationships. The separately supplied STEP contains static neutral geometry only. Do not insert duplicated M004/M005 references into the assembly. Compare native and STEP geometry before re-exporting.

## 2. Intended rigid groups and joints

| Relationship | Components / setting |
|---|---|
| Chassis reference | Integrated servo base, four brackets per side, shock mounting plates and actuator housing fixed relative to chassis |
| Upper/lower arm | Rotate about global Y through X±45/Z48 and X±40/Z24 respectively |
| Upper/lower ball joints | Spherical at actual rod-end head centres |
| Knuckle | Rigid bearing housing, wheel spindle revolute about bearing axis (wheel/spindle not in STEP) |
| Steering linkage | Independent outer ball joints and articulated inner pick-ups on opposite sides of the horn adapter |
| Servo | Revolute about measured Z-axis at X0.10, Y2.95; nominal rotation limits to be established |
| Damper | Two eye articulations plus telescopic axial motion; do not constrain as a rigid rod |

Use a single fixed reference; avoid grounding moving arms and do not impose redundant kingpin revolute constraints on the two-ball linkage. The saved STEP is not a verified native joint list.

## 3. Physical interface concept (not assembly approval)

- Fit the actual commercial 604ZZ bearings with correct outer-seat and inner-race support; verify spindle dimensions, retention and separation. Redesign knuckle fastener retention first.
- Fit the four M005 chassis brackets per side to the measured servo base (use actual screw engagement and clearance). Fit smooth pivot pins, spacers and retention hardware. Check tool access.
- Attach the upper damper mounting plates and clevises using the measured X±17, Y−5.967 and +7.033 hole stations; resolve the nominal 0.26 mm air gap and choose suitable screws/spacers. Confirm actual damper eye length, spring clearance and usable travel.
- Keep one appropriate centred servo horn/adapter; remove or suppress the off-axis metal horn reference after confirming its purpose. Use the actual compatible MG996R spline instead of the overlapping shaft/bore envelopes. Attach the adapter concentrically, with its two Ø3.2 pick-ups at X±8, Y−32.
- Connect the two Ø3 reference links using actual threaded/adjustable rods and spherical joints. Resolve the 5 mm nominal height from adapter top to inner rod axis with real joints/spacers; prevent binding at combined travel and steer.

## 4. Front module and M008/chassis interface

![Top view](top_view.png)

- Preserve axle-centre origin, X right/Y forward/Z up. Target wheel centres X±95, Y0, Z35; track 190 mm. Final wheel/spindle design is M008 and must be checked against the front upright and steering envelope, not assumed from the rear flange.
- Flat base begins at Z16; use this as a provisional chassis top/mating plane. Design front chassis fastener pattern after hardware and electronic packaging are frozen.
- Set neutral servo, verify left/right toe alignment, then test small increments of steering and suspension separately before combining. Measure actual inner/outer angle against the theoretical targets in [DESIGN_CALCULATIONS.md](DESIGN_CALCULATIONS.md).
- Provide mechanical travel limits, suitable wire strain relief, and accessible fasteners. Re-run interference checks with the finalized chassis, wheels, shocks and all moving joints.
