# AVX-M001 — DC Gearmotor

**Revision 1.0 | Preliminary reference model | AEROVEX**

A simplified external CAD model of the 25 mm, 400 RPM brushed DC metal gearmotor under consideration for the AEROVEX rear-wheel-drive system. Designed in Autodesk Fusion from the supplied technical drawing for packaging, mounting and assembly development.

![Front view of AVX-M001](front_view.png)

## Specifications

| Parameter | Value |
|---|---|
| Motor type | Brushed DC gearmotor |
| Operating voltage | 9–12 V (supplier listing) |
| Listed speed at 12 V | 400 RPM |
| Gearbox diameter | 25 mm |
| Gearbox length | 23 mm (provisional) |
| Motor diameter | 24.4 mm |
| Motor length | 30.8 mm |
| Output shaft diameter | 4 mm |
| D-flat thickness | 3.5 mm |
| Shaft protrusion, including collar | 12.5 mm |
| Mounting interface | 2 × M3, represented by simplified recesses |
| Mounting hole spacing | 17 mm |
| Terminal spacing | 18.3 mm |
| Overall modeled length | 69.8 mm (includes provisional dimensions) |
| Actual motor mass | Not confirmed |

## CAD files

- `AVX-M001-DC-Gearmotor-25mm.f3d` — native editable Fusion design.
- `AVX-M001-DC-Gearmotor-25mm.step` — neutral solid geometry for other CAD tools and inspection.

The model consists of five solid bodies: gearbox (including collar), motor housing, D-shaped output shaft and two electrical terminals.

## Rear view

![Rear view of AVX-M001](rear_view.png)

## Validation

See [VALIDATION.md](VALIDATION.md) for the STEP inspection and outstanding requirements.

## Limitations

This is an external packaging model, not a manufacturing drawing for the commercial motor. Gearbox length, mounting thread depth and some terminal dimensions remain provisional. Actual motor mass and continuous operating torque are not established. Do not use the solid CAD volume to infer the real motor mass. No hardware has been manufactured or tested.

## Component source

[GRobotronics — 25 mm 400 RPM DC gearmotor](https://grobotronics.com/metal-gearmotor-25mm-400rpm-9-12v.html)

---

AEROVEX — Experimental Racing Platform · Independent engineering project
