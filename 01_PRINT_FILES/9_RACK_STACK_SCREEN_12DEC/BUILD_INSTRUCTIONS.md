# Build instructions: 10-inch slim rack with the screen (12 Dec, second stack)

This replaces the first 12 Dec stack in `../8_RACK_STACK_12DEC`. What changed:

- The **router and the switch share one 1U panel** at the top, side by side, so the **7-inch screen fits** again.
- The **UPS stands on its edge beside the Pi**, inside the Pi enclosure's own 2U panel.
- The **router loads from the back**. Its curved edges sit behind a rounded window, and its rear ports stay reachable over an open tray.
- The **Pi sits in the middle (U4–5)**, right under the screen, so both of your **0.5 m Ethernet cables** reach neatly.
- **Every cable leaves at the back** (round of 12 Dec, evening). The front shows only the faces, the screen, the lights and the microSD slot:
  - the **switch goes in turned round**, ports to the back;
  - the **Pi enclosure is turned round**: its port window is in the back wall, and the face is closed and vented, with the microSD slot reachable from the front;
  - the **UPS sockets face the back**; its lights show through the window in the face.

| U | Unit | Printed parts |
|---|---|---|
| U9 | TP-Link TL-WR1502X router (left) + TP-Link LS105GP PoE switch (right) | `U09_Router-Switch-Panel_1U__x1__PETG` |
| U6–8 | 7-inch HDMI touch screen (Waveshare 7inch HDMI LCD (C) layout) | `U06-08_Screen-7in-Body_3U__x1__PLA` + 2 ears + `U06-08_Screen-Clip__x4__PLA` |
| U4–5 | Raspberry Pi 5 + AI HAT+ 2 + Waveshare adapter (F), Cuzor UPS on its edge beside it | `U04-05_Pi5-UPS-Enclosure_2U__x1__PETG` + `U04-05_Pi5-Enclosure-Lid__x1__PETG` |
| U1–3 | NIIMBOT B1 label printer, standing face out | `U01-03_B1-Dock-Body_3U__x1__PLA` + 2 ears |
| ears | the same 3U ear for the B1 dock and the screen | `Ear_3U_B1-and-screen__x4__PLA` (print 4) |
| frame | side modules, base bars, cap, handles | `F1`…`F6` files (unchanged) |

File names read: **where it goes \_ what it is \_\_ how many to print \_\_ material**.

Checks: `3_checks/VERIFICATION_screen-stack_12Dec.txt` (50 PASS, 0 FAIL: real device sizes, the rack, every U span, the back cable runs, the bed) and `3_checks/VERIFICATION_standard-10in-2U-panels_12Dec.txt` (the Pi case itself, 66 PASS; the enclosure uses that same case, turned 180°).

Renders: `4_renders/` (front and back views with the cables, 3/4 view, back 3/4 view, the rack packed face down in a carry-on suitcase).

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
| Flat HDMI, 0.5 m | 1 | screen to the adapter (F) HDMI at the back of the Pi unit (route about 0.35–0.4 m, estimate) |
| Micro-USB (USB-A to micro-B), 0.5 m | 1 | screen touch + 5 V power from a Pi USB port at the back |
| Short 12 V DC lead (5.5 × 2.1) | 1 | UPS OUT to the adapter (F) screw terminal |

## 2. Print settings

- **PETG**: 0.2 mm layers, 4 walls, 20 % infill (frame 25 %), no supports.
- **PLA** (B1 dock, screen, ears, clips): 0.2 mm, 3 walls, 15 % infill, no supports.
- Already oriented in the 3MFs: panels face down, the Pi enclosure standing on its floor, the lid top down, the screen body bezel down.
- Bed 320 × 320 with a 5 mm margin. Every plate reads back inside it.

## 3. Print order (17 small plates, about 1,835 g and 97 h)

| Plate | Parts | Material | g | h | After it |
|---|---|---|---|---|---|
| P01_frame-top-1U_TEST | top1U x1 | PETG | 58 | 3.2 | Test plate. Melt an M5 insert into one rail hole and one joint boss; an M5 x 12 should bite and sit flush. Tune temperature here before the big parts. |
| P02_frame-base-2U_1of2 | base2U x1 | PETG | 113 | 5.9 | 2U base side, 1 of 2. |
| P03_frame-base-2U_2of2 | base2U x1 | PETG | 113 | 5.9 | 2U base side, 2 of 2. |
| P04_frame-base-bars | bar x3 | PETG | 90 | 4.9 | Build the plinth: 2 base sides + 3 bars. |
| P05_frame-3U_1of4 | mod3U x1 | PETG | 132 | 6.8 | 3U side, left, for the middle of the rack. |
| P06_frame-3U_2of4 | mod3U x1 | PETG | 132 | 6.8 | 3U side, right. Stack both on the plinth: the rack is now 5U (U1-5). |
| P07_U01-03_B1-dock-and-ears | dock x1, ear x2 | PLA | 162 | 8.5 | B1 dock body and its 2 ears. Inserts in, ears on, bolt it at U1-3, stand the B1 in it. |
| P08_U04-05_pi5-UPS-enclosure | encl x1 | PETG | 218 | 11.2 | Pi + UPS enclosure. Test-fit the Pi 5, AI HAT+ 2, adapter (F) and slide the UPS into its channel. |
| P09_U04-05_pi5-lid | lid x1 | PETG | 29 | 1.7 | Lid. Close the enclosure and bolt it at U4-5. |
| P10_frame-3U_3of4 | mod3U x1 | PETG | 132 | 6.8 | 3U side, left, for the top. |
| P11_frame-3U_4of4 | mod3U x1 | PETG | 132 | 6.8 | 3U side, right. Stack both: the rack is now 8U. |
| P12_U06-08_screen-body | screen x1 | PLA | 79 | 4.2 | Screen body, bezel face down on the plate. |
| P13_U06-08_screen-ears-and-clips | ear x2, clip x4 | PLA | 28 | 2.0 | Screen ears x2 and clips x4. Inserts in, clip the screen in, ears on, bolt it at U6-8. |
| P14_U09_router-switch-panel | panel x1 | PETG | 144 | 7.4 | Router + switch panel, face down. Slide both in from the back, ports to the back, bolt it at U9. |
| P15_frame-top-1U-and-handles | top1U x1, handle x2 | PETG | 101 | 5.5 | Second 1U top side and both handles. |
| P16_frame-cap_1of2 | cap x1 | PETG | 86 | 4.6 | Cap half. |
| P17_frame-cap_2of2 | cap x1 | PETG | 86 | 4.6 | Cap half. Join the halves, screw the cap and handles on: done. |

## 4. Assembly

1. **Inserts.** Soldering iron at about 220 °C for PETG, 200 °C for PLA. Test on P01 first: an M5 × 12 should bite and sit flush.
2. **Plinth.** Join the two 2U base sides with the three base bars.
3. **First 3U sides.** Stack them on the plinth. The rack is now U1–5.
4. **B1 dock (U1–3).** 4 M3 inserts in the body, ears on with M3 × 8 countersunk, bolt it at U1–3, stand the B1 in it face out.
5. **Pi + UPS enclosure (U4–5).** The enclosure is turned round: its **port window is in the back wall**.
   - Pi 5 + AI HAT+ 2 + adapter (F) exactly as before (4 × M2.5 × 14 up through the floor into the spacers, 4 × M2.5 × 8 into the adapter bosses), with their USB, Ethernet, HDMI and USB-C ports to the back window. The microSD card now faces the slot in the front face.
   - **UPS:** stand it on its long edge and slide it into the right-hand channel **from the back**, lights end first, until it stops on the 3 mm lip round the front window. Its DC-IN and OUT sockets are at the back, 2 mm proud of the channel. The 2 mm ledges at the top stop it lifting out. Optional: 2 set screws through the outer wall.
   - UPS OUT → adapter (F) power input, right next to it at the back.
   - Lid on (2 × M2.5 × 8), bolt the panel at U4–5. The enclosure hangs on its 4 rack screws, like the other units.
6. **Second 3U sides.** Stack them. The rack is now U1–8.
7. **Screen (U6–8).** 8 M3 inserts in. Lay the screen face down in the body on 1 mm foam tape, press the 4 clips onto its corner tabs (M3 × 8 button heads), screw the 2 ears on (M3 × 8 countersunk), bolt it at U6–8. Plug HDMI and micro-USB into its side sockets before you bolt it, and lead both back along the side.
8. **Router + switch (U9).** Both load from the back with their ports to the back.
   - **Switch** (right, seen from the front): turn it round so its **ports face the back**, slide it in from the back, LED end first, until it stops on the face. Its port end stands about 6 mm proud of the sleeve.
   - **Router** (left): slide it in **from the back**, front first, until it stops on the 2 mm lip round the rounded window. Its ports sit over the open tray behind the sleeve.
   - Optional set screws in from the top for both.
   - Plug the router-to-switch cable in now (section 5), then bolt the panel at U9.
9. **Top.** 1U top sides, cap halves, handles.

## 5. Cabling with your 0.5 m cables (all at the back)

Estimates from the product photos, with 38 mm for each plug and its boot (`VERIFICATION_screen-stack_12Dec.txt`):

- **Router → switch, about 0.11–0.19 m direct.** Router LAN on its back → straight across behind the panel → **switch port 5** (uplink) on the switch's back. Loop the spare 0.3–0.4 m neatly behind the router with a velcro tie.
- **Switch → Pi, about 0.35–0.38 m.** Switch port 4 → down the back of the rack, behind the screen → the Pi's Ethernet in the back window of the enclosure. Both ends of the Pi's port row were checked.
- The plugs end at about 136–140 mm, inside the 140 mm rack depth. The bends just behind them may stand a few mm proud.
- No cable touches a unit or the rack frame.
- Upstream internet → **router WAN** (also on its back).
- Switch ports 1–3 stay free for PoE cameras or an access point.
- HDMI and micro-USB from the screen's side sockets go back along the side to the Pi unit just below, about 0.35–0.4 m each (estimate).

## 6. Power

- **12 V brick → UPS DC-IN** at the back of U4–5.
- **UPS OUT → adapter (F)** at the back, which powers the Pi 5.
- **Router:** its own adapter or a USB-C PD charger, not the UPS (Pi up to about 27 W + router would be over the UPS's 3 A).
- **Switch:** its own 53.5 V adapter, at the back (its jack is assumed to be on the port side; see section 9).
- **Screen:** 5 V about 0.5 A from a Pi USB port.
- **B1:** USB-C from a charger or the Pi; prints over Bluetooth.

## 7. Travel: the suitcase

`4_renders/R4_in-carry-on-suitcase.png` shows the rack lying **face down** in a generic carry-on clamshell (about 55 × 40 × 23 cm outside, 51 × 36 × 21 cm inside). The plugs are all at the back now, so the flat front goes on the foam and the plugs point up. The rack with its back plugs is 458 × 280 × 143 mm, so on 12 mm of foam it leaves 52 mm along the length, 80 mm across and 55 mm above the plugs for soft foam. Lay a foam sheet over the screen glass before you close the case.

## 8. Real sizes used, with sources

| Device | Size used (W × D × H) | Source |
|---|---|---|
| TP-Link TL-WR1502X | 104 × 90 × 28 mm (older listing 105 × 91.3 × 30 also fits), curved edges, ports on the back | https://www.tp-link.com/in/products/details/tl-wr1502x.html; ports on the back from you |
| TP-Link LS105GP | 99.8 × 98 × 25 mm, 53.5 V adapter (loaded turned round, ports to the back) | https://tp-link.com/eg/products/details/ls105gp.html |
| Cuzor Mini UPS Pro 12V 3A | about 102 × 80 × 28 mm, here on its 80 mm side | Cuzor and seller listings (no official drawing) |
| 7-inch screen | Waveshare 7inch HDMI LCD (C) model | `04_DESIGN_SOURCE/3_Display_7in_3U` |
| Raspberry Pi 5, AI HAT+ 2, adapter (F), NIIMBOT B1 | as in the first 12 Dec stack | `../8_RACK_STACK_12DEC/BUILD_INSTRUCTIONS.md` |

## 9. Not confirmed yet (measure before printing that part)

- **Switch power jack.** TP-Link's pages and quick start guide don't show where it is. The design assumes it's on the port side, so it ends up at the back too. If it's on the LED side, it would face the front window.
- **UPS height on its edge (the 80 mm side).** The channel takes up to about 81.4 mm. This is the tightest fit in the stack.
- **Where the UPS's DC-IN and OUT sockets are.** The design assumes they're on one end and the lights on the other.
- **Router port positions on its back.** Every position across the back reaches with room to spare.
- **Which end of the Pi's port row has the Ethernet jack.** Both ends are checked and fit.
