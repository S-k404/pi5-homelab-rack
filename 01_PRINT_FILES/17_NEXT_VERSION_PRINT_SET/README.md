# Print set: 14 new parts for the Slim Cargo rack (29 Dec 2026)

Start here if you are new to this project, person or AI agent. The rack is printed and built. These 14 parts improve it. All sizes in mm.

- **What to buy:** `BOM.md`
- **How to print:** `PRINT_SETTINGS.md`, with the slicer files in `slicer/`
- **Each part's own guide:** the README in its folder

**State:** designed and checked on the 3D models and in the slicer. **Nothing is test-printed.** Not ordered yet as of 29 Dec 2026.

![The rack with the new parts](PREVIEW_whole-rack.png)

## The 14 files
One of each, black PETG.

| # | File | Folder | Size on the bed | Weight | What it is |
|---|---|---|---|---|---|
| 1 | `Insert-Test-Strip_M2.5` | `14_PI_BOX_WITH_DRAWER` | 52 x 10 x 8 | 4 g | tests the small inserts, print it first |
| 2 | `U04-05_Adapter-Carrier_v4` | `14_PI_BOX_WITH_DRAWER` | 53.5 x 66.4 x 8.8 | 8 g | holds the adapter board on the drawer |
| 3 | `U04-05_Pi-Drawer_v4` | `14_PI_BOX_WITH_DRAWER` | 128 x 109.7 x 8.5 | 32 g | drawer for the Pi |
| 4 | `U04-05_Pi-UPS-Shell_v4` | `14_PI_BOX_WITH_DRAWER` | 254 x 88.1 x 117 | 201 g | box for the drawer and the UPS |
| 5 | `U01-03_B1-Dock-with-Upright-Adapter_v8` | `12_PRINTER_DOCK_WITH_ADAPTER` | 214 x 152.5 x 185.4 | 193 g | label printer dock |
| 6 | `U07-08_PoE-Splitter-Mount_v2` | `13_POE_SPLITTER_MOUNT` | 172.5 x 55.2 x 43 | 41 g | holds the PoE splitter for the router |
| 7 | `U09_Router-Switch-Display-Panel_v5` | `18_TOP_PANEL_V5` | 254 x 43.7 x 118.1 | 154 g | router, switch and small display |
| 8 | `U09_Display-Holder_v4` | `16_TOP_PANEL_V4` | 74.7 x 38.2 x 2.8 | 4 g | holds the display in the panel |
| 9 | `Frame-Top-Plate_177mm` | `11_TOP_DISPLAY_PANEL_AND_HANDLE` | 280 x 177.4 x 22 | 202 g | top plate |
| 10 | `Frame-Handle_177mm` | `11_TOP_DISPLAY_PANEL_AND_HANDLE` | 280 x 177.4 x 44 | 207 g | carry handle, **35 % infill** |
| 11 | `TOP_Echo-Dot-2-Mount_v1` | `15_ECHO_DOT_MOUNT` | 58.6 x 81.5 x 24.5 | 14 g | holds an Echo Dot (2nd generation) on the top plate |
| 12 | `U09_Plug-Cover_v4` | `16_TOP_PANEL_V4` | 23.8 x 35.1 x 5.4 | 2 g | closes the opening for the switch's power plug |
| 13 | `U09_Router-Keeper_v5` | `18_TOP_PANEL_V5` | 102 x 13.7 x 6 | 6 g | holds the router in |
| 14 | `U09_Switch-Keeper_v4` | `16_TOP_PANEL_V4` | 100 x 18.2 x 6 | 7 g | holds the switch in |

Parts 8, 12 and 14 stay v4 and fit panel v5. Its guide is in `18_TOP_PANEL_V5`.

Together about 1.08 kg. `checked-files.md5` has the fingerprint of each file that was checked.

**Don't print:** `U09_Router-Switch-Display-Panel_v4` and `U09_Router-Keeper_v4` in folder 16 (replaced by folder 18), the two `U09_..._v3` files in folder 11, or folder 11's `travel_size` (only for a rack without back covers).

**Printed and staying:** the frame sides and base bars, the 3U ears, the 7 inch screen's body and clips, the UPS blank, the back covers C1 to C3.

## Measure before you order
If one doesn't fit, leave that part out.

The plug and the router were measured on 29 Dec 2026. The UPS, the switch's adapter, its mains plug, the Echo Dot and the router's label fit too, says the owner; no sizes were noted. **Still to check: the switch and the splitter's leads.**

| Measure | It must be | Part |
|---|---|---|
| Switch's 90 degree power plug, one piece with its cable | A up to 16 deep without the metal tip, B 24 long, C 17.5 from the middle of the tip to where the bare cable starts, D 13 wide. A slim one, with A up to 13 and D up to 9.5, may have B 25.5 and C 20.5. **Measured: A 13, B 25, C 20, D 9.5. It fits.** Picture: `../18_TOP_PANEL_V5/MEASURE_power-plug.png` | 7 |
| Router TL-WR1502X | up to 105 wide, 28 to 30 high with its feet, 90 to 91.5 deep. **Measured: 105 x 28 x 90. It fits.** | 7 |
| Switch LS105GP | up to 100.3 wide, 25 to 26 high, 97.5 to 98.8 deep, middle of its power socket about 73 from the left edge (looking at the side with that socket). Not measured by hand; TP-Link lists 99.8 x 25 x 98, which fits | 7 |
| UPS, on its long edge | 24 to 29 thick, up to 81 high, 100 to 102.4 long | 4 |
| Switch's power adapter | 37 x 60 x 106, mains socket and lead on the two small ends | 5 |
| Mains plug of that adapter | up to 52 long, 45 is better. The cable must bend tightly below it (radius 16 to 20) | 5 |
| Echo Dot, across | 82 to 85 | 11 |
| Label on the router | 5V 3A next to the socket | 6 |
| The two leads of the PoE splitter (Waveshare 25W USB-C), from its case to the tip of the plug | USB-C at least 106, RJ45 at least 127, see `../13_POE_SPLITTER_MOUNT/README.md`. **Not measured yet** | 6 |

## Build order
1. Test strip: try an M2.5 insert. The 3.3 hole should grip.
2. Drawer, carrier and shell.
3. Label printer dock, from the back, with its ears off.
4. Top panel, on the bench: inserts, display and holder, router and switch, the two keepers, power plug, cover. Then into the rack from the front, **before the top plate**: the plug's cable stands a little above the panel.
5. Splitter mount, on the back left post seen from behind.
6. Echo Dot mount onto the top plate, on the bench. Its screws come from below.
7. Top plate and handle, then the back covers, then the Echo Dot.

## Checked
- All 14 files: one closed solid each, flat on the bed.
- All build steps with the real STL files, together with the printed parts that stay: nothing blocks. Three spring parts touch while they slide in, as they should: the arm for the switch's adapter, the UPS blank's clip, the drawer's latches.
- Top panel v5: 37 checks passed, in `../18_TOP_PANEL_V5/source/VERIFICATION_fit.txt`. Its display, plug and switch side is identical to v4, which passed 80: `../16_TOP_PANEL_V4/source/VERIFICATION_fit.txt`.
- The measured power plug and its cable in panel v5: 17 checks passed, in `../18_TOP_PANEL_V5/source/VERIFICATION_plug.txt`.

**Not checked:** the parts with the real devices, plugs and cables in them, how the holes print, how well the inserts grip.

## Still open
- The switch's own size and the length of the splitter's two leads. See the table above.
- How stiff the switch's cable is. Right behind the plug it must bend round something about 15 thick, such as a thick marker. If it doesn't, use a short 90 degree extension lead; the parts stay the same.
- Which insert hole grips best. If it isn't the 3.3 one, only the carrier (2) has to be rebuilt: `../14_PI_BOX_WITH_DRAWER/README.md`.
- A place for the light strip's control board.

## Rules for changing a part
- Build into a new, empty folder, never over these files.
- After a change: check the fit again, make new pictures, update the guide, `BOM.md`, this list and `checked-files.md5`.
- The top panel keeps a calm front: no cable in front, no sprung clips, and the router, slots and display in line.
- STL, STEP and PNG files are ignored by git on purpose. Add them by name with `git add -f`.
