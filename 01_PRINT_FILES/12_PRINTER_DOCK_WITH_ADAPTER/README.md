# Printer dock v8: the B1 dock with the switch's power adapter upright, mains plug down (U1-3, 28 Dec 2026)

Replaces `U01-03_B1-Dock-Body_3U__x1__PLA`. The front, the printer's cradle and the ears are the same, so **the two 3U ears you have fit it**. Not test-printed yet.

![Preview](PREVIEW_dock_v8.png)

| File | Print | Size | About |
|---|---|---|---|
| `U01-03_B1-Dock-with-Upright-Adapter_v8__x1__PETG.stl` | x1, **PETG** (not PLA: the adapter gets warm), as it lies, 0.2 mm, 4 walls, 20 % infill, no supports | 214 x 152.5 x 185.4 mm | 193 g, 15.7 h |

You also need 4 M3 inserts and the 2 M5 x 12 rack screws, as on the old dock.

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
2. Slide the dock in from the **back**: it is taller than its bay, so from the front it only goes in when the Pi box is out.
3. Screw the ears on from the front (M3), then the rack screws (M5).
4. Push the adapter in from the back until the side arm clicks. To take it out, pull the arm's tab towards the printer.
5. Mains plug in from below, cable tied, cover on. Printer in from the front.

## Check before you print
- Measure the adapter again, and see that the mains socket and the lead are on the two small ends (37 x 60).
- The printer's lid has the same swing as in the old dock in the model, but where the real lid hinges is a guess.

Rebuild: `RACK_OUT=<this folder> freecadcmd source/dock_v8.py`

## Tips from the second check (28 Dec 2026)
- Hold the adapter's top against the front while you push the mains plug in from below. The lip over it is only about 2 mm deep, so an adapter that leans back can slip up past it.
- Take the adapter out before you pull the Pi drawer: it leaves only 3.5 mm for a finger at the drawer's right tab (seen from the front). A thin screwdriver works too.
- A shorter mains plug is kinder to the cable: with a 52 mm plug a 7 mm thick cable bends tightly (radius about 16 mm), with 45 mm about 26 mm. Leave the zip tie loose.
