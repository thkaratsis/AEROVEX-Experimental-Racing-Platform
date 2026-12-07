#!/usr/bin/env python3
"""Nominal planar AVX-M004 four-bar sweep. Standard library only.
This is not a Fusion joint replay or a load simulation.
Coordinates: X lateral, Y forward, positive left turn rotates CCW.
"""
import csv
import math
from pathlib import Path

TRACK = 190.0
WHEELBASE = 260.0
ARM = 25.0
ALPHA = math.atan(TRACK / (2 * WHEELBASE))
DX = ARM * math.sin(ALPHA)
DY = -ARM * math.cos(ALPHA)
TIE = TRACK - 2 * DX


def solve(inner_deg):
    t = math.radians(inner_deg)
    ax = -TRACK / 2 + DX * math.cos(t) - DY * math.sin(t)
    ay = DX * math.sin(t) + DY * math.cos(t)
    # Circle intersection: right arm end B around right kingpin Q,
    # and tie rod length TIE around left arm end A.
    qx = TRACK / 2
    zx, zy = ax - qx, ay
    d = math.hypot(zx, zy)
    ex, ey = zx / d, zy / d
    u = (ARM**2 + d**2 - TIE**2) / (2 * d)
    h = math.sqrt(max(0.0, ARM**2 - u**2))
    options = [(qx + u * ex - h * ey, u * ey + h * ex),
               (qx + u * ex + h * ey, u * ey - h * ex)]
    bx, by = min(options, key=lambda p: p[1])  # rearward branch
    wx, wy = -DX, DY
    outer = math.degrees(math.atan2(wx * by - wy * (bx-qx),
                                    wx * (bx-qx) + wy * by))
    if inner_deg == 0:
        ideal = outer = 0.0
    else:
        ideal = math.degrees(math.atan2(1.0, 1/math.tan(t) + TRACK/WHEELBASE))
    mx, my = (ax+bx)/2, (ay+by)/2
    radius = math.hypot(mx, my)
    connector = math.degrees(math.atan2(mx, -my))
    return (inner_deg, ideal, outer, outer-ideal, radius, connector)


def main():
    dest = Path(__file__).with_name('steering_sweep.csv')
    with dest.open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['inner_deg','ideal_outer_deg','predicted_outer_deg',
                    'outer_error_deg','slot_pin_radius_mm','connector_angle_deg'])
        for deg in range(36):
            w.writerow([f'{v:.6f}' for v in solve(deg)])
    print(f'Arm angle {math.degrees(ALPHA):.6f} deg; tie rod {TIE:.6f} mm')
    print('35-degree row:', solve(35))
    print(f'Saved {dest.name}')


if __name__ == '__main__':
    main()
