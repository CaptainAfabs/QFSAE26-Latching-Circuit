# R2.1 assembly guide (hand assembly with stencil)

Reference files: `fabrication/R2.1_MicroFit/CPL_QFSAE26_Latch_R2.1_MicroFit.csv` (SMD positions), `docs/pdf/QFSAE26_Latch_R2.1_Board.pdf` (layers), `bom/` (parts).

## Before you start
1. Check the parts against the DigiKey list. Check the Micro-Fit peg holes by test fitting one header on a bare board before soldering anything else.
2. Confirm the stencil is top and bottom. The board has 35 SMD parts on top and 12 on the bottom.

## SMD parts
Top (35): C1 to C6, D1 to D4, F1 to F3, JP1, JP2, LED1 to LED3, Q1 to Q4, R1 to R13.
Bottom (12): C7, D5, JP3, Q5, Q6, Q7, R14 to R18, TP1.

Order of work:
1. Paste and populate the bottom side first. Reflow. Bottom parts are all light, so they stay on when the board is flipped.
2. Paste and populate the top side. Reflow.
3. Inspect for bridges, tombstones and reversed diodes and LEDs. Check polarity of D1 to D5, the LEDs and the transistors against the board PDF.

## Through hole parts (hand soldered, not in the placement file)
1. Relays.
2. Micro-Fit headers J1 to J4 (J4 is the 4 pin part). Crimp the harness terminals after the board is tested.

## First power up
1. Check for shorts across GLV and ground with a meter before applying power.
2. Power from a current limited bench supply.
3. Follow `docs/Bench_Test_Plan_R2.1.md`, including the open items on HST_2 polarity, reset window, R14 and the GLV floor.
