# AVX-M002 — MG996R Steering Servo

**Revision 0.1 | Preliminary reference model | AEROVEX**

![Servo assembly, front isometric view](front_view.png)

A simplified external CAD assembly of the candidate Waveshare MG996R steering servo, created in Autodesk Fusion for the AEROVEX Ackermann steering system. The housing, output shaft and custom double-sided reference horn are modeled separately. The horn is a preliminary linkage geometry, not an OEM horn or a printable spline interface.

## Reference dimensions

| Parameter | CAD value |
|---|---:|
| Housing (L × W × H) | 40.7 × 19.7 × 36.6 mm |
| Overall mounting length | 53.6 mm |
| Mounting tab underside height / thickness | 26.6 / 2.5 mm |
| Mounting holes | 4 × Ø3.5 mm |
| Mounting hole pattern | 49.5 × 10 mm |
| Output shaft diameter / height | 6 / 3.8 mm |
| Height without / with horn | 42.9 / 45.9 mm |
| Horn (L × W × T) | 40 × 10 × 3 mm |
| Horn hole diameter / spacing | 2.5 / 30 mm |

The dimensional targets were agreed for preliminary CAD packaging; several are estimates rather than verified Waveshare specifications. The candidate servo has a listed mass of 55 g and stall torque of 11 kgf·cm at 6 V; confirm the exact purchased unit and do not use stall torque as continuous torque.

## Motion and validation

The author reports successful Fusion motion testing with the housing stationary and the shaft and horn rotating together. The design uses a rigid shaft-to-horn connection and a revolute joint with intended limits of ±90°. The native joint settings were not independently verified. STEP inspection confirmed three valid solids and no positive-volume overlaps; one 0.15 mm lateral offset of the horn holes remains. See [VALIDATION.md](VALIDATION.md).

## CAD and previews

- [Native Fusion archive](AVX-M002-MG996R-Servo.f3d)
- [STEP geometry](AVX-M002-MG996R-Servo.step)
- [Rear isometric view](rear_view.png)
- [Top view](top_view.png)

![Top view](top_view.png)

Previews were generated from the supplied STEP geometry, with illustrative colors. The Fusion archive and STEP are unchanged copies of the supplied recovered exports, renamed for repository organization.

## Limitations

No actual spline teeth, retaining screw interface, cable or internal gears are modeled. Mounting holes are enclosed, with only 0.3 mm nominal outer edge ligament; verify the real tab shape and hardware clearance before designing the mount. Do not use solid-envelope volume to estimate actual servo mass or inertia. Physical fit, loading and actual servo travel remain unvalidated.

## Component references

- [GRobotronics — Waveshare MG996R](https://grobotronics.com/servo-standard-11kg.cm-metal-gears-waveshare-mg996r.html)
- [Waveshare MG996R](https://www.waveshare.com/mg996r-servo.htm)
- [Generic MG996R reference drawing](https://www.handsontec.com/dataspecs/motor_fan/MG996R.pdf)

Independent engineering project. No affiliation with the component manufacturer is implied.
