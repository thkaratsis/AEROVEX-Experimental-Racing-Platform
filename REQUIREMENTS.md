# Engineering requirements — baseline 0.1

Status: provisional; all verification pending. Units: SI unless indicated. Changes belong in a dated design decision record.

| ID | Requirement / proposed target | Verification |
|---|---|---|
| SYS-01 | Original Formula-inspired RC vehicle | CAD and design review |
| SYS-02 | No procurement or printing until digital design gate passes | Signed gate checklist |
| SYS-03 | Modular and serviceable front, center and rear assemblies | Assembly review |
| GEO-01 | 400 × 240 mm envelope; wheelbase 260 mm; track 190 mm | Master CAD sketch |
| GEO-02 | 70 mm wheels, preliminary 25/30 mm front/rear tyre width | CAD clearance check |
| GEO-03 | 15–20 mm static ground clearance; 10–15 mm suspension travel targets | Motion study |
| M-01 | Single-motor rear drive with open mechanical differential | Kinematic and load analysis |
| M-02 | Front Ackermann steering, preliminary inner limit 35° | Linkage simulation |
| M-03 | Independent suspension; landing-load provision | Articulation and structural review |
| M-04 | Replaceable motor and servo mounts | CAD assembly review |
| M-05 | Reserve volume and structural interfaces for four lift units, ducts and wiring | Packaging study |
| G-01 | Predictable acceleration, steering and braking | Ground simulation |
| G-02 | No unintended linkage collisions through operating range | CAD motion study |
| A-01 | Investigate short vertical hops (initial 0.10–0.30 m) | Integrated dynamics simulation |
| A-02 | Evaluate complete rotation and recovery; not a guaranteed deliverable | Dynamics and robustness review |
| E-01 | Low-voltage architecture, with documented current and thermal limits | Electrical review |
| E-02 | Mode interlocks, remote stop and fault handling | Software test and safety review |
| D-01 | Record masses, evidence, uncertainties, versions and reproducible results | Documentation audit |

No fixed ground or takeoff mass is approved. Use CAD part volumes, slicer estimates and net component masses, then iterate with the flight-system additions. Do not substitute packaged mass or stall torque for verified operating values.

The project may be re-scoped if full rotations are not feasible; a new design gate decision must document the revised objectives before manufacturing. No high-voltage system is planned.
