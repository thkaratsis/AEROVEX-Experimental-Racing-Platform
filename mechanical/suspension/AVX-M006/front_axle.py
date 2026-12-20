"""Reproduce the nominal M006 ideal Ackermann target and inherited planar
wishbone/damper sweep. Not a Fusion motion study. Units: mm and degrees.
Run: python front_axle.py (CSV only; matplotlib optional for plots).
"""
from pathlib import Path
import math
import csv

OUT = Path(__file__).resolve().parent
L, T = 260.0, 190.0
A, C, PA, PC = (79.89, 50.0), (84.11, 20.0), (45.0, 48.0), (40.0, 24.0)
U, S = (18.0, 56.04), (58.92, 33.3294)

def rotate(point, pivot, deg):
    x, z = (point[i]-pivot[i] for i in range(2))
    t = math.radians(deg)
    return (pivot[0]+x*math.cos(t)-z*math.sin(t),
            pivot[1]+x*math.sin(t)+z*math.cos(t))

def upper_rotation(c):
    # The Y offset remains constant: enforcing XZ spacing also enforces 3-D spacing.
    target = math.dist(A, C)
    def residual(t):
        return math.dist(rotate(A, PA, t), c)-target
    lo, hi = -30., 30.
    assert residual(lo)*residual(hi) <= 0
    for _ in range(60):
        mid = (lo+hi)/2
        if residual(lo)*residual(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo+hi)/2

def save(name, header, rows):
    with (OUT/name).open("w", newline="") as f:
        writer=csv.writer(f); writer.writerow(header); writer.writerows(rows)

def main():
    steering=[]
    for inner in range(0, 36):
        if inner == 0:
            outer, radius = 0., ""
        else:
            outer = math.degrees(math.atan(L/(L/math.tan(math.radians(inner))+T)))
            radius = round(L/math.tan(math.radians(inner))+T/2, 6)
        steering.append((inner, round(outer, 6), radius))
    save("steering_sweep.csv", ("inner_deg","ideal_outer_deg","rear_axle_midpoint_radius_mm"), steering)
    sweep=[]
    for lower in range(-10, 11):
        c = rotate(C, PC, lower)
        upper = upper_rotation(c)
        d = math.dist(rotate(S, PC, lower), U)
        sweep.append(tuple(round(v,6) for v in (lower,upper,c[0],c[1],c[1]-C[1],d)))
    save("suspension_sweep.csv", ("lower_arm_rotation_deg","upper_arm_rotation_deg","lower_ball_x_mm","lower_ball_z_mm","lower_ball_vertical_change_mm","damper_eye_length_mm"), sweep)
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return
    plt.rcParams.update({"font.size":11, "axes.spines.top":False, "axes.spines.right":False})
    fig,ax=plt.subplots(figsize=(8,4.6),layout="constrained")
    ax.plot([v[0] for v in steering],[v[1] for v in steering], color="#127b9b", linewidth=2.5,label="Ideal outer wheel")
    ax.plot([0,35],[0,35],"--",color="#888888",label="Equal steering angles")
    ax.scatter([35],[steering[-1][1]], color="#127b9b")
    ax.annotate("35° inner / 24.85° outer", (35,steering[-1][1]), xytext=(12,28), arrowprops={"arrowstyle":"->"})
    ax.set(title="M006 | Ideal Ackermann target · L 260 / T 190 mm",xlabel="Inner wheel angle (deg)",ylabel="Outer wheel angle (deg)")
    ax.grid(alpha=.22);ax.legend(loc="upper left");fig.savefig(OUT/"steering_curve.png",dpi=180);plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,4.6),layout="constrained")
    ax.axhspan(43,50,color="#dcebe6",label="Nominal inherited damper range")
    ax.plot([v[4] for v in sweep],[v[5] for v in sweep],color="#127b9b",lw=2.5,label="Ideal kinematic model")
    ax.set(title="M006 | Inherited nominal damper motion",xlabel="Lower-ball vertical change (mm)",ylabel="Damper eye length (mm)")
    ax.grid(alpha=.22);ax.legend();fig.savefig(OUT/"suspension_curve.png",dpi=180);plt.close(fig)

if __name__=="__main__":
    main()
