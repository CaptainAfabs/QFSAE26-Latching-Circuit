"""R2.1 power-on reset window: corner sweep.
All MOSFET parameters are ASSUMPTIONS (swept), not datasheet values. Check the datasheet of the part bought.
Model: V12 ramps 0->Vs in 10 ms. R14 from V12 to gate, C7 gate to GND, D5 gate->V12 (ignored on power up).
Q5 PMOS square law. Load = both coils (720 ohm each) behind D3 (BAT54A, fixed 0.35 V drop, matches A5).
Window ends when the coil voltage can no longer reach the worst case pickup (9.0 V, A5)."""
import itertools, math

COIL=720.0; VF=0.35; PICKUP=9.0

def q5_drop(vs, vg, vth, K, ncoils=2):
    """Solve reset-node voltage given PMOS; return coil voltage (after D3)."""
    vsg=vs-vg
    if vsg<=vth: return 0.0
    # unknown vc (coil voltage). current i = ncoils*vc/COIL. vsd = vs - vf - vc
    lo,hi=0.0,max(vs-VF,0.0)
    for _ in range(60):
        vc=(lo+hi)/2
        vsd=vs-VF-vc
        i=ncoils*vc/COIL
        ov=vsg-vth
        if vsd<ov: idm=K*(2*ov*vsd-vsd*vsd)
        else: idm=K*ov*ov
        if idm>i: lo=vc
        else: hi=vc
    return (lo+hi)/2

def window(vs,vth,K,R,C,ncoils=2,dt=0.005):
    """time at which coil voltage falls below PICKUP; also time when it first exceeds (start)."""
    t=0.0; vg=0.0
    while t<200:
        vg=vs-(vs-vg)*math.exp(-dt/(R*C))
        vc=q5_drop(vs,vg,vth,K,ncoils)
        if vc<PICKUP and t>0.02: return t
        t+=dt
    return t

if __name__=="__main__":
    import sys
    R=float(sys.argv[1]) if len(sys.argv)>1 else 470e3
    C=float(sys.argv[2]) if len(sys.argv)>2 else 10e-6
    print(f"R14={R/1e3:.0f}k C7={C*1e6:.1f}uF nominal, Cfactor = effective/nominal (bias derating and tolerance)")
    res=[]
    for vs,vth,K,cf in itertools.product([10.0,12.0,14.6],[0.8,1.2,2.0],[0.007,0.014,0.03],[0.4,0.7,1.0,1.2]):
        w=window(vs,vth,K,R,C*cf)
        res.append((w,vs,vth,K,cf))
    res.sort()
    print("worst (shortest) 5:"); [print("  %.2f s  Vs=%.1f Vth=%.1f K=%.3f Cf=%.1f"%x) for x in res[:5]]
    print("best (longest) 3:");  [print("  %.2f s  Vs=%.1f Vth=%.1f K=%.3f Cf=%.1f"%x) for x in res[-3:]]
    # per supply, nominal-ish (Vth 1.2, K .014, Cf 0.7)
    for vs in (10.0,12.0,14.6):
        print("  nominal-ish Vs=%.1f: %.2f s"%(vs,window(vs,1.2,0.014,R,C*0.7)))
