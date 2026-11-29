# DEVLOG 001 — Foundation and drivetrain candidates

**Date:** 2026-11-29  
**Stage:** Concept / digital development  
**Status:** Design decisions proposed; validation pending.

## Objective

Create a Formula-inspired RC racing platform that challenges mechanical design skills and eventually explores short controlled aerial maneuvers. Develop the complete design digitally before purchasing or printing.

## Decisions

- Build the ground vehicle design first; reserve lift packaging and interfaces without choosing final lift motors.
- Use a single rear drive motor and open mechanical differential; front Ackermann steering.
- Investigate the 25 mm 400 rpm 9–12 V gearmotor and Waveshare MG996R as virtual candidates. Prefer replaceable mounts. Both require operating-load and mass verification.
- Use FreeCAD for mechanical engineering, Blender for appearance, Python for calculations and Webots for future integrated dynamics.
- Select the blue technical monogram (Concept 02) and independent AEROVEX branding.

## Evidence and uncertainties

At 400 rpm and 70 mm wheels, the 1:1 no-load speed estimate is 5.28 km/h; actual loaded speed will be lower. Supplier gross motor mass is not a verified net component mass. Steering load and final takeoff mass are unknown. No simulation results or physical measurements are claimed.

## Next action

Create a constrained master sketch, then the rear motor and differential assembly. Record CAD mass properties only after assigning materials and component masses.
