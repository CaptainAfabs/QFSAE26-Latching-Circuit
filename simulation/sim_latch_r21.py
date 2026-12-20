"""R2.1 behavioural simulation (time stepped, 5 ms).
Assumptions (all flagged in the spec): relay drops out below 4 V, pickup 9.0 V (A5), BAT54A 0.35 V,
Q5/Q6/Q7 BSS84 class P-FET with Vth 1.2 V and K 0.014 (assumed), C7 10 uF at 70 % effective, R14 2.2 M.
IMD HST_2 assumed 0 V until imd_ready seconds after power up, then 12 V if insulation OK (A1)."""
import math
from sim_window import q5_drop

R14=2.2e6; C7=10e-6*0.7; VTH=1.2; K=0.014; PICK=9.0; DROP=4.0; DT=0.005

class Board:
    def __init__(s):
        s.t=0.0; s.vg=0.0; s.c1=False; s.c2=False; s.v12=0.0
    def step(s, v12, imd_ok, dce_ok, mpe_ok, sim_imd, sim_bms):
        dt=DT; s.v12=v12
        powered=v12>DROP
        en1=powered and imd_ok and not sim_imd
        en2=powered and dce_ok and mpe_ok and not sim_bms
        if not powered: s.c1=s.c2=False
        # gate node: D5 discharges C7 if rail falls below gate - 0.6
        if v12 < s.vg-0.6: s.vg=max(v12+0.6, 0.0) if v12>0 else 0.6
        # accelerator: both relays closed -> Q6 and Q7 conduct (K_NC low) -> gate pulled to rail fast
        if s.c1 and s.c2 and powered: s.vg=v12
        else: s.vg=v12-(v12-s.vg)*math.exp(-dt/(R14*C7))
        # reset node: Q5 on while gate low
        n=(1 if (en1 and not s.c1) else 0)+(1 if (en2 and not s.c2) else 0)
        vc=q5_drop(v12,s.vg,VTH,K,max(n,1)) if powered else 0.0
        reset_ok = vc>=PICK
        if en1 and not s.c1 and reset_ok: s.c1=True
        if en2 and not s.c2 and reset_ok: s.c2=True
        if not en1: s.c1=False
        if not en2: s.c2=False
        s.t+=dt
        return s.c1,s.c2, reset_ok

def run(events, tmax, imd_ready=3.0, v=12.0):
    """events: list of (t, key, value) key in power,imd_fault,dce,mpe,sim_imd,sim_bms. power cycles reset the IMD ready timer."""
    b=Board(); st=dict(power=False,imd_fault=False,dce=True,mpe=True,sim_imd=False,sim_bms=False)
    ev=sorted(events); i=0; t_on=None; log=[]; prev=None
    while b.t<tmax:
        while i<len(ev) and ev[i][0]<=b.t+1e-9:
            _,k,val=ev[i]; st[k]=val; i+=1
            if k=='power':
                t_on=b.t if val else None
        pw=st['power']
        vr=0.0 if not pw else min(v, v*(b.t-t_on)/0.01) if t_on is not None and b.t-t_on<0.01 else (v if pw else 0.0)
        imd_ok = pw and (b.t-t_on)>=imd_ready and not st['imd_fault']
        c1,c2,_=b.step(vr,imd_ok,st['dce'],st['mpe'],st['sim_imd'],st['sim_bms'])
        state=(c1,c2)
        if state!=prev:
            log.append((round(b.t,2),'IMD relay '+('CLOSED' if c1 else 'open')+', BMS relay '+('CLOSED' if c2 else 'open')+'  SDC '+('CLOSED' if c1 and c2 else 'OPEN')))
            prev=state
    return log

def show(title, events, tmax, **kw):
    print("\n"+title)
    for t,m in run(events,tmax,**kw): print(f"   t={t:6.2f}s  {m}")

if __name__=="__main__":
    P=[(0,'power',True)]
    show("S1 normal start, all healthy, IMD ready at 3 s", P, 20)
    show("S2 fault after start (IMD fault t=20..25 s), then power cycle at 40 s",
         P+[(20,'imd_fault',True),(25,'imd_fault',False),(40,'power',False),(41,'power',True)], 70)
    show("S3 IMD takes 12 s to be ready (window timeout ~8 s or longer)", P, 60, imd_ready=12.0)
    show("S4 IMD not ready until 40 s, so the window expires first and the IMD latch stays open until the next power cycle", P+[(80,'power',False),(81,'power',True)], 100, imd_ready=40.0)
    show("S5 SIM_IMD grounded at t=15 s, released at 18 s, power cycle at 30 s", P+[(15,'sim_imd',True),(18,'sim_imd',False),(30,'power',False),(31,'power',True)], 60)
    show("S6 SIM_BMS grounded at t=15 s, released at 18 s, power cycle at 30 s", P+[(15,'sim_bms',True),(18,'sim_bms',False),(30,'power',False),(31,'power',True)], 60)
    show("S7 SIM_BMS held during power up, released at 5 s (inside window)", [(0,'sim_bms',True)]+P+[(5,'sim_bms',False)], 40)
    show("S8 SIM_BMS held during power up, released at 60 s (after window)", [(0,'sim_bms',True)]+P+[(60,'sim_bms',False)], 100)
    show("S9 Orion DCE floats at t=15 s (BMS fault), regrounded at 18 s", P+[(15,'dce',False),(18,'dce',True)], 40)
    show("S10 fast power cycle: off 0.2 s then on, at t=20 s", P+[(20,'power',False),(20.2,'power',True)], 40)
    show("S11 supply 10.0 V start (GLV minimum)", P, 20, v=10.0)
    show("S12 supply 14.6 V start", P, 20, v=14.6)
    print("\nSIM pin margins (2N7002 Vgs(th) min assumed 1.0 V, check datasheet)")
    for rs in (100,220,470,1000):
        vg_imd=11.5*(rs*100e3/(rs+100e3))/(10e3+(rs*100e3/(rs+100e3)))
        vg_bms=12.0*rs/(100e3+rs)
        print(f"   R_sim={rs:5d} ohm  Q1 gate={vg_imd:.2f} V   Q4 gate={vg_bms:.3f} V")
