# Build instructions: 10-inch slim rack, router on top (12 Dec)

The stack, from the top of the 9U Slim Cargo rack (140 mm deep) down:

| U | Unit | Printed parts |
|---|---|---|
| U9 | TP-Link TL-WR1502X travel router (left) + Cuzor Mini UPS Pro 12V (right) | `U09_Router-UPS-Panel_1U__x1__PETG` |
| U8 | TP-Link LS105GP 5-port PoE switch | `U08_Switch-Panel_1U__x1__PETG` |
| U5–7 | NIIMBOT B1 label printer, standing face out | `U05-07_B1-Dock-Body_3U__x1__PLA` + `U05-07_B1-Dock-Ear__x2__PLA` |
| U3–4 | empty: hot air from the Pi rises here; room for the 7-inch screen later | none |
| U1–2 | Raspberry Pi 5 + AI HAT+ 2 + Waveshare adapter (F) enclosure | `U01-02_Pi5-Enclosure_2U__x1__PETG` + `U01-02_Pi5-Enclosure-Lid__x1__PETG` |
| frame | side modules, base bars, cap, handles | `F1`…`F6` files |

File names read: **where it goes \_ what it is \_\_ how many to print \_\_ material**. `F` = frame, `U05-07` = rack units 5 to 7.

Every part was checked against the real device sizes and the rack: `3_checks/VERIFICATION_rack-stack_12Dec.txt` (38 PASS, 0 FAIL) and `3_checks/VERIFICATION_standard-10in-2U-panels_12Dec.txt` (Pi enclosure screws, holes and left/right, 81 PASS, 0 FAIL).

## 1. Buy first

| Item | Qty | Where |
|---|---|---|
| M5 heat-set inserts (for 10-inch rack rails) | 48 | frame joints, cap, handles, base bars, and 4 per unit |
| M5 × 12 button head (ISO 7380) | 48 | same |
| M5 washers | 16 | under the unit screws |
| M3 heat-set inserts (Ø4 hole, 6 deep) | 4 | B1 dock body |
| M3 × 8 countersunk | 4 | B1 dock ears to body |
| M3 × 10 set screws (grub screws), optional | 4 | 2 for the router, 2 for the switch |
| M2.5 × 14 countersunk (DIN 7991) | 4 | Pi 5 into the AI HAT+ 2 kit's spacers |
| M2.5 × 6 pan head | 4 | adapter (F) down into the nuts |
| M2.5 hex nut (DIN 934, 5.0 mm across flats) | 4 | captive under the adapter (F) pads |
| M2.5 × 8 countersunk | 2 | lid |
| Hook-and-loop strap, 20 mm wide, about 300 mm | 1 | UPS in its cradle |
| Flat Cat6 patch cables, 0.3–0.5 m | 3 | router to switch, switch to Pi, spare |
| Short 12 V DC lead (5.5 × 2.1) | 1 | UPS OUT to the adapter (F) screw terminal |

## 2. Print settings

- **PETG** parts: 0.2 mm layers, 4 walls, 20 % infill (frame 25 %), **no supports**, brim off.
- **PLA** parts (B1 dock): 0.2 mm layers, 3 walls, 15 % infill, no supports. PETG also works.
- Panels print **face down** (already oriented in the 3MFs). The Pi enclosure prints **floor down**, its lid **top down**, the dock body **floor down**.
- Bed: 320 × 320 with a 5 mm margin. Every plate reads back inside it.

## 3. Print order (16 small plates, about 1,767 g and 93 h in all)

Open the `.3mf` in `2_plates_320mm` in order. Each plate ends at a point where you can stop and test.

| Plate | Parts | Material | g | h | After it |
|---|---|---|---|---|---|
| P01_frame-top-1U_TEST | top1U x1 | PETG | 58 | 3.2 | Test plate. Melt an M5 insert into one rail hole and one joint boss; an M5 x 12 should bite and sit flush. Tune temperature here before the big parts. |
| P02_frame-base-2U_1of2 | base2U x1 | PETG | 113 | 5.9 | 2U base side, 1 of 2. |
| P03_frame-base-2U_2of2 | base2U x1 | PETG | 113 | 5.9 | 2U base side, 2 of 2. |
| P04_frame-base-bars | bar x3 | PETG | 90 | 4.9 | Build the plinth: 2 base sides + 3 bars. It stands on its own and holds U1-2. |
| P05_U01-02_pi5-enclosure | encl x1 | PETG | 155 | 8.0 | Pi enclosure. Test-fit the Pi 5, AI HAT+ 2 and adapter (F) on their supports. |
| P06_U01-02_pi5-lid | lid x1 | PETG | 29 | 1.7 | Lid. Close the enclosure and bolt it at U1-2. Power up the Pi here. |
| P07_frame-3U_1of4 | mod3U x1 | PETG | 132 | 6.8 | 3U side, left, for U3-5. |
| P08_frame-3U_2of4 | mod3U x1 | PETG | 132 | 6.8 | 3U side, right, for U3-5. Stack both on the plinth. |
| P09_frame-3U_3of4 | mod3U x1 | PETG | 132 | 6.8 | 3U side, left, for U6-8. |
| P10_frame-3U_4of4 | mod3U x1 | PETG | 132 | 6.8 | 3U side, right, for U6-8. Stack both. |
| P11_U05-07_B1-dock | dock x1, dockear x2 | PLA | 162 | 8.5 | B1 dock body and its 2 ears. Inserts in, ears on, bolt it at U5-7, stand the B1 in it. |
| P12_U08_switch-panel | switch x1 | PETG | 104 | 5.5 | Switch panel. Slide the LS105GP in from the back, ports to the window, bolt it at U8. |
| P13_U09_router-UPS-panel | router x1 | PETG | 142 | 7.3 | Router + UPS panel. Router in the sleeve, UPS strapped in the cradle, bolt it at U9. |
| P14_frame-top-1U-and-handles | top1U x1, handle x2 | PETG | 101 | 5.5 | Second 1U top side and both handles. |
| P15_frame-cap_1of2 | cap x1 | PETG | 86 | 4.6 | Cap half. |
| P16_frame-cap_2of2 | cap x1 | PETG | 86 | 4.6 | Cap half. Join the halves, screw the cap and handles on: done. |

## 4. Assembly

1. **Inserts.** Use a soldering iron at about 220 °C for PETG. Push each M5 insert in straight until it is flush. Do the test on P01 first: an M5 × 12 should bite and sit flush.
2. **Plinth (U1–2).** Join the two 2U base sides with the three base bars (M5 × 12 into inserts). Check it stands flat.
3. **Pi enclosure (U1–2).**
   - Fit the Pi 5 with the AI HAT+ 2 on its 16 mm header and the kit's spacers. Four M2.5 × 14 countersunk screws go up from under the enclosure floor, through the Pi, into the spacers.
   - Push an M2.5 nut into each of the 4 channels under the adapter pads, until it sits under the slot.
   - Adapter (F), on the **left** of the Pi seen from the front: push its USB-C and micro-HDMI plugs fully into the Pi first, lower it onto the 4 pads, then drive the M2.5 × 6 pan heads down into the nuts. Ports face the front window.
   - Close the lid with 2 × M2.5 × 8 countersunk into the rear posts.
   - Bolt the panel to the rails at U1–2: 4 × M5 × 12 + washers.
4. **Middle of the rack.** Stack the four 3U sides on the plinth (U3–5, then U6–8) and bolt the joints.
5. **B1 dock (U5–7).** Melt the 4 M3 inserts into the dock body. Screw the 2 ears on (M3 × 8 countersunk). Bolt it at U5–7. Stand the B1 in it on its long side, label slot to the front, leaning back.
6. **Switch (U8).**
   - Slide the LS105GP in **from the back**, ports to the front window, until it stops on the face.
   - Optional: turn the 2 M3 set screws in from the top until they just touch the case.
   - Bolt the panel at U8.
7. **Router and UPS (U9).**
   - Slide the router into the left sleeve from the front. Its back end rests on the open tray. Optional set screws as for the switch.
   - Put the UPS in the right cradle, DC-IN end at the front window, and strap it through the floor slots.
   - Bolt the panel at U9.
8. **Top.** Fit the two 1U top sides, then the cap halves and the handles.

## 5. Cabling

- Upstream internet (hotel or home Ethernet, or the router's Wi-Fi hotspot mode) → **router WAN**.
- **Router LAN → switch port 5** (the uplink; ports 1–4 are the PoE+ ports).
- **Pi Ethernet → switch port 1.** The Pi has no PoE HAT, so it simply ignores the PoE; that is how 802.3af/at works.
- Switch ports 2–4: free for PoE cameras, an access point or more Pis.
- Run the cables round the back of the rack. Every unit leaves at least 8 mm behind its plugs inside the 140 mm depth (see the checks).

## 6. Power

- **12 V brick (outside the rack) → UPS DC-IN** through the front window at U9.
- **UPS OUT → adapter (F) screw terminal**, which powers the Pi 5.
- **Router: its own 12 V 1.5 A adapter or a USB-C PD charger**, not the UPS by default. The Pi 5 can draw up to about 2.25 A at 12 V (27 W) on its own, and with the router's 1.5 A that is over the UPS's 3 A. Move the router to the UPS only if the UPS has a second output and you measure the total under 3 A.
- **Switch: its own 53.5 V adapter.** It can't run from the 12 V UPS.
- **B1 printer:** charges over USB-C from a USB charger or the Pi's USB port. It prints over Bluetooth from the NIIMBOT app.
- One power strip at the back feeds the 12 V brick, the router adapter and the switch adapter.

## 7. Real sizes used, with sources

| Device | Size used (W × D × H) | Source |
|---|---|---|
| TP-Link TL-WR1502X | 104 × 90 × 28 mm (older listing 105 × 91.3 × 30 also fits) | https://www.tp-link.com/in/products/details/tl-wr1502x.html |
| TP-Link LS105GP | 99.8 × 98 × 25 mm, 53.5 V 1.31 A adapter | https://tp-link.com/eg/products/details/ls105gp.html and https://www.netxl.com/tp-link/docs/ls105gp-quick-start-guide.pdf |
| Cuzor Mini UPS Pro 12V 3A | about 100–102 × 80 × 28 mm | Cuzor and seller listings (no official drawing) |
| Raspberry Pi 5 | 85 × 56 mm, M2.5 holes 58 × 49 | https://www.raspberrypi.com/documentation/computers/raspberry-pi.html |
| AI HAT+ 2 | about 14 mm tall with heatsink, 16 mm stacking header | https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html |
| Waveshare Pi5 Connector Adapter (F) | 85 × 52.5 mm, holes 58 × 46.5 | https://docs.waveshare.com/Pi5-Connector-Adapter-F |
| NIIMBOT B1 | 132 × 91 × 62 mm | NIIMBOT manual; 293 g per https://www.digitec.ch |

## 8. Not confirmed yet (measure before printing the part)

- **LS105GP port and power-jack sides.** TP-Link doesn't say. The panel assumes ports at the front and the power jack at the back, as in your own tp-linkpoe panel.
- **TL-WR1502X port sides.** The sleeve covers the long sides for its first 45 mm. If a port sits on a long side near the front, tell me and I'll cut a slot.
- **Cuzor UPS:** exact length, which ends carry the plugs, and how many outputs it has.
- **AI HAT+ 2 kit spacer length.** The M2.5 × 14 screw leaves 4.3 mm of thread in the spacer; check your kit's spacers first.
- **B1 USB-C port position.** Not visible in the photos. The dock leaves both ends open, so a cable reaches either place.
