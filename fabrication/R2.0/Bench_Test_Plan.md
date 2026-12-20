# QFSAE26 IMD/BMS latch R2.0: bench test plan (deliverable H)

Board: QFSAE26_Latch_R2, rev R2.0. Tester: ________  Date: ________  Board S/N: ________

## Equipment
- Bench supply 0–15 V with current limit
- DMM with continuity and Ω ranges
- 12 V test lamp or 12 V panel LED indicator (×2) for the dash outputs
- Momentary push button wired J3.1 → J3.2 (stands in for the reset button)
- Two toggle switches to ground J1.5 and J1.6 (stand in for the Orion open-drain outputs)
- A switch selecting J1.2 between +12 V (IMD OK) and open (IMD fault/unplugged)
- SDC test load: 12 V supply → J2.2 (SDC_IN); J2.1 (SDC_OUT) → 12 V lamp or resistor → 0 V. Use an electronic load for test 13.
- For section 2: the real Bender iso165C-1, a 2.2 kΩ resistor, and an insulation-fault test resistor (e.g. 100 kΩ, HV-rated, from HV- to chassis on the HV test rig only; HV-qualified person present).

Pin reference: J1 = 1 IMD_WARN, 2 IMD_ERR (HST_2), 3 GND, 4 GND, 5 BMS_DCE, 6 BMS_MPE. J2 = 1 SDC_OUT, 2 SDC_IN, 5 LV_12V, 6 GND. J3 = 1 RST_FEED, 2 RESET, 3 DASH_IMD, 4 DASH_AMS, 5 GND.

## 1. Unpowered checks (before first power)

| # | Check | Expected | Result |
|---|---|---|---|
| 1.1 | Visual: solder bridges on the SOT-23s and 0603s; LED and diode orientation; relay pin 1 (square) at the coil end | No defects | |
| 1.2 | Relay coils: U1 pin 1 ↔ pin 8, U2 pin 1 ↔ pin 8 (measure before fitting if you can) | 720 Ω ±10 % (A3) | |
| 1.3 | J2.5 (LV_12V) ↔ J2.6 (GND), both polarities | No short (> 1 kΩ; the TVS conducts on one polarity in diode mode) | |
| 1.4 | J2.2 (SDC_IN) ↔ J2.1 (SDC_OUT) | **Open (normally open)** | |
| 1.5 | SDC to GND and to LV_12V | Open | |
| 1.6 | JP1, JP2 | Not fitted (unless the harness uses only one Orion output) | |

## 2. IMD polarity check, assumption A1 (do this before ordering)
On the real iso165C-1, powered from 12 V, with the HV test rig connected:

| # | Condition | Measure HST_2 (conn 1 pin 3) to chassis, with 2.2 kΩ load | Expected (A1) | Result |
|---|---|---|---|---|
| 2.1 | Power-up, during self-test (first ~10 s) | Record the voltage over time | 0 V until the first measurement | |
| 2.2 | Insulation good | | **≈ 11–12 V = OK** | |
| 2.3 | Insulation fault (test resistor applied) | | **0 V = error** | |
| 2.4 | IMD unpowered | | 0 V | |

If 2.2 reads 0 V and 2.3 reads 12 V, A1 is wrong. **Stop and redesign the IMD channel** (an inverter stage plus a power-good input) before ordering or fitting.

## 3. Power-up (bench supply 12.0 V, current limit 100 mA, J1 and J3 connected to the test switches/lamps)
Initial input states: J1.2 = +12 V (IMD OK), J1.5 and J1.6 grounded (BMS OK).

| # | Step | Expected | Result |
|---|---|---|---|
| 3.1 | Apply 12 V | Supply current < 30 mA (more if the dash lamps draw it). LED1 (green) on. LED2 and LED3 (red) on, dash lamps on: both latches are open. | |
| 3.2 | SDC_IN ↔ SDC_OUT | **Open**: power-up never closes the latch | |

## 4. Functional tests (each row follows on from the previous one; these mirror the simulation cases)

| # | Action | SDC (J2.2–J2.1) | IMD lamp | AMS lamp | Result |
|---|---|---|---|---|---|
| 4.1 | Press RESET (all inputs OK) | **Closed** | off | off | |
| 4.2 | Release RESET | Stays closed (seal-in) | off | off | |
| 4.3 | J1.2 → open (IMD fault) | **Opens** | ON | off | |
| 4.4 | J1.2 → +12 V again | **Stays open** (no auto-reclose) | ON | off | |
| 4.5 | Press and release RESET | Closed | off | off | |
| 4.6 | Unground J1.5 (Orion DCE floats = fault, BMS off, or broken wire) | **Opens** | off | ON | |
| 4.7 | Reground J1.5 | Stays open | off | ON | |
| 4.8 | Unground J1.6, then hold RESET | **Stays open** while MPE floats, even with RESET held | off | ON | |
| 4.9 | Reground J1.6 while still holding RESET, then release | Closes and holds (the manual action is still present) | off | off | |
| 4.10 | Unground both J1.5 and J1.6 (whole BMS off), press RESET | Stays open | off | ON | |
| 4.11 | Reground both, press RESET | Closed | off | off | |
| 4.12 | Unplug J1 completely | **Opens**: IMD reads fault through its 2.2 k, BMS inputs float | ON | ON | |
| 4.13 | Plug J1 back, press RESET | Closed | off | off | |
| 4.14 | Cross-channel: IMD fault and clear (4.3–4.4) while the BMS latch stays sealed; don't press RESET | IMD latch stays open; the BMS latch's seal-in doesn't close it (D3 isolation) | ON | off | |
| 4.15 | Switch the 12 V supply off for 1 s, then on (all inputs OK) | **Open after power returns**; RESET needed | ON | ON | |

## 5. Margin and robustness

| # | Test | Expected | Result |
|---|---|---|---|
| 5.1 | Supply 10.0 V: repeat 4.15 → RESET | Latch closes on RESET (simulated 9.46 V at the coil) | |
| 5.2 | Supply 9.0 V: press RESET | May fail to close, and that's acceptable (it fails safe, staying open). Record the lowest voltage that closes it. | |
| 5.3 | Supply 14.6 V (charged LiFePO4): repeat 4.1–4.3 | Normal operation; TVS cold | |
| 5.4 | With the latch closed, pass 1.5 A through the SDC (electronic load) for 10 min | Total J2.2–J2.1 drop < 0.15 V; relays and tracks only warm | |
| 5.5 | Short J3.3 (DASH_IMD) to GND while the IMD latch is open | F2 trips (lamp output collapses); the rest of the board keeps working. Remove the short and the output recovers within ~1 min. Same for J3.4 / F3. | |
| 5.6 | Short J3.1 (RST_FEED) to GND | F1 trips; the board keeps running; recovers when the short is removed | |
| 5.7 | Reverse polarity: supply limited to 200 mA, connect reversed for 2 s | Current hits the limit (the TVS conducts); no damage; the board works normally afterwards. (In the car, the upstream GLV fuse is what protects this.) | |
| 5.8 | Glitch immunity: toggle J1.2 open for a single short tap (~0.5 ms if you can generate it) | Latch stays closed (1 ms RC filter plus relay release time) | |

## 6. In-car / integration checks (before tech inspection)

| # | Check | Expected | Result |
|---|---|---|---|
| 6.1 | The Orion profile: DCE and MPE ON when healthy; a cell over-voltage or temperature fault turns them off | The BMS latch opens on a simulated BMS fault (Orion utility) | |
| 6.2 | Real IMD with an insulation-fault resistor on the HV rig | The IMD latch opens within the IMD's response time; the IMD dash lamp lights | |
| 6.3 | Reset button location | Not reachable by the seated, belted driver; per the EV rules wording | |
| 6.4 | Dash lamps | Red, labelled "IMD" and "AMS", visible in sunlight, lit until reset | |
| 6.5 | With LV on and no reset, the SDC is open and the AIRs can't close | TS can't be activated until RESET | |
| 6.6 | Board placement, if inside the TS enclosure | EV.6.5.5 spacing or barrier met; EV.6.5.4 cleared | |

## Sign-off
All rows pass: ☐  Failures and actions: ______________________________________

Tested by: ____________  Reviewed by: ____________  Date: ________
