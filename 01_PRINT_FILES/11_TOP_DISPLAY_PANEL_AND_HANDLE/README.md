# Top of the rack: display panel, 260 mm handle, 270 mm top plate (28 Dec 2026)

For the Slim Cargo 140 mm rack. Checked on the 3D models and in the slicer. **Not test-printed or load-tested.** All sizes in mm.

![Preview](PREVIEW_top.png)

## Print
PETG, 0.2 layers, 4 walls, 5 top and 4 bottom layers, **no supports**. The files already stand the right way up.

| File | Size | Infill | Weight | Replaces |
|---|---|---|---|---|
| `U09_Router-Switch-Display-Panel_v3` | 254 x 43.7 x 127.8 | 20 % | 161 g | router and switch panel v2 |
| `U09_Display-Holder_v3` | 76.2 x 38 x 2.8 | 20 % | 5 g | new |
| `Frame-Handle_260mm` | 272 x 260 x 44 | 35 % | 234 g, 26 h | the 2 small handles |
| `Frame-Top-Plate_270mm` | 280 x 270 x 22 | 20 % | 269 g, 18 h | the 2 cap halves |

The handle and the top plate need a bed over 280 mm. They are a pair: the new handle only fits the new plate.

**`travel_size` holds the same pair at the size of the rack** (handle 130 mm, plate 140 mm). Print it if the rack has to go into the cabin suitcase: with the long pair on, it is 270 mm deep and doesn't fit.

## What changed on the panel
- The switch sits 13 mm further in.
- The display is in the empty space in front of it, on the left. It covers the switch's two small slide switches (Extend and Recovery), so set those first.
- The power plug has its own window. A 90 degree plug or adapter sits inside it if it is at most 13 wide, 16 deep and 24 long (measure yours). Only the lead shows: it comes round the edge of the face, about 7 mm in front of it, and goes back along the lane.
- The router side is unchanged.

## What changed on the handle and top plate
- Both are 130 mm longer, all of it at the back. The front stays flush with the rack.
- The grip bar stays where it was, over the weight of the rack, so it doesn't swing when you lift it.
- The back part has air holes like the front. The printed back cover slides in under it, no change.
- **Don't put anything on the back part or lean on it.** About 2 kg on its back edge can tip the rack (estimate, for a rack of 4 kg).
- Inside the back edge there is room for a light strip, 230 long and 15 high.
- Checked twice, on the design models and on the print files against the STLs of the printed frame and cover: no overlap, and all screw holes line up.

## Display
Made for the **Waveshare 2.42inch OLED Module**, 128 x 64, white (25742) or yellow (25743). The board is 61.5 x 39.5, the picture 55 x 27.5. Other 2.42 inch modules have different holes.

| Display wire | Pi pin | GPIO |
|---|---|---|
| VCC | 1 | 3.3 V, **never 5 V** |
| GND | 6 | |
| DIN | 19 | 10 |
| CLK | 23 | 11 |
| CS | 24 | 8 |
| DC | 22 | 25 |
| RST | 13 | 27 |

- Keep it on SPI, as delivered, and set the clock to 1 to 2 MHz for the long wires.
- Use the small white socket at the edge of the board and its own cable, made longer with jumper wires to about 50 cm. Don't use the 7 metal pins: plugs on them hit the screw post and the power plug.
- Don't press on the strip above the display: it is thin and bends onto the glass.
- **The AI HAT+ 2 covers the Pi's pins.** With its own spacer header no pins stick out on top. You need a header with longer pins (fit not confirmed), or a USB to SPI board such as an FT232H.
- Software: `luma.oled`, driver `ssd1309`, `gpio_DC=25`, `gpio_RST=27`.

## Network cables and the back cover
With the switch further in, straight plugs reach about 184 behind the front, and the back cover has room for 175 (plug and bend sizes are estimates). With 90 degree network plugs it is about 139, which fits. Without the cover, straight plugs are fine. Use ports 1 to 3 for the cables that stay in: on port 4 the cable meets a rib of the cover.

## Screws and inserts
| For | Need |
|---|---|
| Display to holder | 4 x M2.5 x 6 pan head. Not longer: a longer one can press on the glass |
| Holder to panel | 1 x M2.5 x 6 pan head, straight into the plastic. No insert |
| Handle, outer holes | 4 x M5 x 35 button head, through the top plate into the side frames |
| Handle, inner holes | 8 x M5 x 12 button head, into inserts in the top plate |
| Top plate | 8 inserts M5 (7 wide, 6 long), flush |

Tighten all of them until snug only. The one screw into plastic strips easily: stop when its head touches.

## Assembly
1. Try the panel in the rack first, empty.
2. Screw the display to the holder and plug its cable in. Put a thin strip of foam between the display and the face.
3. Do this on the bench, before the switch goes in. Tilt the holder about 8 degrees, lower it in from above, slide its tongue into the slot in the outer wall, then swing it forward and put in the one screw.
4. Lay the switch's power lead in the lane and through the notch at the front.
5. Slide the switch and router in from the back until the clips drop behind them.
6. Plug the power in through its window.

## Strength (calculated, solid PETG)
- Handle: about 20 MPa at the corners of the bar when a 5 kg rack is jerked at 3 times its weight. Infill makes it higher, roughly 35 by estimate. PETG takes about 45.
- Switch clips: 13 to 16 MPa while clicking in. The joint between layers takes about 25 to 30 (assumed).

## Rebuild
`RACK_OUT=<this folder> /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd source/top_parts_v6.py`
