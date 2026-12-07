# AVX-M004 — Assembly concept and interfaces

## Scope

These are digital integration instructions, not a released manufacturing procedure. The supplied STEP has only six geometric solids. The Fusion archive also includes linked servo and legacy horn references. The author chose to defer final servo mounting to chassis design and proceed with AVX-M005 suspension and wheel-shaft design first.

## Proposed mechanical stack

1. Main pivots: seat one 604ZZ bearing in each steering arm, retain the outer ring in the housing and locate the inner ring on a Ø4 smooth steel kingpin. Design a locating sleeve/fastener for the current Ø5.2 axle holes or revise the holes. Spacer and screw head must support the inner ring only; avoid clamping outer ring or printed moving arm. Provide axial retention and free running clearance.
2. Tie rod: seat 623ZZ bearings in both end pockets. Use Ø3 smooth pins and appropriately sized spacers; check that the inner ring does not rub on the pocket shoulder or steering arm. Ø6 through-hole clearance must be compared with the actual bearing ring dimensions.
3. Central pivot: locate the 604ZZ concentrically with the hub and fixed axle. Review the current hub-side pocket and whether bearing installation, hub retention and two mounting screws can coexist. The screw holes are tangent to the nominal pocket in plan; redesign before hardware integration. The fixed support pin must not contact the rotating hub or servo shaft.
4. Slot: the current Ø5-wide slot is not compatible with a Ø6 roller. Choose a smaller roller/pin or widen the slot with sufficient wall thickness, then verify the full radial travel. Position the roller axially within the slot and provide a secure pin attachment to the tie rod; its existing Ø5 centre hole is not a Ø3 locating fit.
5. Servo: align the output axis with the central connector axis, attach the round metal hub to the output spline using the actual manufacturer's retaining screw and attach hub to connector with the appropriate fasteners. The housing must ultimately be rigidly mounted to the chassis; do not treat the servo as a structural wheel support.

## Fusion joint intent

| Interface | Idealized relationship |
|---|---|
| Fixed test axle to each arm | Revolute, vertical axis |
| Each arm to tie rod | Revolute, vertical axis |
| Fixed axle to central connector | Revolute, vertical axis |
| Central connector to tie rod | Pin-slot; rotation about vertical axis, sliding along connector length |
| Hub to connector | Rigid |
| Servo housing to future chassis | Rigid |
| Servo housing to its output shaft | Existing internal revolute |
| Shaft to round hub | Rigid |

Do not create redundant joints on the same components. When integrating the servo, use a single independent rotational constraint for the coaxial drive; a second support bearing can be represented geometrically without adding a redundant solver constraint. Inspect and suppress obsolete joints or hidden legacy components as needed. Actual native joint settings were not independently replayed.

## AVX-M005 handover

Preserve nominal 190 mm test kingpin spacing and 260 mm wheelbase as a starting reference, but do not assume that wheel centre track equals kingpin spacing once real uprights, scrub radius and wheel offset are introduced. Start with wheel centre, tyre envelope, stub axle/bearings and steering axis, then locate upper/lower wishbone joints. Target wheel diameter 70 mm, front tyre width 25 mm, 15–20 mm static clearance and 10–15 mm travel are provisional vehicle requirements.

The rigid planar reference axle is not the final suspension. Replace or adapt steering arms into uprights and use articulated links (ball joints or equivalent) where vertical travel demands them. A single rigid cross-link may bind or cause bump steer; establish chassis-side steering pick-ups and measure toe versus bump/rebound and combined steering. Recalculate Ackermann when track, steering axis or arm geometry changes. Final servo position and mount follow the suspension/chassis packaging study.
