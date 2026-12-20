# QFSAE26 IMD/BMS latch R2.1: bench test plan (draft, from the R2.0 plan)

Board: QFSAE26_Latch_R2, rev R2.1. Tester: ________  Date: ________  Board S/N: ________
Configuration under test: JP3 FITTED (car build: reset by GLV power cycle only). Section 7 covers JP3 open.
Rows marked NEW or CHANGED differ from the R2.0 plan. Expected values that come from simulation are labelled (sim) and rest on assumptions A8 to A13 in R2.1_Change_Spec.md.

## Equipment
- Bench supply 0 to 15 V with current limit
- DMM with continuity and ohm ranges, and an oscilloscope (needed for the timeout test 5.9)
- Two 12 V panel LED indicators or test lamps for the dash outputs
- Two toggle switches to ground J1.5 and J1.6 (stand in for the Orion open drain outputs)
- A switch selecting J1.2 between +12 V (IMD OK) and open (IMD fault or unplugged)
- NEW: two momentary switches to ground on J4.1 and J4.2 (the fault test inputs)
- SDC test load: 12 V supply to J2.2 (SDC_IN), J2.1 (SDC_OUT) to a 12 V lamp or resistor to 0 V. Electronic load for test 5.4.
- A way to cut the GLV supply for a set time (a switch, or a supply with an output enable). "Power cycle" below means off for at least 1 s, then on.
- For section 2: the real Bender iso165C-1, a 2.2 kohm resistor, and an insulation fault test resistor on the HV test rig only (HV qualified person present).

Connectors are Molex Micro-Fit 3.0. Pin numbers below are the board pin numbers, which match the Micro-Fit circuit numbers (rows: 1 to 3 on one row, 4 to 6 on the other). J4 is a 4 pin part with pin 4 unused. Pin reference: J1 = 1 IMD_WARN, 2 IMD_ERR (HST_2), 3 GND, 4 GND, 5 BMS_DCE, 6 BMS_MPE. J2 = 1 SDC_OUT, 2 SDC_IN, 5 LV_12V, 6 GND. J3 = 1 RST_FEED, 2 RESET, 3 DASH_IMD, 4 DASH_BMS (AMS lamp), 5 GND. NEW: J4 = 1 SIM_IMD, 2 SIM_BMS, 3 GND. TP1 = PWR_RST_G (timer gate).

## 1. Unpowered checks (before first power)

| # | Check | Expected | Result |
|---|---|---|---|
| 1.1 | Visual: solder bridges on the SOT 23s and 0603s; LED, diode and C7 orientation; relay pin 1 (square) at the coil end | No defects | |
| 1.2 | Relay coils: U1 pin 1 to pin 8, U2 pin 1 to pin 8 (measure before fitting if you can) | 720 ohm plus or minus 10 percent (A3) | |
| 1.3 | J2.5 (LV_12V) to J2.6 (GND), both polarities | No short (over 1 kohm; the TVS conducts on one polarity in diode mode) | |
| 1.4 | J2.2 (SDC_IN) to J2.1 (SDC_OUT) | Open (normally open) | |
| 1.5 | SDC to GND and to LV_12V | Open | |
| 1.6 | JP1, JP2 | Not fitted (unless the harness uses only one Orion output) | |
| 1.7 NEW | JP3 | Fitted (0R) | |
| 1.8 NEW | J4.1 and J4.2 to GND | Open circuit (no short) | |
| 1.9 NEW | TP1 to GND, then TP1 to LV_12V | TP1 to LV_12V about 2.2 Mohm (R14); TP1 to GND not a short (C7 may read charging). Do not trust a low reading, check C7 and D5 orientation. | |

## 2. IMD polarity and readiness, assumption A1 (do this before ordering)
On the real iso165C-1, powered from 12 V, with the HV test rig connected:

| # | Condition | Measure HST_2 (conn 1 pin 3) to chassis, with the 100 ohm series and 2.2 kohm load as in the Bender manual | Expected (A1) | Result |
|---|---|---|---|---|
| 2.1 CHANGED | Power up. There is no automatic self test at boot (manual section 3.4). A self test only runs on a CAN command and adds about 10 s to response times. | Record the voltage against time for the first 30 s. Write down the time T_imd at which HST_2 first reads about 11 to 12 V. | 0 V until the first measurement (manual: 3 s or less after power on) | T_imd = ____ s |
| 2.2 | Insulation good | | about 11 to 12 V = OK | |
| 2.3 | Insulation fault (test resistor applied) | | 0 V = error | |
| 2.4 | IMD unpowered | | 0 V | |
| 2.5 NEW | Orion ready time | With the BMS powered, record the time from GLV on until DCE and MPE read grounded (healthy). | | T_bms = ____ s |

If 2.2 reads 0 V and 2.3 reads 12 V, A1 is wrong. Stop and redesign the IMD channel before ordering or fitting.
The window timeout (test 5.9) must be greater than 2 x T_imd + T_bms. If it is not, increase C7 or R14.

## 3. Power up (bench supply 12.0 V, current limit 100 mA, J1, J3 and J4 connected to the test switches and lamps)
Initial input states: J1.2 = +12 V (IMD OK), J1.5 and J1.6 grounded (BMS OK), J4.1 and J4.2 open.

| # | Step | Expected | Result |
|---|---|---|---|
| 3.1 CHANGED | Apply 12 V. Watch the dash lamps and SDC. | Both lamps are on at the instant of power up, then both relays close by themselves within about 1 s (the bench switches have no IMD delay), both lamps go off, SDC closes. Record the supply current: about 35 mA for the two coils (2 x 720 ohm at 12 V) plus the on board LEDs and any lamps. Probe K1_NC and K2_NC: about 0 V once closed (A12). | |
| 3.2 | Before power, confirm SDC_IN to SDC_OUT | Open: an unpowered board never closes the SDC | |
| 3.3 NEW | Scope TP1 at power up | Starts near 0 V and rises to the rail within milliseconds of both relays closing (the accelerator ends the window). | |
| 3.4 NEW | Power cycle with J1.2 open (IMD fault present at power up) | BMS relay closes, IMD relay stays open, IMD lamp ON, SDC open. TP1 keeps rising slowly (timer only). | |
| 3.5 NEW | Wait until TP1 is near the rail, then switch J1.2 to +12 V | IMD relay stays open (window expired). Power cycle: both close. | |

## 4. Functional tests (each row follows on from the previous one)

| # | Action | SDC (J2.2 to J2.1) | IMD lamp | AMS lamp | Result |
|---|---|---|---|---|---|
| 4.1 CHANGED | Power up, all inputs OK | Closes automatically | off | off | |
| 4.2 | J1.2 to open (IMD fault) | Opens | ON | off | |
| 4.3 | J1.2 to +12 V again | Stays open (no auto reclose) | ON | off | |
| 4.4 CHANGED | Power cycle | Closes automatically | off | off | |
| 4.5 | Unground J1.5 (Orion DCE floats = fault, BMS off, or broken wire) | Opens | off | ON | |
| 4.6 | Reground J1.5 | Stays open | off | ON | |
| 4.7 | Unground J1.6 (MPE), then reground | Stays open throughout | off | ON | |
| 4.8 CHANGED | Power cycle with J1.5 floating, wait until TP1 is near the rail, then reground J1.5 | BMS relay stays open (window expired). SDC open. | off | ON | |
| 4.9 CHANGED | Power cycle, reground J1.5 | Both close | off | off | |
| 4.10 NEW | Power cycle with J1.5 floating, reground J1.5 within about 2 s (inside the window) | BMS relay closes (a fault that clears during startup does not latch). Record this as expected behaviour. | off | off | |
| 4.11 | Unground both J1.5 and J1.6 (whole BMS off) | Opens | off | ON | |
| 4.12 CHANGED | Reground both, power cycle | Closes automatically | off | off | |
| 4.13 | Unplug J1 completely | Opens: IMD reads fault through R1, BMS inputs float | ON | ON | |
| 4.14 CHANGED | Plug J1 back | Stays open. Power cycle: closes. | off | off | |
| 4.15 | Cross channel: IMD fault and clear (4.2 and 4.3) while the BMS latch stays sealed | IMD latch stays open; the BMS seal in does not close it (D3 isolation) | ON | off | |
| 4.16 CHANGED | Switch the supply off for 1 s, then on (all inputs OK) | Open while off. Closes automatically about as soon as power returns. | | | |
| 4.17 NEW | Switch the supply off for 0.2 s, then on | Recloses automatically. (If it does not, D5 or C7 discharge is not working.) | | | |
| 4.18 NEW | Informational: dip the supply 12 V to 7 V for 0.5 s and back | Record whether the relays drop and whether the latch recloses afterwards | | | |

## 4B. Fault test inputs (J4), NEW
Start from: powered, both relays closed.

| # | Action | SDC | IMD lamp | AMS lamp | Result |
|---|---|---|---|---|---|
| 4B.1 | Ground J4.1 (SIM_IMD) | Opens | ON | off | |
| 4B.1a | Release J4.1 | Stays open (latching demonstration) | ON | off | |
| 4B.1b | Power cycle | Closes | off | off | |
| 4B.2 | Ground J4.2 (SIM_BMS) | Opens | off | ON | |
| 4B.2a | Release J4.2 | Stays open | off | ON | |
| 4B.2b | Power cycle | Closes | off | off | |
| 4B.3 | Ground J4.1 and J4.2 together | Opens | ON | ON | |
| 4B.4 | Hold J4.2 grounded through power up, release after about 2 s | BMS relay closes at release (inside the window) | off | off | |
| 4B.5 | Hold J4.2 grounded through power up, release after the window has expired (TP1 near the rail) | Stays open until the next power cycle | off | ON | |
| 4B.6 | Leave J4.1 and J4.2 open circuit, or connect a long wire to each with the far end open | No effect on normal operation | | | |
| 4B.7 | With J4.1 grounded, measure IMD_G (Q1 gate); with J4.2 grounded, measure K2_GATE (Q4 gate) | IMD_G about 0.11 V, K2_GATE about 0.01 V (sim). Both must be well under the MOSFET threshold. | | | |
| 4B.8 | Repeat 4B.1 and 4B.2 with the real harness length to the LV Deutsch and the test box, with the car GLV systems running | Same results. Record any false trips. | | | |

## 5. Margin and robustness

| # | Test | Expected | Result |
|---|---|---|---|
| 5.1 CHANGED | Supply 10.0 V: power cycle | Latches close automatically. Measure the voltage across a coil during closing: about 9.4 to 9.6 V (sim) against 9.0 V worst case pickup. | |
| 5.2 | Supply 9.0 V: power cycle | May fail to close, and that is acceptable (it fails safe, staying open). Record the lowest voltage that closes it. | |
| 5.3 | Supply 14.6 V: repeat 4.1 to 4.4 | Normal operation; TVS cold | |
| 5.4 | With the latch closed, pass 1.5 A through the SDC (electronic load) for 10 min | Total J2.2 to J2.1 drop under 0.15 V; relays and tracks only warm | |
| 5.5 | Short J3.3 (DASH_IMD) to GND while the IMD latch is open | F2 trips (lamp output collapses); the rest of the board keeps working. Remove the short and the output recovers within about 1 min. Same for J3.4 and F3. | |
| 5.6 | Short J3.1 (RST_FEED) to GND | F1 trips; the board keeps running (the automatic reset does not use F1); recovers when the short is removed | |
| 5.7 | Reverse polarity: supply limited to 200 mA, connect reversed for 2 s | Current hits the limit (the TVS conducts); no damage; the board works normally afterwards. Check Q5, Q6, Q7 and C7 afterwards. (In the car the upstream GLV fuse is what protects this.) | |
| 5.8 | Glitch immunity: toggle J1.2 open for a single short tap (about 0.5 ms if you can generate it) | Latch stays closed (1 ms RC filter plus relay release time) | |
| 5.9 NEW | Timeout: ground J4.2 at power up, scope TP1, release at increasing times. Find the latest release time at which the BMS relay still closes. Repeat at 10 V, 12 V and 14.6 V. | Between about 8 s and 47 s (sim, with large uncertainty). Must exceed 2 x T_imd + T_bms from tests 2.1 and 2.5. | T_win = ____ s |
| 5.10 NEW | Failure check (non destructive): temporarily jumper TP1 to GND (simulates C7 shorted), power cycle, then ground and release J4.2 | The BMS relay recloses when J4.2 is released: latching is defeated. This proves the latching test in section 4B catches this failure. Remove the jumper. | |

## 6. In car and integration checks (before tech inspection)

| # | Check | Expected | Result |
|---|---|---|---|
| 6.1 | The Orion profile: DCE and MPE ON when healthy; a cell over voltage or temperature fault turns them off | The BMS latch opens on a simulated BMS fault (Orion utility) | |
| 6.2 | Real IMD with an insulation fault resistor on the HV rig | The IMD latch opens within the IMD's response time; the IMD dash lamp lights; it stays open after the fault is removed | |
| 6.3 CHANGED | Reset method | GLV power cycle only. No button on the car. Rules question (EV.8.2.3 b and c: is a GLV power cycle by a person at the car a manual reset?) answered by the judge or rules FAQ: ________ | |
| 6.4 CHANGED | Dash lamps | Red, labelled IMD and AMS, visible in sunlight, lit at startup until the latch closes, lit while a latch is open | |
| 6.5 CHANGED | With LV on and everything healthy | The SDC closes automatically about T_imd after power up. Confirm the team's startup procedure accounts for this (tractive system can be enabled only after the SDC closes). | |
| 6.6 | Board placement, if inside the TS enclosure | EV.6.5.5 spacing or barrier met; EV.6.5.4 cleared | |
| 6.7 NEW | EV Active fault demonstration, using J4 (or the method the judge specifies) | Trip IMD and BMS faults, show latch stays open after release, show a power cycle recloses. Record the judge's guidance: ________ | |
| 6.8 NEW | J4 wiring to the LV Deutsch connector or a test connector reachable with the accumulator assembled and, if required, closed | Pin assignment documented. A wire to ground opens the SDC; open circuit has no effect. | |

## 7. JP3 open (manual reset, R2.0 behaviour)
Open JP3 and wire a momentary button from J3.1 to J3.2. Repeat the R2.0 bench plan sections 3 and 4 and confirm they pass unchanged (power up with all OK stays open until RESET; a held RESET cannot close a relay against a fault; no auto reclose after a fault clears). The parts Q5, Q6 and Q7 must have no effect in this mode.

## Sign off
All rows pass: ☐  Failures and actions: ______________________________________

Tested by: ____________  Reviewed by: ____________  Date: ________
