# Print settings for the 14 parts (29 Dec 2026)

The same for every part, except the handle's infill. All sizes in mm.

| Setting | Value |
|---|---|
| Material | PETG, black. Not PLA: the power adapter, router and Pi get warm |
| Nozzle / layer / first layer | 0.4 / 0.2 / 0.2 |
| Line width | 0.42 |
| Walls | 4 |
| Top / bottom layers | 5 / 4 |
| Infill | 20 % gyroid. **Handle: 35 %** |
| Supports | **none** |
| Brim | none in the check |
| Direction | as the file lies. Don't turn or auto-orient |
| Copies | 1 of each |
| Nozzle / bed temperature | 240 / 75 in the check. Use what your filament's label says |

**Bed:** the handle and the top plate are 280 long. The panel and the Pi box are 254: they fit a 256 bed only without a brim. Everything else fits a 220 bed.

## Weight and time
From OrcaSlicer, with the files in `slicer/`. The times are for its default speeds, so yours will differ.

| # | Part | Infill | Weight | Time |
|---|---|---|---|---|
| 1 | Insert test strip | 20 % | 4 g | 27 min |
| 2 | Adapter carrier | 20 % | 8 g | 48 min |
| 3 | Pi drawer | 20 % | 32 g | 2 h 22 |
| 4 | Pi and UPS shell | 20 % | 201 g | 18 h 06 |
| 5 | Printer dock | 20 % | 193 g | 15 h 41 |
| 6 | PoE splitter mount | 20 % | 41 g | 3 h 09 |
| 7 | Top panel v5 | 20 % | 154 g | 14 h 28 |
| 8 | Display holder | 20 % | 4 g | 26 min |
| 9 | Top plate | 20 % | 202 g | 13 h 50 |
| 10 | Handle | **35 %** | 207 g | 23 h 47 |
| 11 | Echo Dot mount | 20 % | 14 g | 1 h 21 |
| 12 | Plug cover | 20 % | 2 g | 11 min |
| 13 | Router keeper v5 | 20 % | 6 g | 33 min |
| 14 | Switch keeper | 20 % | 7 g | 38 min |
| | **Together** | | **1.08 kg** | **about 96 h** |

## Order of printing
1. The insert test strip. Try an insert before you print the carrier.
2. The small parts of the top panel (8, 12, 13, 14).
3. The big parts.

## Ordering from Robu
- PETG, black, quantity 1 each. Infill 20 %, the handle 35 %.
- Order note: "4 walls (perimeters), 5 top and 4 bottom layers, no supports, print in the orientation of the file."
- Their largest size is listed as 350 x 350 x 350, so the 280 long parts fit.
- Prints and normal goods couldn't share a cart in October: order the prints first, then the screws.

## The files in `slicer/`
They repeat the check. **`printer_320mm_0.4-nozzle.json` is a stand-in printer, not a real one: don't send its G-code to a printer.** To print, choose your own printer in the slicer and type in the values from the first table.

```
cd slicer
/Applications/OrcaSlicer.app/Contents/MacOS/OrcaSlicer --datadir <empty folder> \
  --load-settings "printer_320mm_0.4-nozzle.json;process_0.2_4-walls_20-percent.json" \
  --load-filaments filament_PETG.json --arrange 1 --orient 0 --slice 0 \
  --outputdir <output folder> <part>.stl
```

For the handle, use `process_0.2_4-walls_35-percent.json`.
