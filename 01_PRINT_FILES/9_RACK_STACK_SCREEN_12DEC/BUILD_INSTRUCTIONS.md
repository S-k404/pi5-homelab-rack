# Build instructions: 10-inch slim rack with the screen (12 Dec, second stack)

This replaces the first 12 Dec stack in `../8_RACK_STACK_12DEC`. What changed:

- The **router and the switch share one 1U panel** at the top, side by side, so the **7-inch screen fits** again.
- The **UPS stands on its edge beside the Pi**, inside the Pi enclosure's own 2U panel.
- The **router loads from the back**. Its curved edges sit behind a rounded window, and its rear ports stay reachable over an open tray.
- The **Pi sits in the middle (U4–5)**, right under the screen, so both of your **0.5 m Ethernet cables** reach neatly. With the Pi at the bottom, the switch-to-Pi cable needs about 0.51–0.54 m (see section 5).

| U | Unit | Printed parts |
|---|---|---|
| U9 | TP-Link TL-WR1502X router (left) + TP-Link LS105GP PoE switch (right) | `U09_Router-Switch-Panel_1U__x1__PETG` |
| U6–8 | 7-inch HDMI touch screen (Waveshare 7inch HDMI LCD (C) layout) | `U06-08_Screen-7in-Body_3U__x1__PLA` + 2 ears + `U06-08_Screen-Clip__x4__PLA` |
| U4–5 | Raspberry Pi 5 + AI HAT+ 2 + Waveshare adapter (F), Cuzor UPS on its edge beside it | `U04-05_Pi5-UPS-Enclosure_2U__x1__PETG` + `U04-05_Pi5-Enclosure-Lid__x1__PETG` |
| U1–3 | NIIMBOT B1 label printer, standing face out | `U01-03_B1-Dock-Body_3U__x1__PLA` + 2 ears |
| ears | the same 3U ear for the B1 dock and the screen | `Ear_3U_B1-and-screen__x4__PLA` (print 4) |
| frame | side modules, base bars, cap, handles | `F1`…`F6` files (unchanged) |

File names read: **where it goes \_ what it is \_\_ how many to print \_\_ material**.

Checks: `3_checks/VERIFICATION_screen-stack_12Dec.txt` (51 PASS, 0 FAIL: real device sizes, the rack, every U span, both layouts, the cables, the bed) and `3_checks/VERIFICATION_standard-10in-2U-panels_12Dec.txt` (the Pi side of the enclosure, unchanged, 66 PASS).

Renders: `4_renders/` (front view of both layouts with the cables, 3/4 view, back view, the rack packed in a carry-on suitcase).

## 1. Buy first

| Item | Qty | For |
|---|---|---|
| M5 heat-set inserts (rack rails) | 48 | frame joints, cap, handles, base bars, and 4 per unit |
| M5 × 12 button head (ISO 7380) + washers | 48 + 16 | same |
| M3 heat-set inserts (Ø4 hole, 6 deep) | 12 | 4 in the B1 dock, 8 in the screen module (4 ears, 4 clip bosses) |
| M3 × 8 countersunk | 8 | ears to the B1 dock and to the screen body |
| M3 × 8 button head | 4 | screen clips |
| M3 × 10 set screws, optional | 6 | 2 router, 2 switch, 2 UPS |
| M2.5 × 14 countersunk (DIN 7991) | 4 | Pi 5 into the AI HAT+ 2 kit's spacers |
| M2.5 × 8 pan head | 4 | adapter (F) |
| M2.5 × 8 countersunk | 2 | lid |
| 1 mm foam tape | a strip | under the screen's 4 corner tabs |
| Flat Cat6 patch cables, **0.5 m** (you have these) | 2 | router to switch, switch to Pi |
| Flat HDMI, 0.5 m | 1 | screen to the adapter (F) HDMI, right under it now (route about 0.3 m, estimate) |
| Micro-USB (USB-A to micro-B), 0.5–1 m | 1 | screen touch + 5 V power from a Pi USB port |
| Short 12 V DC lead (5.5 × 2.1) | 1 | UPS OUT to the adapter (F) screw terminal |

## 2. Print settings

- **PETG**: 0.2 mm layers, 4 walls, 20 % infill (frame 25 %), no supports.
- **PLA** (B1 dock, screen, ears, clips): 0.2 mm, 3 walls, 15 % infill, no supports.
- Already oriented in the 3MFs: panels face down, the Pi enclosure standing on its floor, the lid top down, the screen body bezel down.
- Bed 320 × 320 with a 5 mm margin. Every plate reads back inside it.

## 3. Print order (17 small plates, about 1,844 g and 97 h)

| Plate | Parts | Material | g | h | After it |
|---|---|---|---|---|---|
| P01_frame-top-1U_TEST | top1U x1 | PETG | 58 | 3.2 | Test plate. Melt an M5 insert into one rail hole and one joint boss; an M5 x 12 should bite and sit flush. Tune temperature here before the big parts. |
| P02_frame-base-2U_1of2 | base2U x1 | PETG | 113 | 5.9 | 2U base side, 1 of 2. |
| P03_frame-base-2U_2of2 | base2U x1 | PETG | 113 | 5.9 | 2U base side, 2 of 2. |
| P04_frame-base-bars | bar x3 | PETG | 90 | 4.9 | Build the plinth: 2 base sides + 3 bars. |
| P05_frame-3U_1of4 | mod3U x1 | PETG | 132 | 6.8 | 3U side, left, for the middle of the rack. |
| P06_frame-3U_2of4 | mod3U x1 | PETG | 132 | 6.8 | 3U side, right. Stack both on the plinth: the rack is now 5U (U1-5). |
| P07_U01-03_B1-dock-and-ears | dock x1, ear x2 | PLA | 162 | 8.5 | B1 dock body and its 2 ears. Inserts in, ears on, bolt it at U1-3, stand the B1 in it. |
| P08_U04-05_pi5-UPS-enclosure | encl x1 | PETG | 221 | 11.3 | Pi + UPS enclosure. Test-fit the Pi 5, AI HAT+ 2, adapter (F) and slide the UPS into its channel. |
| P09_U04-05_pi5-lid | lid x1 | PETG | 29 | 1.7 | Lid. Close the enclosure and bolt it at U4-5. |
| P10_frame-3U_3of4 | mod3U x1 | PETG | 132 | 6.8 | 3U side, left, for the top. |
| P11_frame-3U_4of4 | mod3U x1 | PETG | 132 | 6.8 | 3U side, right. Stack both: the rack is now 8U. |
| P12_U06-08_screen-body | screen x1 | PLA | 79 | 4.2 | Screen body, bezel face down on the plate. |
| P13_U06-08_screen-ears-and-clips | ear x2, clip x4 | PLA | 28 | 2.0 | Screen ears x2 and clips x4. Inserts in, clip the screen in, ears on, bolt it at U6-8. |
| P14_U09_router-switch-panel | panel x1 | PETG | 150 | 7.8 | Router + switch panel, face down. Slide both in from the back, bolt it at U9. |
| P15_frame-top-1U-and-handles | top1U x1, handle x2 | PETG | 101 | 5.5 | Second 1U top side and both handles. |
| P16_frame-cap_1of2 | cap x1 | PETG | 86 | 4.6 | Cap half. |
| P17_frame-cap_2of2 | cap x1 | PETG | 86 | 4.6 | Cap half. Join the halves, screw the cap and handles on: done. |

## 4. Assembly

1. **Inserts.** Soldering iron at about 220 °C for PETG, 200 °C for PLA. Test on P01 first: an M5 × 12 should bite and sit flush.
2. **Plinth.** Join the two 2U base sides with the three base bars.
3. **First 3U sides.** Stack them on the plinth. The rack is now U1–5.
4. **B1 dock (U1–3).** 4 M3 inserts in the body, ears on with M3 × 8 countersunk, bolt it at U1–3, stand the B1 in it face out.
5. **Pi + UPS enclosure (U4–5).**
   - Pi 5 + AI HAT+ 2 + adapter (F) exactly as before (4 × M2.5 × 14 up through the floor into the spacers, 4 × M2.5 × 8 into the adapter bosses).
   - **UPS:** stand it on its long edge and slide it into the right-hand channel **from the back**, DC-IN end to the front window, until it stops on the face. The 2 mm ledges at the top stop it lifting out. Optional: 2 set screws through the outer wall.
   - Run the 12 V lead from UPS OUT out of the open back of the channel and into the back of the enclosure, to the adapter (F) screw terminal.
   - Lid on (2 × M2.5 × 8), bolt the panel at U4–5. The enclosure hangs on its 4 rack screws, like the other units.
6. **Second 3U sides.** Stack them. The rack is now U1–8.
7. **Screen (U6–8).** 8 M3 inserts in. Lay the screen face down in the body on 1 mm foam tape, press the 4 clips onto its corner tabs (M3 × 8 button heads), screw the 2 ears on (M3 × 8 countersunk), bolt it at U6–8. Plug HDMI and micro-USB into its side sockets before you bolt it.
8. **Router + switch (U9).**
   - **Switch** (right, seen from the front): slide it in from the back, ports to the window, until it stops on the face.
   - **Router** (left): slide it in **from the back**, front first, until it stops on the 2 mm lip round the rounded window. Its back end, with the ports, sits over the open tray behind the sleeve.
   - Optional set screws in from the top for both.
   - Plug the router-to-switch cable in now (section 5), then bolt the panel at U9.
9. **Top.** 1U top sides, cap halves, handles.

## 5. Cabling with your 0.5 m cables

Estimates from the product photos, with 38 mm for each plug and its boot (`VERIFICATION_screen-stack_12Dec.txt`):

- **Router → switch, about 0.41 m.** Router LAN on its back → straight back out of the plug → right, behind the switch → forward along the top of the switch → down through the **notch at the top of the panel**, above the switch window → **switch port 5** (uplink). It stays inside the 140 mm depth: the plug ends at 128 mm.
- **Switch → Pi, about 0.37–0.41 m** with the Pi at U4–5: switch port 4 → down the right-hand edge, over the screen bezel (not the glass) → across to the Pi's Ethernet in the enclosure window.
  - With the Pi at the bottom (U1–2) the same neat route is **0.51–0.54 m**, too long. A straight diagonal across the screen and printer fronts would be 0.43–0.44 m.
- Upstream internet → **router WAN** (also on its back).
- Switch ports 1–3 stay free for PoE cameras or an access point.
- HDMI and micro-USB from the screen's side sockets go down the side, behind the bezel, to the Pi unit just below.

## 6. Power

- **12 V brick → UPS DC-IN** through the front window at U4–5.
- **UPS OUT → adapter (F) screw terminal**, which powers the Pi 5.
- **Router:** its own adapter or a USB-C PD charger, not the UPS (Pi up to about 27 W + router would be over the UPS's 3 A).
- **Switch:** its own 53.5 V adapter.
- **Screen:** 5 V about 0.5 A from a Pi USB port.
- **B1:** USB-C from a charger or the Pi; prints over Bluetooth.

## 7. Travel: the suitcase

`4_renders/R4_in-carry-on-suitcase.png` shows the rack lying **on its back** in a generic carry-on clamshell (about 55 × 40 × 23 cm outside, 51 × 36 × 21 cm inside). The rack with its front plugs is 458 × 280 × 186 mm, so on 12 mm of foam it leaves 52 mm along the length, 80 mm across and 12 mm under the shut lid for soft foam. It lies across both halves of the case, not in one half. Pack it on its back so the weight goes into the panels' faces, not the screws.

## 8. Real sizes used, with sources

| Device | Size used (W × D × H) | Source |
|---|---|---|
| TP-Link TL-WR1502X | 104 × 90 × 28 mm (older listing 105 × 91.3 × 30 also fits), curved edges, ports on the back | https://www.tp-link.com/in/products/details/tl-wr1502x.html; ports on the back from you |
| TP-Link LS105GP | 99.8 × 98 × 25 mm, 53.5 V adapter | https://tp-link.com/eg/products/details/ls105gp.html |
| Cuzor Mini UPS Pro 12V 3A | about 102 × 80 × 28 mm, here on its 80 mm side | Cuzor and seller listings (no official drawing) |
| 7-inch screen | Waveshare 7inch HDMI LCD (C) model | `04_DESIGN_SOURCE/3_Display_7in_3U` |
| Raspberry Pi 5, AI HAT+ 2, adapter (F), NIIMBOT B1 | as in the first 12 Dec stack | `../8_RACK_STACK_12DEC/BUILD_INSTRUCTIONS.md` |

## 9. Not confirmed yet (measure before printing that part)

- **UPS height on its edge (the 80 mm side).** The channel takes up to about 81.4 mm. This is the tightest fit in the stack.
- **Router port positions on its back.** The cable length assumes the LAN port is right of centre (seen from the front). At its far left end it adds about 55 mm, about 0.47 m, still under 0.5 m.
- **Switch ports at the front**, as in your tp-linkpoe panel.
- **Which end of the Pi's port row has the Ethernet jack** in the enclosure window. Both ends are checked and fit with the Pi at U4–5.
- **Where the UPS's DC-IN and OUT sockets are.** The front window shows its whole front end.
