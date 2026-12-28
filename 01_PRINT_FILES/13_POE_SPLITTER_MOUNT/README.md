# Mount v2 for the PoE splitter: it powers the router (U7-8, 28 Dec 2026)

For the **Waveshare Industrial Gigabit PoE Splitter 25W, USB-C version** (102.5 x 29.6 x 24.8), powering the **TP-Link TL-WR1502X V2** at U9. One network cable from the switch then carries the router's power and network, so its USB-C charger isn't needed any more. No other part changes. Checked on the 3D models and in the slicer. **Not test-printed.** All sizes in mm.

**v1 is replaced: don't print it.** It stood down by the Pi, and the router is at the top.

![Preview](PREVIEW_splitter-mount.png)

## Print
| File | Print | Size | About |
|---|---|---|---|
| `U07-08_PoE-Splitter-Mount_v2__x1__PETG.stl` | x1, **PETG**, as it lies, 0.2 layers, 4 walls, 20 % infill, no supports | 172.5 x 55.2 x 43 | 45 g, about 3 h |

You also need 2 M5 inserts, 2 M5 x 12 button heads and 2 zip ties up to 4.8 wide.

## Cables
| Cable | From, to | Needs | Room for |
|---|---|---|---|
| USB-C lead | splitter to the router's power socket (far left seen from behind) | 106 | at least 185 |
| RJ45 lead | splitter to the router's LAN socket (third from the left) | 127 | at least 185 |
| Network cable, 0.5 m | **switch port 4** to the splitter's jack | 160 | |

- Lengths are from end to end, with the plugs. Waveshare doesn't give the length of its leads; from the photo I estimate 180 and 200. Spare lead bows out behind.
- The WAN socket is one further to the right: about 20 more. Which one you need depends on the mode you set in the router.
- Keep the Pi's two cables on ports 1 and 2. They hang down behind the mount. Port 5 has no PoE.
- The switch's own power lead goes across **below** the mount now, at about 280 above the bottom of U1. It isn't longer than before.
- The blue router to switch cable (E1) and the router's charger (P3) of the build instructions are not used any more.

## Putting it in
1. Melt the 2 inserts into the back rail, on the **left seen from behind**, 304.8 and 333.4 above the bottom of U1. The hole between them stays empty.
2. Lay the switch's power lead.
3. Screw the mount on from behind.
4. Lay the splitter in from behind, over the low lip: **leads to the left, jack to the right**. Two zip ties round it, in the grooves. Snug only.
5. Plug in both leads, then the cable from switch port 4.

## Power
- The router's label says 5 V 3 A, and TP-Link's guide allows a 5 V 3 A adapter. The splitter gives 5 V, up to 5 A. **Check that yours says 5V 3A next to the socket.** TP-Link also has a page that lists a TL-WR1502X with 12 V.
- Use only one supply: take the charger off the router.
- The Pi stays as it is, on adapter (F).

## Checked on the models
- Room: 27 above the splitter to the router's panel, 35 beside it for the leads, 4.5 after the bend of a straight network plug.
- Every cable is a solid of its real thickness and touches nothing. The Pi's cables pass 7 behind the mount. Leads of about 185 fit under the back cover; the closest is 3 from it.
- The router, the switch, the screen, the Pi drawer and the switch's power adapter still come out with the mount in place. So does the splitter itself.
- The places of the router's sockets are scaled from TP-Link's picture, about 4 either way.
- **With the back cover on**, straight plugs in the switch are still too long, as before: use the 90 degree plugs from the parts list.

Full list: `source/VERIFICATION_fit.txt`

Rebuild: `RACK_OUT=<this folder> freecadcmd source/splitter_mount_v2.py`
