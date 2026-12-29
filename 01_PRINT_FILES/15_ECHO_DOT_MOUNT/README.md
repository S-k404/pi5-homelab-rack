# Mount for the Echo Dot, 2nd generation (top of the rack, 29 Dec 2026)

Holds the Dot on the 177 mm top plate, behind the handle's grip bar, on the right seen from the front. No other part changes. Checked on the 3D models and in the slicer. **Not test-printed.** All sizes in mm.

![Preview](PREVIEW_echo-dot-mount.png)

![How it goes together](PREVIEW_how-it-goes-together.png)

The mount is orange only so you can see it. The Dot and the cable are simple shapes.

**Why there:** U1 to U9 are full, and the Dot has to face up for its microphones, buttons and light ring.

## Print
| File | Print | Size | About |
|---|---|---|---|
| `TOP_Echo-Dot-2-Mount_v1__x1__PETG.stl` | x1, **PETG**, as it lies, 0.2 layers, 4 walls, 20 % infill, no supports | 58.6 x 81.5 x 24.5 | 14 g, 1 h 20 min |

You also need 4 M3 inserts (4 mm hole, up to 6 long), 4 M3 x 8 button heads and 4 M3 washers, 7 wide. M3 x 10 works too. Not M3 x 12: it reaches the Dot.

**Measure your Dot first.** The mount fits 82 to 85 across. A smaller Dot sits looser: 0.6 each way at 84, 1.5 each way at 82.3. The two sources don't agree, and neither is your Dot:
- Shops say 84 x 84 x 32: [B&H](https://www.bhphotovideo.com/c/product/1282300-REG/amazon_b01dfkc2so_echo_dot_black.html), also [dimensions.com](https://www.dimensions.com/element/amazon-echo-dot-2nd-gen). The mount is made for this size.
- A teardown measured 82.26 x 82.26 x 31.58: [TechInsights](https://www.techinsights.com/ja/node/28352).

## Putting it on
Do this before the top plate goes on the rack: the screws come from below.
1. Melt the 4 inserts into the pads from above, **down to the bottom of the hole**. An M3 x 8 then holds in 3.5 of thread. Higher up it holds in less.
2. Lay the mount on the plate, its long side front to back. The holes meet the **2nd and 8th vent slot from the right end**, in the **back row** and the **third row from the back**.
3. Put in the 4 screws from below, each with a washer. Snug only.
4. Fit the top plate and the handle as usual.
5. Drop the Dot in, sockets towards the **middle of the rack**. A plug pointing back would stick out behind the rack.

It fits on the left in the same way. The right is better: the small board for the display goes under the plate on the left.

## Power
Use the Dot's own charger. Its cable goes over the back edge and down behind the rack. Don't power it from the Pi. If you fit the light strip on that edge, the cable crosses it.

## Checked on the models
- The Dot has 0.6 of room all round, is 3.5 from the handle and ends 3.5 below its top and 1.9 before the back edge.
- With a hand 90 wide in the middle of the grip, there is room for fingers about 20 deep. Large hands may touch the Dot.
- The space around and under the Dot is open for sound and for the plate's vents.
- Two moves that must collide do collide, so the check works.

The Dot is held by its weight between four posts 16 high. Take it out before you lay the rack down or pack it.

**Not checked:** the exact places of the sockets on the Dot (the opening is 63 wide, so there is plenty of room), and how loud or warm it gets.

Full list: `source/VERIFICATION_fit.txt`

Rebuild: `RACK_OUT=<this folder> freecadcmd source/echo_dot_mount_v1.py`
