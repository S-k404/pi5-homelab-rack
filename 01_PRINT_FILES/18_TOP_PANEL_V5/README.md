# Top panel v5: the router has its own window (29 Dec 2026)

Replaces the panel and the router keeper of v4 (`../16_TOP_PANEL_V4`). **The display holder, plug cover and switch keeper stay v4 and fit both.** Checked on the 3D models and in the slicer. **Not test-printed.** All sizes in mm.

The whole set to print, the parts to buy and the slicer settings are in `../17_NEXT_VERSION_PRINT_SET`.

![Before and after](PREVIEW_before-after.png)
![Views](PREVIEW_top-panel_v5.png)

## What changed since v4
- **Router:** you look at its own front through a window of the same shape, not through slots. Slots and router no longer cross each other.
- **In line:** the router's window, the slots and the display have the same top and bottom edge. For that the router sits 2.2 higher.
- **Held at the front** by the two ends of the window, which are 2 narrower than the router at each end. At the back by the keeper, as before.
- **Slots:** three are left, between router and display. Two of them are in the plug cover.

## Print
PETG black, 0.2 layers, 4 walls, 5 top and 4 bottom layers, 20 % infill, **no supports**. The files already lie the right way. One of each.

| File | Folder | Size | Weight | Time |
|---|---|---|---|---|
| `U09_Router-Switch-Display-Panel_v5` | this one | 254 x 43.7 x 118.1 | 154 g | 14 h 28 |
| `U09_Router-Keeper_v5` | this one | 102 x 13.7 x 6 | 6 g | 33 min |
| `U09_Display-Holder_v4` | `../16_TOP_PANEL_V4` | 74.7 x 38.2 x 2.8 | 4 g | 26 min |
| `U09_Plug-Cover_v4` | `../16_TOP_PANEL_V4` | 23.8 x 35.1 x 5.4 | 2 g | 11 min |
| `U09_Switch-Keeper_v4` | `../16_TOP_PANEL_V4` | 100 x 18.2 x 6 | 7 g | 38 min |

**Don't use the v4 router keeper with this panel:** it hangs 2.2 lower and gets in the way of the network plug.

## Measure before you print
**Router TL-WR1502X:** up to 105 wide, 28 to 30 high with its feet, 90 to 91.5 deep. The window's shape comes from TP-Link's photo. It lines up best with a body 27 high on feet of 1.4. **Measured on 29 Dec 2026: 105 x 28 x 90. It fits.** From 28 to 30 in all it still fits, and its middle is then at most 1.1 off the display's.

**The switch's power plug:** a 90 degree plug that is one piece with its cable. **Measured on 29 Dec 2026: A 13, B 25, C 20, D 9.5. It fits**, because it is slim. The limits for any other plug are in the picture and under Warnings.

**The switch LS105GP:** up to 100.3 wide, 25 to 26 high, 97.5 to 98.8 deep, middle of its power socket about 73 from the left edge (looking at the side with that socket). TP-Link lists 99.8 x 25 x 98, which fits. Not measured by hand.

![What to measure](MEASURE_power-plug.png)

## Also needed
| Part | Qty | For |
|---|---|---|
| Insert M3, for a 4 mm hole, up to 6 long | 4 | keepers |
| M3 x 8 button head | 4 | keepers |
| M2.5 x 6 pan head | 5 | display and holder |
| Thin foam strip | 1 | stops rattling: on top of the router and switch, and inside the keepers |

## Warnings and fixes
| Warning | What to do |
|---|---|
| **The power plug may be too big for the space behind the front.** | At most 16 deep, 24 long and 13 wide, and at most 17.5 from the middle of the tip to where the bare cable starts. A slim plug, up to 13 deep and 9.5 wide, may be 25.5 long and 20.5 to the cable. If it is bigger, use a short 90 degree extension lead for 53.5 V and 1.31 A, with the same plug size and polarity. |
| **The plug's cable has to bend tightly:** round something about 15 thick, such as a thick marker, right behind the plug. | Try it by hand before you print. If the cable is too stiff, use a short 90 degree extension lead for 53.5 V and 1.31 A. The parts stay the same. |
| **The cable stands about 4 to 5 above the panel.** With the top plate on, it catches when the panel goes in. | Put the panel in before the top plate. To take the panel out later, take the plate off first. |
| The display is upside down. | In `luma.oled` set `rotate=2`. |
| The display runs on 3.3 V, never 5 V. | Wiring as in folder 11. |
| The display's cable comes out beside the power plug. There is about 6 of room; the bend of its wires isn't checked. | Lead the wires back through the opening in the holder, then up. Lean the power plug to the right (seen from the front). |
| The switch's two small slide switches are covered. | Set them before the switch goes in. |
| The router has 0.4 to 2.4 of play upwards and 0.3 to 1.8 front to back, the switch 0.5 to 1.5 and 0.3 to 1.6. | Foam strip. |
| The cover is only pressed in. | If it is loose, a bit of thin tape on its edge. If it is tight, file the 4 small ribs on its sides. |

## Assembly
1. Melt the 4 inserts into the back of the panel, flush.
2. Screw the display to its holder, upside down, and plug its cable in. Foam strip between display and face.
3. Lower the holder in from above, about 2 to the right of its place (seen from the front). Slide it left until its tongue is in the slot in the wall. Put in the one screw, only until its head touches.
4. Slide the router in from behind, the end with the ribs and the light first, until it touches the window. Slide the switch in. Screw the keepers on, snug only.
5. Lay the power lead in the lane on top of the switch and feed the plug down behind the front.
6. Plug it in from the front, pointing up. Then turn it a little to the right.
7. Cover: top edge in first, then press the bottom in.
8. Into the rack from the front, before the top plate goes on.

To take the cover off, pull at the lower end of a slot with a fingernail or a thin screwdriver.

## Checked
- 37 checks on the design models, all passed: router sizes from 104 x 28 x 90 to 105 x 30 x 91.5, keeper, inserts, plugs at the back, back cover, top plate, splitter mount, Echo Dot screws. Four of them are controls that must collide, and do.
- The display, plug and switch side is identical to v4, so v4's 80 checks still count there.
- The measured power plug as a full block, and its cable from 3.5 to 6 thick: 17 checks, all passed. Three of them are controls that must collide, and do.
- The STL files with all other parts of the rack, and all build steps: nothing touches that shouldn't.
- In the slicer: less overhang than v4, no floating starts.

**Not checked:** the switch's real size, how stiff its cable is and its way from the panel to the adapter, and how the parts really print. The strength of the window's ends is worked out by hand only: about 5 MPa at a push of 50 N. PETG takes about 45.

Full lists: `source/VERIFICATION_fit.txt` and `source/VERIFICATION_plug.txt`

## Rebuild
Into a new folder with an empty `source` folder in it:

`RACK_OUT=<new folder> /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd <full path>/source/top_panel_v5.py`
