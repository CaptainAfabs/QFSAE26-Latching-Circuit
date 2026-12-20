# QFSAE26 IMD/BMS latch R2.0: JLCPCB order notes

**Do not order until every "before ordering" item at the bottom is ticked.** Assumption A1 (IMD HST_2 polarity) still needs a bench check.

## What to upload
`QFSAE26_Latch_R2_R2.0_Gerbers.zip`, from `Documents\QFSAE26_Latch_R2_Altium\Fab_R2.0\`. The zip holds 10 Gerbers and 1 drill file, exported by Altium with Protel extensions:

| File | Layer |
|---|---|
| .GTL / .GBL | Top / bottom copper |
| .GTO / .GBO | Top / bottom silkscreen (the bottom side carries the title and every connector-pin legend) |
| .GTS / .GBS | Top / bottom solder mask |
| .GTP / .GBP | Top / bottom paste (top only has pads) |
| .GM | Board outline (Altium board profile) |
| .GM1 | Mechanical 1 / dimension: the same 56 × 46 mm outline |
| .TXT | Excellon drill, metric 4:4, plated and non-plated sections |

After the upload, JLC's Gerber viewer should show a 56.0 × 46.0 mm 2-layer board, 4 corner holes, and a blue (bottom) GND pour notched around the holes.

## Order options

| Option | Choose | Why |
|---|---|---|
| Base material | FR-4 (TG135 is fine) | 12 V GLV, low heat |
| Layers | 2 | |
| Dimensions | 56 × 46 mm (auto-detected) | |
| Quantity | 5 (JLC minimum) | You need about 3. The spares are useful for bench-testing A1 and destructive tests. |
| Product type | Industrial/Consumer electronics | |
| Thickness | 1.6 mm | Matches the relay and JST pin lengths |
| Surface finish | HASL lead-free | No fine pitch; good for hand soldering. ENIG also works. |
| Outer copper | 1 oz | SDC tracks are 0.5 mm, more than enough for the ≤ 1.5 A SDC |
| Via covering | **Tented** | Lets the silkscreen legends cross vias, and stops solder wicking |
| Min via hole / diameter | 0.3 / 0.6 mm (default, no extra cost) | All vias are exactly 0.3 / 0.6 |
| Board outline tolerance | ±0.2 mm (default) | |
| Mask / silk colour | Any (green + white is cheapest and quickest) | |
| Mark on PCB / order number | "Specify a location" or "Remove" | Otherwise JLC may print the number over the legends. The free area on the bottom left (under the relays) works. |
| Remove electrical test? | No: keep flying-probe e-test | |
| Gold fingers, castellations, impedance control, edge plating | No | |
| PCB assembly | **No** (you're hand-assembling in-house) | |
| SMT stencil | Optional, top side only, frameless | Makes the 0603 / SOT-23 paste easy if you reflow or hot-air. Skip it if you hand-solder with a fine tip. |

## Design capability check (all at or within JLC standard 2-layer limits)

| Feature | This board | JLC standard minimum |
|---|---|---|
| Track width | 0.25 mm signal / 0.4 mm power / 0.5 mm SDC | 0.127 mm |
| Track/pad spacing | 0.3 mm (0.5 mm for the SDC and relay contacts) | 0.127 mm |
| Via | 0.3 mm hole / 0.6 mm pad (0.15 mm annular ring) | 0.3 / 0.5 mm, 0.13 mm ring |
| PTH holes | 0.95 mm (JST XH, 1.7 mm pads), 1.0 mm (relay, 1.8 mm pads) | 0.2 mm |
| NPTH | 4 × 3.2 mm (M3) | 0.5 mm |
| Copper to edge | ≥ 0.5 mm | 0.3 mm |
| Silkscreen | 1.0 mm text, 0.16 mm stroke | 1.0 mm height, 0.153 mm stroke |

Note: the NPTH mounting holes carry a 3.2 mm copper pad the same size as the hole, which the drill removes. If JLC's engineer asks, the answer is "non-plated, no copper needed". The GND pour already keeps 3.2 mm clear of each hole, for the M3 screw head.

## For the in-house assembly
- `BOM_JLC_QFSAE26_Latch_R2.csv`: 16 lines with MPNs (JP1/JP2 are DNP and H1–H4 are holes, so neither is listed). The `LCSC Part #` column is blank. Fill it in only if you later order JLC assembly or buy from LCSC.
- `CPL_JLC_QFSAE26_Latch_R2.csv`: positions for the 33 SMD parts, in case you ever use JLC assembly. Not needed for hand assembly.
- Order of assembly: SOT-23 and SOD-123 → 0603 R/C/LED → 1206 PTCs → SMA TVS → JST headers → relays (last; check pin 1, the square pad, at the coil end).
- **Before soldering each relay:** measure about 720 Ω between pins 1 and 8 (assumption A3).
- LED polarity: pad 1 (the square end in the Altium footprint) is the cathode. Check the green marking on the Lite-On parts.
- Buy 2–3 spare relays and all passives in tens. Mouser/Digi-Key carry every MPN on the BOM.
- PTC part MF-NSMF020-2: check the datasheet confirms Vmax ≥ 24 V before buying, or substitute any 1206 0.2 A-hold PTC rated ≥ 24 V.

## Before ordering (sign-off)
- [ ] A1: iso165C-1 HST_2 measured high (~12 V) with insulation OK and 0 V on fault (Bench test plan, section 2). **If it's the other way round, stop: the IMD channel has to change.**
- [ ] A2: Orion profile has Discharge Enable (pin 7) and Multi-Purpose Enable (pin 26) ON = healthy, and the harness has those pins on J1.5 / J1.6.
- [ ] A4/A7: dash indicator part chosen; reset-button location agreed against the rules text.
- [ ] A5/A6: GLV battery minimum voltage and SDC current confirmed (≤ 1.5 A).
- [ ] EV.6.5.4: placement inside the battery container cleared with the team / rules FAQ.
- [ ] Gerber viewer at JLC checked (outline, holes, both silk layers readable, bottom text mirrored correctly).
- [ ] Signed off by: ______________________  Date: __________
