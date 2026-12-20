# QFSAE26 Latching Circuit (IMD / BMS latch)

Latching circuit board for the Queen's FSAE Electric accumulator shutdown circuit. It latches the IMD and BMS fault signals so that a fault holds the shutdown circuit open until the GLV supply is power cycled.

Current revision: **R2.1 with Molex Micro-Fit 3.0 connectors**. Designed in KiCad 10. The earlier R2.0 was designed in Altium and hand assembled.

## What changed in R2.1
- Reset by GLV power cycle only (automatic reset through jumper JP3 and a timer, no extra startup procedure).
- Fault simulation header J4, reachable with the accumulator closed, to simulate IMD and BMS faults for tech inspection.
- All four connectors (J1 to J4) changed from JST to Molex Micro-Fit 3.0.

See `docs/R2.1_Change_Spec.md` for the full list.

## Board summary
- 2 layer FR4, 56 x 46 mm, 1.6 mm, four M3 mounting holes
- 2 relays (CIT J104D, 12 V DPDT), N and P MOSFETs, PTC fuses, TVS, 0603 passives
- 12 SMD parts on the bottom side, so the stencil needs top and bottom paste
- DRC: 0 errors, 0 unconnected items

![Board render](images/Render_MicroFit_with_components.png)

## Repository layout
| Folder | Contents |
|---|---|
| `hardware/kicad_R2.1_MicroFit/` | Current KiCad project, footprint library and simple 3D models |
| `hardware/kicad_R2.1_JST_archive/` | Earlier R2.1 draft with JST connectors, kept for reference |
| `fabrication/R2.1_MicroFit/` | Gerbers, Excellon drill files, the upload ready Gerber zip and the component placement file (CPL) for the current board |
| `fabrication/R2.1_JST_archive/` | Gerbers for the JST draft |
| `fabrication/R2.0/` | Gerbers, BOM, placement file and order notes for the original R2.0 |
| `bom/` | DigiKey order list, JLC and Altium style BOMs, harness connector list |
| `docs/` | Change spec, fabrication notes, review sheet, bench test plan |
| `docs/Assembly_Guide_R2.1.md` | Hand assembly order and first power up |
| `docs/pdf/` | Schematic PDF and board PDF (all fabrication layers) for R2.1 |
| `simulation/` | Latch behaviour and reset window simulation scripts with saved results |
| `images/` | Board renders |

## Ordering
1. Upload `fabrication/R2.1_MicroFit/QFSAE26_Latch_R2.1_MicroFit_Gerbers.zip` to the PCB manufacturer. It contains copper, mask, silkscreen, paste, outline and drill files.
2. Order a top and bottom solder paste stencil.
3. Import `bom/QFSAE27_Latching_B02_DigiKey_List.csv` into a DigiKey list for the parts.

## Known open items
- Peg hole size and position on the Micro-Fit headers follow the KiCad library footprint (1.0 mm pegs). Verify against the Molex drawing or a physical part.
- Bender iso165C-1 HST_2 output polarity needs a bench measurement.
- Reset window versus the BSPD timing note, the R14 value and the GLV supply floor need bench confirmation. See `docs/Bench_Test_Plan_R2.1.md`.
- Rules ruling on EV.8.2.3 b and c (power cycle reset and simulated faults) is still to be confirmed by the team.

## Status
R2.1 Micro-Fit design reviewed and signed off by the electrical lead. The board has been ordered. Assembly and bench testing are still to come, following `docs/Bench_Test_Plan_R2.1.md`.

The placement file lists every SMD part with absolute board coordinates (Y negated, matching the Gerbers). It is a reference for hand assembly with the stencil, and no manufacturer rotation corrections are applied.

## License
MIT. See `LICENSE`.
