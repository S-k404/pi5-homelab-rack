# Printer dock v8: the B1 dock with the switch's power adapter upright, mains plug down (U1-3, 28 Dec 2026)

Replaces `U01-03_B1-Dock-Body_3U__x1__PLA`. The front, the printer's cradle and the ears are the same, so **the two 3U ears you have fit it**. Not test-printed yet.

![Preview](PREVIEW_dock_v8.png)

| File | Print | Size | About |
|---|---|---|---|
| `U01-03_B1-Dock-with-Upright-Adapter_v8__x1__PETG.stl` | x1, **PETG** (not PLA: the adapter gets warm), as it lies, 0.2 mm, 4 walls, 20 % infill, no supports | 214 x 152.5 x 185.4 mm | 193 g, 15.7 h |

You also need 4 M3 inserts and the 2 M5 x 12 rack screws, as on the old dock.

## Warnings and fixes
| Warning | What to do |
|---|---|
| The bay only fits the adapter as it was measured. | Before you print, measure the adapter again, and see that the mains socket and the lead are on the two small ends (37 x 60). |
| M3 insert holes are 4.0 wide and 6.0 deep, printed lying sideways, with no lead-in. Your inserts are 6 long, so there is no spare depth. | Use inserts 5.5 long or shorter. With the 6 long ones, clean the hole out first and stop when flush. There is 3.0 of plastic behind the hole, so it can be made deeper if needed. |
| The dock is taller than its bay: from the front it only goes in with the Pi box out. | Take the ears and the back cover off and slide it in from the back. |
| Mains cable: below a 52 long plug, a 7 thick cable bends tightly, at about 16 radius. It then clears the rear base bar by 1.7 and back cover C1 by 4.1. | A 45 long plug is kinder to the cable: about 26 radius. Leave the zip tie loose. |
| The lip over the adapter is only about 2 deep. An adapter that leans back can slip up past it. | Hold the adapter's top against the front while you push the mains plug in from below. |
| The label printer touches if it goes in too low. | Lift it at least 5 while you slide it in, along its 8 degree tilt. 6 is comfortable (4 touches, 5 clears by 0.24, 6 by 1.24). |
| With the adapter in, there is only 3.5 for a finger at the Pi drawer's right tab (seen from the front). | Take the adapter out before you pull the Pi drawer. A thin screwdriver works too. |
| The printer's lid has the same swing as in the old dock on the model, but where the real lid hinges is a guess. | Before you print, open the lid on the old dock and look at how it swings. |

## How the adapter sits
- Upright beside the printer, on the right seen from the front. **Mains socket down, switch lead up.**
- Under it: 52 mm for the mains plug (up to 28 mm across and 34 mm front to back), then room for the cable's bend.
- Its top half stands in the empty space beside the Pi box (U4-5). It fits the printed Pi box and the new v4 box.
- It sticks out about 4 mm behind the rack's frame. The back cover has room for it.

## Cables
- **Mains:** straight down and out through the back cover's wider hole (36 x 20 mm). The cover doesn't change. Put it on after plugging in: its holes are open at the front edge.
- **Switch lead:** straight up, across behind the screen, to the lane over the switch. About 33 cm inside the rack.
- The cover's other hole (30 x 20 mm) stays free, for example for the printer's USB-C.
- Two holes in the wall beside the plug take a zip tie for the mains cable, so a pull doesn't reach the plug.

## Putting it in
1. Inserts in. **Leave the ears off** and take the back cover off.
2. Slide the dock in from the **back**.
3. Screw the ears on from the front (M3), then the rack screws (M5).
4. Push the adapter in from the back until the side arm clicks. To take it out, pull the arm's tab towards the printer.
5. Mains plug in from below (hold the adapter's top to the front), cable tied loosely, cover on. Printer in from the front, lifted at least 5.

Rebuild: `RACK_OUT=<this folder> freecadcmd source/dock_v8.py`
