# Top of the rack: display panel, handle and top plate, 177 mm (28 Dec 2026)

For the Slim Cargo 140 mm rack. Checked on the 3D models and in the slicer. **Not test-printed or load-tested.** All sizes in mm.

**The panel and the display holder in this folder (v3) are replaced: the panel by v5 (`../18_TOP_PANEL_V5`), the holder by v4 (`../16_TOP_PANEL_V4`). Don't print `U09_Router-Switch-Display-Panel_v3` or `U09_Display-Holder_v3`.** The handle, the top plate and the display's wiring below still count. With the new panel the display is upside down, so set `rotate=2` in `luma.oled`.

![Preview](PREVIEW_top.png)

## Print
PETG, 0.2 layers, 4 walls, 5 top and 4 bottom layers, **no supports**. The files already stand the right way up.

| File | Size | Infill | Weight | Replaces |
|---|---|---|---|---|
| `U09_Router-Switch-Display-Panel_v3` | 254 x 43.7 x 127.8 | 20 % | 161 g | router and switch panel v2 |
| `U09_Display-Holder_v3` | 76.2 x 38 x 2.8 | 20 % | 5 g | new |
| `Frame-Handle_177mm` | 280 x 177.4 x 44 | 35 % | 207 g, 24 h | the 2 small handles |
| `Frame-Top-Plate_177mm` | 280 x 177.4 x 22 | 20 % | 202 g, 14 h | the 2 cap halves |

`travel_size` holds a shorter pair that ends at the frame (handle 130 mm, plate 140 mm). You only need it if you don't use the back covers.

## Warnings and fixes
| Warning | What to do |
|---|---|
| The display runs on 3.3 V, never 5 V. | Connect VCC to 3.3 V. |
| The handle and the top plate need a bed over 280 mm. They are a pair: the new handle only fits the new plate. | Use a bed over 280. Don't mix them with the `travel_size` pair. |
| The switch's power plug has little room behind its window. | Use a 90 degree plug or adapter at most 13 wide, 16 deep and 24 long. Measure yours. |
| Straight network plugs are about 9 too long for the back cover. | Use 90 degree plugs, on ports 1 to 3. See "Network cables and the back cover". |
| The AI HAT+ 2 covers the Pi's pins: with its own spacer header no pins stick out on top. | Use a USB to SPI board such as the CJMCU FT232H, not tried with this display yet (wiring under Display). The other way is a header with longer pins (fit not confirmed). |
| Displays of this kind took about 240 to 290 mA with every pixel lit. The small USB board may not be able to give that. | Show light text on a black background, which needs far less. |
| A display screw longer than 6, or a push on the strip above the display, can harm the glass. | Use M2.5 x 6 only. Don't press on that strip: it is thin and bends onto the glass. |
| The display covers the switch's two small slide switches (Extend and Recovery). | Set them before the switch goes into the panel. |
| The M5 insert holes in the top plate are 6.4 x 10. | Use inserts 6 to 8 long. The 10 long ones left from the first build fit, with no spare depth. |
| The holder's one screw goes straight into plastic (hole 2.1) and strips easily. | Use a screwdriver with a shaft of 4 or thinner. Stop when the head touches. |
| The holder has nothing for the 4 display screws to thread into. | That is right: they go into the threaded posts on the display's own board. |
| Plugs on the display's 7 metal pins hit the screw post and the power plug. | Don't use those pins. Use the small white socket and its own cable. |
| Back cover C3 touches the top plate (gap 0). It may need a push. | If it won't go: loosen the top plate's screws, seat the cover, tighten again (a suggestion, not tried). Or take a little off the cover's top edge. |

## What changed on the panel
- The switch sits 13 mm further in.
- The display is in the empty space in front of it, on the left.
- The power plug has its own window, with room for a 90 degree plug or adapter. Only the lead shows: it comes round the edge of the face, about 7 mm in front of it, and goes back along the lane.
- The router side is unchanged.

## What changed on the handle and top plate
- Both are 280 wide and 177.4 front to back. They are flush with the front and sides of the frame, with the back covers, and with each other.
- The grip bar stays where it was, over the weight of the rack, so it doesn't swing when you lift it.
- The printed back cover slides in under the back part, no change (C3 touches it: see Warnings and fixes).
- This replaces the 270 mm plate and 260 mm handle, which stuck out too far at the back.
- Checked twice, on the design models and on the print files against the STLs of the printed frame and cover: no overlap, and all screw holes line up.

## Display
Made for the **Waveshare 2.42inch OLED Module**, 128 x 64, white (25742) or yellow (25743). The board is 61.5 x 39.5, the picture 55 x 27.5. Other 2.42 inch modules have different holes.

This table is for wiring straight to the Pi's pins. The AI HAT+ 2 covers them: then use the USB board, wired as under the table.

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
- Use the small white socket at the edge of the board and its own cable, not the 7 metal pins. To reach the Pi's pins, make the cable longer with jumper wires to about 50 cm.
- Software: `luma.oled`, driver `ssd1309`. On the Pi's pins: `gpio_DC=25`, `gpio_RST=27`.
- USB board wiring: VCC to 3.3 V, GND to GND, CLK to D0, DIN to D1, CS to D3, DC to D5, RST to D6. Keep the wires short: tape the board under the top plate near the display, one USB cable goes to the Pi.

## Network cables and the back cover
With the switch further in, straight plugs reach about 184 behind the front, and the back cover has room for 175 (plug and bend sizes are estimates). With 90 degree network plugs it is about 139, which fits. Without the cover, straight plugs are fine. Use ports 1 to 3 for the cables that stay in: on port 4 the cable meets a rib of the cover. The one exception is the PoE splitter's cable, which goes to port 4: the splitter mount's own check has it clear of the cover on the 3D models, with a 90 degree plug (`../13_POE_SPLITTER_MOUNT`).

## Screws and inserts
| For | Need |
|---|---|
| Display to holder | 4 x M2.5 x 6 pan head, not longer |
| Holder to panel | 1 x M2.5 x 6 pan head, straight into the plastic. No insert |
| Handle, holes 20 and 120 from the front | 4 x M5 x 35 button head, through the top plate into the side frames |
| Handle, other holes | 6 x M5 x 12 button head, into inserts in the top plate |
| Top plate | 6 inserts M5 (7 wide, 6 to 8 long), flush |

Tighten all of them until snug only.

## Assembly
1. Try the panel in the rack first, empty.
2. Screw the display to the holder and plug its cable in. Put a thin strip of foam between the display and the face.
3. Do this on the bench, before the switch goes in. Tilt the holder about 8 degrees, lower it in from above, slide its tongue into the slot in the outer wall, then swing it forward and put in the one screw, only until its head touches.
4. Lay the switch's power lead in the lane and through the notch at the front.
5. Set the switch's two slide switches, then slide the switch and router in from the back until the clips drop behind them.
6. Plug the power in through its window.

## Strength (calculated, solid PETG)
- Handle: about 20 MPa at the corners of the bar when a 5 kg rack is jerked at 3 times its weight. Infill makes it higher, roughly 35 by estimate. PETG takes about 45.
- Switch clips: 13 to 16 MPa while clicking in. The joint between layers takes about 25 to 30 (assumed).

## Rebuild
`RACK_OUT=<this folder> /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd source/top_parts_v7.py`
