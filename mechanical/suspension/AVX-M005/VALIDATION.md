# AVX-M005 — CAD and Kinematic Validation

**Date:** 2026-12-13  
**Status:** Preliminary — author-reported motion pass; manufacturing and M006 integration gates open.

## Evidence and method

- Source: `AVX-M005_FR_Integrated.step` and `AVX-M005_FR_Integrated.f3d`, supplied by the author. STEP header identifies Autodesk Translation Framework and export timestamp 2026-12-13T17:14:30+02:00. Despite the FR filename, both sides are included.
- F3D: ZIP directory was readable; 82 entries, including BREP, design/browser segments and preview entries. Full Python ZIP integrity test could not complete because compression method 93 is unsupported by the available ZIP reader. No native Fusion runtime was used; timeline, grounding, joint definitions and motion were not independently replayed.
- STEP: CadQuery/OpenCASCADE import of 26 named occurrences, each with one valid solid. Measured bounds, cylindrical features and surface distances in assembly coordinates. Of 325 possible pairs, 14 had positive bounding-box overlap on all axes and were tested by solid Boolean intersection. No positive intersection exceeded 0.00001 mm³. Tangential contact and manufacturing tolerances are not established by this check.
- Motion evidence: author's report of coordinated motion for both sides after removing unwanted grounding. Nominal analytical sweep is independently reproduced from hardpoints, not a Fusion measurement or final-assembly collision sweep.

## Component integrity

| Component family | Quantity | Volume per right-side solid (mm³) |
|---|---:|---:|
| Upper wishbone | 2 | 4442.07 |
| Lower wishbone | 2 | 6964.34 |
| Steering knuckle | 2 | 5236.25 |
| Chassis bracket | 8 | 1853.16 |
| Bearing reference | 4 | 402.12 |
| Upper shock mount | 2 | 1819.97 |
| Upper rod end | 2 | 468.42 |
| Lower rod end | 2 | 468.24 |
| Steering rod end | 2 | 468.53 |

Envelope: X −90 to +90, Y −30 to +27.3, Z 16 to 62.04 mm (180 × 57.3 × 46.04 mm). This excludes wheels, dampers, fasteners, linkage and chassis. Mirrored counterparts have equal volumes to the reported precision and reflected bounds. See [CAD_MEASUREMENTS.csv](CAD_MEASUREMENTS.csv).

## Dimensional checks and open issues

| Feature | Measured STEP geometry | Assessment |
|---|---|---|
| Upper/lower ball centres | FR (79.89, −1.312, 50), (84.11, +1.312, 20); FL reflected X | Nominal caster and KPI retained |
| Steering ball centre | FR (74.5, −24, 44), FL reflected X | M006 outer tie-rod hardpoint |
| Upper/lower knuckle mounting faces | Z45 / Z25 | 1 mm nominal axial gap to 8 mm rod-end head envelope |
| Upper/lower insert pockets | Ø4 × 4 mm, aligned to corresponding ball centre | **Critical: thin remaining material near bearing seats; redesign** |
| Central axle cavity | Ø10, X78–86 on FR | Clearance for shaft region; retain bore integrity |
| Bearing housing | Ø18, X74–90 on FR | Nominal 16 mm axial length |
| Bearing seats | ~Ø12, inner seat to X78; outer cylindrical seat X86–89.5, entrance region to X90 | Bearing fit and axial retention unverified |
| Bearing references | Ø4 bore × Ø12 OD × 4 mm | Matches nominal 604ZZ geometry |
| Steering pad and hole | Ø8 × 1 pad; Ø3.4 through-hole, Z32–39 | Verify spacer stack and clamp only the spherical inner race |
| Upper/lower wishbone pivots | Ø3.4 holes, Ø12 main bosses, 10 mm boss width | Smooth Ø3 pins/shoulder screws and axial retention required |
| Chassis bracket fork | 10.6 mm nominal gap; 3 / 4 mm ears | Nominal 0.3 mm clearance each side, actual print tolerances open |
| Chassis bracket base | Two Ø3.4 holes, 7 mm vertical pitch, countersink | Final rigid chassis support and fastener access open |
| Wishbone connector | Ø11 reinforced region, Ø4 pilot region and smaller axial continuation | Actual insert size, newly edited hole details, thread and load capacity open |
| Rod-end reference | Ø7.5 head, Ø5 stem, Ø3 ball bore, 8 mm head thickness | Head thickness is an assumed envelope, not verified hardware |
| Shock upper/lower mounting axes | Ø3.4, along global Y | 7 mm nominal gap; real eye dimensions and spring clearances open |
| Camber | Bearing axis horizontal at exported pose | 0° nominal; −1° target not implemented |

### Critical knuckle pocket issue

The upper and lower Ø4 blind pockets end at Z41 and Z29. The measured minimum distance from each cylindrical pocket surface to the Ø10 central axle cavity is about 1.000 mm. However, that is **not the minimum distance to the entire bearing cavity**: the upper pocket approaches the inner ~Ø12 bearing seat to 0.03433 mm; the lower pocket approaches the outer Ø12 bearing seat to 0.03443 mm. These distances are calculated between CAD faces, not a measured physical wall. The two pockets do not need to visibly break through for this to be unacceptable: such a near-zero ligament is not a robust printable or load-bearing feature. Mirrored geometry inherits the issue.

Do not install heat-set inserts, drill or manufacture this knuckle as released. Redesign the screw retention/boss and bearing support while preserving ball centres where possible. Consider a reinforced external support or revised mechanical capture; select actual fastener/rod-end geometry and re-run section, clearance, load and fatigue checks. A nominal 2 mm wall target is only an initial packaging heuristic, not a strength guarantee.

## Functional verification record

| Check | Evidence | Status |
|---|---|---|
| Both suspensions move | Author report | Reported pass |
| Mirrored hardpoints and dimensions | STEP geometry | Pass at exported pose |
| Static positive-volume solid intersection | STEP Boolean checks | Pass at exported pose only |
| Damper operating length | Independent nominal 11-point calculation | 43.645–49.684 mm, calculated pass |
| Lower ball vertical excursion | Analytical hardpoint model | 15.319 mm; not actual wheel travel |
| Full wheel travel and combined steer/bump envelope | Not measured | Open |
| Actual rod-end articulation, thread and load rating | Seller drawing incomplete | Open |
| Knuckle insert pocket ligament | STEP surface distances | Fail / redesign required |
| Native Fusion joint origins and remaining warning | No native runtime replay | Open |
| Bump steer, Ackermann angles and toe | M006 | Open |
| Physical damper fit, spring rate, damping and travel stops | Not tested | Open |
| Structural loads, fatigue, bearing fits and retention | Not tested | Open |

## Release gates

Before manufacturing: redesign the knuckle retention interfaces; verify real hardware dimensions and threads; establish bearing/shaft fits and retention; specify spacers, smooth pins, screw engagement, print material/orientation and load cases; check articulation, spring and tool access; complete FEA or appropriate strength calculations and physical validation. Before powered motion: integrate M004 in M006, establish steering limits, measure toe/bump steer and wheel travel, and run combined dynamic clearance checks. The neutral static geometry and nominal stroke results do not certify manufacturing or physical operation.
