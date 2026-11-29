# Development roadmap

| Version | Deliverable | Exit criteria |
|---|---|---|
| 0.1.0 | Project foundation | Repository, requirements, branding and initial component candidates |
| 0.2.0 | Rear axle | CAD motor envelope, differential kinematics, shaft and bearing layout |
| 0.3.0 | Front axle | Ackermann linkage, steering torque estimate, clearance check |
| 0.4.0 | Ground CAD | Suspension, modular chassis, virtual full assembly and reserved lift interfaces |
| 0.5.0 | Virtual ground validation | Ground motion, braking, handling, structural assumptions, CAD/slicer mass and inertia budget |
| 0.6.0 | Lift feasibility | Iterative takeoff mass, candidate propulsion data and packaging review |
| 0.7.0 | Integrated aerial simulation | Short hops, attitude correction, recovery, feasibility assessment of rotations, uncertainty analysis |
| 0.9.0 | Digital design freeze | All agreed requirements reviewed, unresolved risks closed or scope formally revised |
| 1.0.0 | Ground hardware | After digital gate: procurement, physical measurements, assembly and ground validation |
| 2.0.0 | Experimental lift hardware | Conditional on measured performance and separate safety approval; stable physical hops first |

## Next tasks

- [ ] Install FreeCAD and learn sketch constraints and assemblies.
- [ ] Create the vehicle master geometry.
- [ ] Model the candidate motor envelope and shaft (verify dimensional drawing first).
- [ ] Research differential topology and tooth geometry.
- [ ] Build differential CAD and validate relative output rotation.
- [ ] Design steering geometry and model the MG996R envelope.

## Gate policy

Do not interpret a version tag as proof of capability. Record actual test evidence and deviations. Flight hardware is not a commitment until the model and later physical safety tests justify it. All schedules remain flexible.
