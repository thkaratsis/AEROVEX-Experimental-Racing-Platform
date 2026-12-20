"""Reproduce nominal M007 gear ratio/speed and intrinsic hardpoint distances.
The travel table is archived R02 ideal-linkage output, not recomputed R03
kinematics. No motor performance curve or load model is assumed.
Run: python rear_axle.py (matplotlib optional for plots).
"""
from pathlib import Path
import csv
import math

OUT = Path(__file__).resolve().parent
PINION, IDLER, RING = 18, 24, 60
DIAMETER_M = 0.070
RATIO = RING/PINION
# Archived R02 ideal linkage / wheel fit samples: displacement, length, camber,
# toe, plunge (all angles and signs follow the original R02 convention).
TRAVEL = [
    (-7.5,49.087,1.368,-0.018,1.073),
    (-5,48.145,0.948,-0.001,0.707),
    (-2.5,47.220,0.493,0.004,0.350),
    (0,46.311771,0,0,0),
    (2.5,45.420,-0.534,-0.010,-0.348),
    (5,44.546,-1.111,-0.023,-0.695),
    (7.5,43.690,-1.739,-0.036,-1.046),
]

def speed(rpm):
    return rpm / RATIO * math.pi * DIAMETER_M * 60/1000

def save(name, header, rows):
    with (OUT/name).open("w", newline="") as f:
        w=csv.writer(f);w.writerow(header);w.writerows(rows)

def main():
    target_rpm = 25/speed(1)
    rpms = sorted(set(range(0,10001,250)) | {target_rpm})
    data = [(round(r,6),round(r/RATIO,6),round(speed(r),6)) for r in rpms]
    save("drivetrain_sweep.csv",("motor_rpm_under_load","wheel_rpm","ideal_speed_kmh"),data)
    save("rear_travel_reference.csv",("wheel_vertical_displacement_mm","damper_eye_length_mm","camber_deg","toe_deg","plunge_change_mm"),TRAVEL)
    print(f"Overall ratio {RATIO:.6f}:1; 25 km/h requires {target_rpm:.2f} motor rpm under load")
    print("Ring/idler and idler/pinion distances:",math.dist((0,49),(42.1,49)),math.dist((42.1,49),(62.8578215,52.7845537)))
    print("Dogbone ball centre span:",math.dist((42,0,49),(85.29,0,35)))
    print("Static damper length:",math.dist((36,-36.5,76),(54,-36.5,33.3294)))
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return
    plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False})
    fig,ax=plt.subplots(figsize=(8,4.6),layout="constrained")
    ax.plot([r[0] for r in data],[r[2] for r in data],color="#127b9b",lw=2.5)
    ax.axhline(25,ls="--",color="#ad6043");ax.axvline(target_rpm,ls="--",color="#ad6043")
    ax.scatter([target_rpm],[25],color="#ad6043")
    ax.annotate("25 km/h at 6316 rpm",(target_rpm,25),xytext=(3500,33),arrowprops={"arrowstyle":"->"})
    ax.set(title="M007 | Ideal speed · Ø70 mm tyre · 3.333:1",xlabel="Motor speed under load (rpm)",ylabel="Ideal straight-line speed (km/h)",xlim=(0,10000),ylim=(0,42))
    ax.grid(alpha=.22);fig.savefig(OUT/"drivetrain_curve.png",dpi=180);plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,4.6),layout="constrained")
    ax.plot([r[0] for r in TRAVEL],[r[1] for r in TRAVEL],"o-",lw=2.5,color="#127b9b")
    ax.set(title="M007 | Historical R02 ideal-linkage sweep",xlabel="Wheel vertical displacement (mm)",ylabel="Damper eye length (mm)")
    ax.grid(alpha=.22);fig.savefig(OUT/"suspension_curve.png",dpi=180);plt.close(fig)

if __name__=="__main__":
    main()
