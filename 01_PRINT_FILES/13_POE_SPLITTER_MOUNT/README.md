# Mount v2 for the PoE splitter: it powers the router (U7-8, 28 Dec 2026)

For the **Waveshare Industrial Gigabit PoE Splitter 25W, USB-C version** (102.5 x 29.6 x 24.8), powering the **TP-Link TL-WR1502X V2** at U9. One network cable from the switch then carries the router's power and network, so its USB-C charger isn't needed any more. No other part changes. Checked on the 3D models and in the slicer. **Not test-printed.** All sizes in mm.

**v1 is replaced: don't print it.** It stood down by the Pi, and the router is at the top.

![Preview](PREVIEW_splitter-mount.png)

## Print
| File | Print | Size | About |
|---|---|---|---|
| `U07-08_PoE-Splitter-Mount_v2__x1__PETG.stl` | x1, **PETG**, as it lies, 0.2 layers, 4 walls, 20 % infill, no supports | 172.5 x 55.2 x 43 | 45 g, about 3 h |

You also need 2 M5 inserts, 2 M5 x 12 button heads and 2 zip ties up to 4.8 wide.

## Warnings and fixes
| Warning | What to do |
|---|---|
| The splitter gives 5 V. TP-Link also lists a TL-WR1502X with 12 V. | Before you plug in, check that your router's label says 5V 3A next to the socket. |
| The router must have only one supply. | Never the splitter and the charger together. Take the charger off the router. |
| The mount ends about 1.1 above the lower left screw post of back cover C3. | Push the mount up before you tighten its screws. If they touch, file the mount's bottom edge. Don't force the cover on. |
| A straight plug in the switch ends 4 from cover C3, so its cable can't bend. | Use 90 degree plugs in the switch, or leave C3 off. |
| The splitter has a rear lip to get over. | Lift it about 7 (6 touches, 6.5 clears), then lower it. |
| The M5 inserts go into the printed frame's rail holes, 6.4 x 10, printed sideways. | Use inserts 6 to 8 long. 10 long ones have no spare depth. |
| In the check the splitter was a simple block, and the lengths of its leads are estimates. | Measure your splitter and leads before you close the cover. |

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
1. Take the back cover off. On the **left back post, seen from behind**, count the holes from the top: melt the 2 inserts into **hole 5 and hole 7** (67 and 95 below the top of the post; 304.8 and 333.4 above the bottom of U1). Hole 6 stays empty. Try the mount against the post first.
2. Lay the switch's power lead.
3. Screw the mount on from behind. Push it **up** as far as it goes before you tighten the screws.
4. Lay the splitter in from behind, **leads to the left, jack to the right**: lift it about 7 to get it over the rear lip, then lower it. Two zip ties round it, in the grooves. Snug only.
5. Plug in both leads, then the cable from switch port 4.

## With the back cover on
![Behind the back cover](PREVIEW_splitter-behind-back-cover.png)

- The upper back cover (C3, U7-9) goes on over the mount. It uses holes 2 and 8 of the same post, the mount uses 5 and 7.
- The splitter is 37 from the cover, the mount's screw heads at least 2, the leads at least 3.
- Order: mount, cables, cover. The cover has to come off to reach the splitter.

## Power
- The router's label says 5 V 3 A, and TP-Link's guide allows a 5 V 3 A adapter. The splitter gives 5 V, up to 5 A. TP-Link also has a page that lists a TL-WR1502X with 12 V, so go by the label on yours.
- The Pi stays as it is, on adapter (F).

## Checked on the models
- Room: 27 above the splitter to the router's panel, 35 beside it for the leads, 4.5 after the bend of a straight network plug in the splitter's jack.
- Every cable is a solid of its real thickness and touches nothing. The Pi's cables pass 7 behind the mount. Leads of about 185 fit under the back cover; the closest is 3 from it.
- The router, the switch, the screen, the Pi drawer and the switch's power adapter still come out with the mount in place. So does the splitter itself.
- The places of the router's sockets are scaled from TP-Link's picture, about 4 either way.

Full list: `source/VERIFICATION_fit.txt`

Rebuild: `RACK_OUT=<this folder> freecadcmd source/splitter_mount_v2.py`
