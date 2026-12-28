# Pi box v4: a shell with a pull-out drawer (U4-5, 28 Dec 2026)

Replaces the Pi box and its lid in `9_RACK_STACK_SCREEN_12DEC`. The Pi and the Waveshare adapter (F) sit on a drawer that slides out at the back. Checked on the 3D models and in the slicer. **Not test-printed.** All sizes in mm.

![Shell](PREVIEW_pi-ups-shell_v4.png)
![Drawer and carrier](PREVIEW_drawer-and-carrier_v4.png)

## Print
PETG, 0.2 layers, 4 walls, 5 top and bottom layers, 20 % infill, **no supports**. The files already stand the right way up.

| File | Size | Weight |
|---|---|---|
| `Insert-Test-Strip_M2.5` (print first) | 52 x 10 x 8 | 4 g |
| `U04-05_Adapter-Carrier_v4` | 53.5 x 66.4 x 8.8 | 8 g |
| `U04-05_Pi-Drawer_v4` | 128 x 109.7 x 8.5 | 32 g |
| `U04-05_Pi-UPS-Shell_v4` | 254 x 88.1 x 117 | 201 g |

## Screws and inserts
| For | Need |
|---|---|
| Carrier | 8 inserts M2.5 x 4 (3.5 wide), 4 x M2.5 x 6 pan head, 4 x M2.5 x 8 countersunk |
| Test strip | 5 inserts M2.5 x 4 |
| Pi | the same 4 countersunk screws as before |
| Shell | the same rack screws as before |

Test strip holes: one notch is 3.1, then 3.2, 3.3, 3.4, and five notches is 3.5. The carrier uses 3.3. If another one grips better, change `INS_D` in `source/rack_parts_v4.py`.

## Assembly
1. Melt 8 inserts into the carrier from above. Screw the adapter on with the 4 pan heads.
2. Push the adapter's plugs fully into the Pi, then set both on the drawer.
3. From below: 4 screws into the Pi, then 4 x M2.5 x 8 through the slots into the carrier.
4. Slide the drawer into the shell from the back until both sides click. To take it out, squeeze the two tabs and pull.

The narrow bay beside the drawer is for a Cuzor Mini UPS (29.5 x 81.5 x 100 inside). Without a UPS, leave it empty or use the blank `U04-05_UPS-Bay-Blank` from the December build.

`source/` has the STEP files, in the position of the U4-5 unit, and the script. The script also draws an older router and switch panel (v2): use the one in `11_TOP_DISPLAY_PANEL_AND_HANDLE` instead. Its results go into the folders `STL_to_reprint` and `source` under `RACK_OUT`, so make both first.
