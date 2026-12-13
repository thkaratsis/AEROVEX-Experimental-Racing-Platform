"""Nominal right-side double-wishbone sweep; standard library only.
Not a Fusion replay, wheel-travel prediction or interference analysis.
Positive rotation about global +Y gives droop at the right side.
"""
import math, csv
from pathlib import Path
A=(79.89,-1.312,50.0); C=(84.11,1.312,20.0)
PU=(45.,0.,48.); PL=(40.,0.,24.)
U=(18.,.533,56.04); S=(58.92,.533,33.329)
def rotate(p,base,deg):
    t=math.radians(deg); x=p[0]-base[0]; z=p[2]-base[2]
    return (base[0]+x*math.cos(t)+z*math.sin(t),p[1],base[2]-x*math.sin(t)+z*math.cos(t))
def sweep():
    for angle in range(-10,11,2):
        c=rotate(C,PL,angle); lo,hi=-20.,20.
        def f(t): return math.dist(rotate(A,PU,t),c)-math.dist(A,C)
        assert f(lo)*f(hi)<=0
        for _ in range(60):
            mid=(lo+hi)/2
            if f(lo)*f(mid)<=0: hi=mid
            else: lo=mid
        upper=(lo+hi)/2
        yield (angle,upper,c[2]-C[2],math.dist(U,rotate(S,PL,angle)))
if __name__=='__main__':
    with Path(__file__).with_name('suspension_sweep.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['lower_angle_deg','upper_angle_deg','lower_ball_delta_z_mm','shock_eye_distance_mm']);w.writerows([[round(v,5) for v in row] for row in sweep()])
