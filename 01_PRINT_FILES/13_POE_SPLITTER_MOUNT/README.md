# Mount for the PoE splitter (behind the Pi box, U4-7, 28 Dec 2026)

For the **Waveshare Industrial Gigabit PoE Splitter 25W, USB-C version** (102.5 x 29.6 x 24.8). It holds the splitter upright just behind the Pi box: leads down to the Pi, network jack up to the switch. No other part changes. Checked on the 3D models and in the slicer. **Not test-printed.** All sizes in mm.

![Preview](PREVIEW_splitter-mount.png)

## Measure this first
**The two leads.** Waveshare doesn't give their length. From the photo I estimate 180 (USB-C) and 200 (RJ45), with the plugs.

| Lead | Needs, from the splitter's end to the tip of the plug |
|---|---|
| USB-C, to the Pi's power socket | **at least 175** |
| RJ45, to the Pi's network port | at least 160 |

If the USB-C lead is shorter, don't print this yet: the mount has to move.

## Print
| File | Print | Size | About |
|---|---|---|---|
| `U06-07_PoE-Splitter-Mount_v1__x1__PETG.stl` | x1, **PETG**, as it lies, 0.2 layers, 4 walls, 20 % infill, no supports | 114 x 125.5 x 17 | 41 g, about 3 h |

You also need 2 M5 inserts, 2 M5 x 12 button heads and 3 zip ties up to 4.8 wide.

## Putting it in
1. Melt the 2 inserts into the back rail, on the **left seen from behind**, 228.6 and 260.35 above the bottom of U1. These are the free holes just below and just above the back cover's middle screw tower on that side (244.5).
2. On the bench: lay the splitter in the cradle, **leads at the end with the pad**. Two zip ties round it, one round both leads and the pad. Snug only.
3. Lay the switch's own power lead first: it runs in front of the arm.
4. Screw the mount on from behind. The back cover goes on over it, no change.
5. Plug in the leads, then a network cable from a **PoE port of the switch (1 to 4)** to the jack on top. The shortest route is about 235, so a 0.5 m cable is enough.

## Power
- **Take adapter (F)'s USB-C plug out of the Pi first.** The Pi has one USB-C power socket: use the splitter or adapter (F), never both.
- Without adapter (F) you also lose its large HDMI socket: the screen then needs a micro-HDMI to HDMI cable.
- **Not for the router:** TP-Link lists it at 12 V 1.5 A, and this splitter gives 5 V.
- If the Pi warns about a 5 A supply, set `usb_max_current_enable=1` in `/boot/firmware/config.txt`.

## Checked on the models
- Clear of the frame, the screen, both Pi boxes (as printed and v4), both router and switch panels, the back covers and dock v8. Closest: 1.1 to the back cover's screw tower, 5.6 to the switch's power adapter.
- The Pi drawer, the router and the switch's power adapter still slide out with the mount in place.
- Both leads have bends of about 15 radius and touch nothing.
- **With the back cover on**, a straight plug in the switch is still too long. That was so before: use the 90 degree plugs from the parts list.
- Why not the free UPS bay: from there the USB-C lead would need about 285, and the network jack would face the front.

Full list: `source/VERIFICATION_fit.txt`

Rebuild: `RACK_OUT=<this folder> freecadcmd source/splitter_mount_v1.py`
