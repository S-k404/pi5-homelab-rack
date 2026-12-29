# Top panel v4: calmer front, no clips, no cable in front (29 Dec 2026)

**The panel and the router keeper in this folder are replaced by v5: `../18_TOP_PANEL_V5`. Don't print those two.** The display holder, plug cover and switch keeper here are still the ones to print. The guide to follow is the one in folder 18.

Replaces `U09_Router-Switch-Display-Panel_v3` and `U09_Display-Holder_v3` from folder 11. The top plate, handle and Echo Dot mount stay the same. Checked on the 3D models and in the slicer. **Not test-printed.** All sizes in mm.

The whole set to print, the parts to buy and the slicer settings are in `../17_NEXT_VERSION_PRINT_SET`.

![Before and after](PREVIEW_before-after.png)
![Views](PREVIEW_top-panel_v4.png)

## What changed
- **Front:** the display and one row of slots have the same top and bottom edge. The slots match the Pi box. One slot sits over the router's light bar.
- **Cable:** the switch's power plug and its lead are behind the front. A flush cover closes the opening. The notch in the top edge is gone.
- **Clips:** gone. One stiff bar (keeper) behind the router and one behind the switch, each with 2 screws. Nothing bends.
- **Display:** mounted upside down, because its picture isn't in the middle of its board. The software turns it back.
- **Switch:** sits 3 further back than on v3, to make room for the plug.

## Print
PETG black, 0.2 layers, 4 walls, 5 top and 4 bottom layers, 20 % infill, **no supports**. The files already lie the right way.

| File | Size | Weight | Time |
|---|---|---|---|
| `U09_Router-Switch-Display-Panel_v4` | 254 x 43.7 x 118.1 | 162 g | 15 h |
| `U09_Display-Holder_v4` | 74.7 x 38.2 x 2.8 | 4 g | 26 min |
| `U09_Plug-Cover_v4` | 23.8 x 35.1 x 5.4 | 2 g | 11 min |
| `U09_Router-Keeper_v4` | 102 x 15.9 x 6 | 7 g | 36 min |
| `U09_Switch-Keeper_v4` | 100 x 18.2 x 6 | 7 g | 38 min |

One of each. Don't mix v3 and v4 parts.

## Also needed
| Part | Qty | For |
|---|---|---|
| Insert M3, for a 4 mm hole, up to 6 long | 4 | keepers |
| M3 x 8 button head | 4 | keepers |
| M2.5 x 6 pan head | 5 | display and holder, as on v3 |
| Thin foam strip | 1 | stops rattling: on top of the router and switch, and inside the keepers |

## Warnings and fixes
| Warning | What to do |
|---|---|
| **The power plug must be a 90 degree plug with the lead coming straight out of it.** A 90 degree adapter with the old straight plug in it is too long for the space. | At most 13 wide, 16 deep and 24 long. If you have an adapter, use a short 90 degree extension lead instead. It has to suit 53.5 V and 1.31 A, with the same plug size and polarity. |
| The display is upside down. | In `luma.oled` set `rotate=2`. |
| The display runs on 3.3 V, never 5 V. | Wiring as in folder 11. |
| The display's cable now comes out beside the power plug. There is about 6 of room; the bend of its wires isn't checked. | Lead the wires back through the opening in the holder, then up. Lean the power plug to the right (seen from the front). |
| The switch's two small slide switches are covered. | Set them before the switch goes in. |
| Router and switch have 1 to 3 of play upwards and up to 1.8 front to back. | Foam strip. |
| The cover is only pressed in. | If it is loose, a bit of thin tape on its edge. If it is tight, file the 4 small ribs on its sides. |

## Assembly
1. Melt the 4 inserts into the back of the panel, flush.
2. Screw the display to its holder, upside down, and plug its cable in. Foam strip between display and face.
3. Lower the holder in from above, about 2 to the right of its place (seen from the front). Slide it left until its tongue is in the slot in the wall. Put in the one screw, only until its head touches.
4. Slide the router and switch in from behind. Screw the keepers on, snug only.
5. Lay the power lead in the lane on top of the switch and feed the plug down behind the front.
6. Plug it in from the front, pointing up. Then turn it a little to the right.
7. Cover: top edge in first, then press the bottom in.

To take the cover off, pull at the lower end of a slot with a fingernail or a thin screwdriver.

## Checked
- 80 checks on the design models, all passed: largest and smallest router and switch, Waveshare's own model of the display, the plug, its lead, network plugs, back cover.
- The STL files of all parts to reprint against every other part of the rack: nothing touches that shouldn't.
- All build steps, with the Echo Dot mount, splitter mount and back covers.
- Keepers: about 2 MPa when the switch is jerked at 3 times its weight, 24 at 30 times (weights estimated). PETG takes about 45. The v3 clips had 13 to 16 each time they clicked in, pulling the layers apart.

**Not checked:** the switch's real size, how stiff its cable is, and how the parts really print. The router and the power plug were measured on 29 Dec 2026 and fit, see `../18_TOP_PANEL_V5`.

Full list: `source/VERIFICATION_fit.txt`

## Rebuild
`RACK_OUT=<this folder> /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd source/top_panel_v4.py`
