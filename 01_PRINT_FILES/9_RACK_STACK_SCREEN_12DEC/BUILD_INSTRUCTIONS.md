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
- **The Pi runs on PoE** from the switch, through the Waveshare adapter (F), and the adapter now sits on **M2.5 heat-set inserts** (its holes are M2.5; the Printables cases for Waveshare Pi 5 boards use the same). Every cable is listed in section 5.
- **Round 12 (12 Dec, late):** your 0.5 m UGREEN Cat 6 **shielded** cables are checked **to scale** with straight plugs and real bends (`4_renders/R5_side-section_cables-and-cover.png`). All three reach and none touches the screen, but they need **171 mm** of depth, so in the 140 mm frame the plugs and bends stand **31 mm out of the back**. You chose to **keep the 140 mm frame** and unplug the three short cables for travel (section 7). Every screw hole was measured from the print files: the 3U ears now take **M3 button heads** (their countersink left a 0.8 mm edge). New: an optional **blank for the UPS bay**.
- **Round 14 (12 Dec, night):** a printed **back cover** in three hoods (U1–3, U4–6, U7–9). Each is 37.4 mm deep and screws into the free rear rail inserts with 4 × M5 × 12. The inside of its back plate is at 175 mm, **4 mm past the deepest plug and bend (171 mm)**, so the cables can stay plugged in for travel. The power leads drop into two notches in the bottom hood. All renders are new and drawn from scratch: every cable at its **full 0.5 m length** with the stiff plug + boot and 25 mm bends, labelled E1, E2 and E3, with 100 mm scale bars. You need **three** 0.5 m cables (E1, E2, E3); you have two, so one more is needed.

| U | Unit | Printed parts |
|---|---|---|
| U9 | TP-Link TL-WR1502X router (left) + TP-Link LS105GP PoE switch (right) | `U09_Router-Switch-Panel_1U__x1__PETG` |
| U6–8 | 7-inch HDMI touch screen (Waveshare 7inch HDMI LCD (C) layout) | `U06-08_Screen-7in-Body_3U__x1__PLA` + 2 ears + `U06-08_Screen-Clip__x4__PLA` |
| U4–5 | Raspberry Pi 5 + AI HAT+ 2 + Waveshare adapter (F), Cuzor UPS on its edge beside it | `U04-05_Pi5-UPS-Enclosure_2U__x1__PETG` + `U04-05_Pi5-Enclosure-Lid__x1__PETG` |
| U1–3 | NIIMBOT B1 label printer, standing face out | `U01-03_B1-Dock-Body_3U__x1__PLA` + 2 ears |
| U4–5, optional | blank that fills the UPS bay when the UPS is out | `U04-05_UPS-Bay-Blank__x1__PETG` |
| back, optional | back cover, three hoods (C1 U1–3, C2 U4–6, C3 U7–9) | `C1_Back-Cover-Lower_U01-03__x1__PETG`, `C2_Back-Cover-Middle_U04-06__x1__PETG`, `C3_Back-Cover-Upper_U07-09__x1__PETG` |
| ears | the same 3U ear for the B1 dock and the screen | `Ear_3U_B1-and-screen__x4__PLA` (print 4) |
| frame | side modules, base bars, cap, handles | `F1`…`F6` files (unchanged) |

File names read: **where it goes \_ what it is \_\_ how many to print \_\_ material**.

Checks: `3_checks/VERIFICATION_screen-stack_12Dec.txt` (60 PASS, 0 FAIL: real device sizes, the rack, every U span, the UPS blank, every data and power cable, the bed), `3_checks/VERIFICATION_cables-to-scale_12Dec.txt` (11 PASS: plugs, bends, lengths, clearances, depth), `3_checks/VERIFICATION_fasteners_12Dec.txt` (48 PASS: every round hole measured from the STL files) and `3_checks/VERIFICATION_standard-10in-2U-panels_12Dec.txt` (the Pi case itself with the screws and the adapter inserts, 66 PASS; the enclosure uses that same case, turned 180°), `3_checks/VERIFICATION_back-cover_12Dec.txt` (19 PASS: no clash with the frame, rims on solid post, all 12 screws over inserts, every cable clear, the bed) and `3_checks/VERIFICATION_cables-full-length_12Dec.txt` (11 PASS: E1 laid at its full 0.5 m with a flat loop, every bend 25 mm or more, clear of the other cables and the cover).

Renders, all new (`4_renders/`, true scale, 100 mm black and white scale bars in every view):

- `R1_front-and-back_to-scale.png`: straight-on front and back, every cable labelled.
- `R2_three-quarter-front.png`: 3/4 front with the back cover on.
- `R3_three-quarter-back_cables.png`: 3/4 back, cover off, every cable labelled.
- `R4_back-cover.png`: the cover fitted, and pulled 110 mm back to show the screw towers, ribs and notches.
- `R5_side-section_cables-and-cover.png`: side section with the 140, 171 and 177.4 mm dimensions.
- `R6_in-carry-on-suitcase.png`: packed face down with the cover on and the cables plugged in.

## 1. Buy first

| Item | Qty | For |
|---|---|---|
| M5 heat-set inserts (rack rails) | 60 | frame joints, cap, handles, base bars, 4 per unit, and 12 in the rear rails for the back cover |
| M5 × 12 button head (ISO 7380) + washers | 60 + 16 | same (12 of the screws hold the back cover, no washers) |
| M3 heat-set inserts (Ø4 hole, 6 deep) | 12 | 4 in the B1 dock, 8 in the screen module (4 ears, 4 clip bosses) |
| M3 × 8 button head (ISO 7380) | 12 | 8 for the ears (B1 dock and screen body), 4 for the screen clips |
| M3 × 10 set screws, optional | 6 | 2 router, 2 switch, 2 UPS |
| M2.5 × 14 countersunk (DIN 7991) | 4 | Pi 5 into the AI HAT+ 2 kit's spacers |
| M2.5 × 4 heat-set inserts (OD 3.5) | 4 | adapter (F) bosses |
| M2.5 × 6 pan head | 4 | adapter (F) into the inserts |
| M2.5 × 8 countersunk | 2 | lid |
| 1 mm foam tape | a strip | under the screen's 4 corner tabs |
| Your UGREEN Cat 6 shielded patch cables, **0.5 m**, straight plugs | 3 (you have 2: one more) | E1 router to switch, E2 PoE to the adapter (F), E3 switch to the Pi's own Ethernet (section 5) |
| Flat HDMI, 0.5 m | 1 | screen to the adapter (F) HDMI at the back of the Pi unit (route about 0.35–0.4 m, estimate) |
| Micro-USB (USB-A to micro-B), 0.5 m | 1 | screen touch + 5 V power from a Pi USB port at the back |

## 2. Print settings

- **PETG**: 0.2 mm layers, 4 walls, 20 % infill (frame 25 %), no supports.
- **PLA** (B1 dock, screen, ears, clips): 0.2 mm, 3 walls, 15 % infill, no supports.
- Already oriented in the 3MFs: panels face down, the Pi enclosure standing on its floor, the lid top down, the screen body bezel down.
- Bed 320 × 320 with a 5 mm margin. Every plate reads back inside it.

## 3. Print order (17 small plates + 4 optional, about 2,400 g and 126 h with the blank and the back cover)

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
| P18_U04-05_UPS-bay-blank_OPTIONAL | blank x1 | PETG | 39 | 2.2 | Only if the UPS is out. Prints lying on its side plate, no supports. |
| P19_back-cover-lower_U01-03 | C1 x1 | PETG | 183 | 9.4 | Back cover, lower hood. Back plate down, no supports. The two notches in its bottom take the power leads. |
| P20_back-cover-middle_U04-06 | C2 x1 | PETG | 158 | 8.1 | Back cover, middle hood. Back plate down, no supports. |
| P21_back-cover-upper_U07-09 | C3 x1 | PETG | 185 | 9.5 | Back cover, upper hood. Back plate down, no supports. |

## 4. Assembly

1. **Inserts.** Soldering iron at about 220 °C for PETG, 200 °C for PLA. Test on P01 first: an M5 × 12 should bite and sit flush.
2. **Plinth.** Join the two 2U base sides with the three base bars.
3. **First 3U sides.** Stack them on the plinth. The rack is now U1–5.
4. **B1 dock (U1–3).** 4 M3 inserts in the body, ears on with M3 × 8 button heads, bolt it at U1–3, stand the B1 in it face out.
5. **Pi + UPS enclosure (U4–5).** The enclosure is turned round: its **port window is in the back wall**.
   - **Adapter (F) inserts:** melt the 4 M2.5 × 4 inserts into the 4 adapter bosses (3.5 mm holes, 5 deep), flush with the top.
   - Pi 5 + AI HAT+ 2 exactly as before (4 × M2.5 × 14 countersunk up through the floor into the HAT kit's spacers).
   - Adapter (F): push its USB-C and micro-HDMI plugs into the Pi's sockets, drop it onto the 4 bosses and screw it down with 4 × **M2.5 × 6 pan heads** (4.4 mm of thread in each insert). Its RJ45 and HDMI face the back window. The microSD card faces the slot in the front face.
   - **UPS:** stand it on its long edge and slide it into the right-hand channel **from the back**, lights end first, until it stops on the 3 mm lip round the front window. Its sockets are at the back, 2 mm proud of the channel. The 2 mm ledges at the top stop it lifting out. Optional: 2 set screws through the outer wall.
   - **No UPS?** Slide `U04-05_UPS-Bay-Blank` into the same channel from the back, vents to the front: its plug fills the face window flush, the top ledges hold it down, and the 2 set screws (if fitted) press on its side plate. Pull it out with a finger in the slot in its back plate.
   - Lid on (2 × M2.5 × 8), bolt the panel at U4–5. The enclosure hangs on its 4 rack screws, like the other units.
6. **Second 3U sides.** Stack them. The rack is now U1–8.
7. **Screen (U6–8).** 8 M3 inserts in. Lay the screen face down in the body on 1 mm foam tape, press the 4 clips onto its corner tabs (M3 × 8 button heads), screw the 2 ears on (M3 × 8 button heads), bolt it at U6–8. Plug HDMI and micro-USB into its side sockets before you bolt it, and lead both back along the side.
8. **Router + switch (U9).** Both load from the back with their ports to the back.
   - **Switch** (right, seen from the front): turn it round so its **ports face the back**, slide it in from the back, LED end first, until it stops on the face. Its port end stands about 6 mm proud of the sleeve.
   - **Router** (left): slide it in **from the back**, front first, until it stops on the 2 mm lip round the rounded window. Its ports sit over the open tray behind the sleeve.
   - Optional set screws in from the top for both.
   - Plug the router-to-switch cable in now (section 5), then bolt the panel at U9.
9. **Top.** 1U top sides, cap halves, handles.
10. **Cables.** Plug in and dress every cable as in section 5. Tie E1's spare as one flat loop down the back (R3 shows it).
11. **Back cover (fit last).** Melt 12 M5 inserts into the rear rail holes: the middle hole of the bottom and top U of each hood, both sides (the hoods show where). Drop the lower hood C1 over the power leads so they sit in its two bottom notches, then fit C2 and C3 above it. Each hood takes 4 × M5 × 12 button heads down its screw towers with a 3 mm hex key. Nothing touches a cable: the closest is 4 mm away.

## 5. Every cable and how it runs (all at the back)

Checked **to scale** for your UGREEN Cat 6 shielded 0.5 m cables with straight plugs (`3_checks/VERIFICATION_cables-to-scale_12Dec.txt`, `3_checks/VERIFICATION_cables-full-length_12Dec.txt`, `4_renders/R5_side-section_cables-and-cover.png`). UGREEN doesn't publish the plug or bend sizes, so the check uses estimates: **45 mm** of stiff plug + boot straight out of each jack, then bends of at least **25 mm** radius (4 × a 6 mm cable). Colours match the renders.

| Cable | From → to | Length used | Route |
|---|---|---|---|
| **E1** blue | router LAN → switch port 5 (uplink) | shortest path 0.18 m, full 0.5 m drawn | Out of both jacks and bent down the back. Its 0.3 m spare is laid as one flat hairpin loop, down to about 200 mm above the rack floor behind the screen, 12 mm clear of E2. Hold it flat with a velcro tie. |
| **E2** yellow | switch port 4 (PoE+) → adapter (F) RJ45 | about 0.34 m | Out of the switch, one bend, straight down the back, one bend into the adapter. **This powers the Pi.** |
| **E3** orange | switch port 3 → the Pi's own Ethernet | about 0.44 m | Down the back beside E2, under the end of E2 (10 mm clear), then across to the Pi's jack. **This is the Pi's network.** Only about 60 mm spare: the tightest cable. |
| **P1** red, UPS power cable | wall adapter → UPS DC-IN | 0.19 m inside the rack | Straight back from the UPS, down the right-hand back corner, out low. |
| **P2** red, switch power | 53.5 V adapter → switch DC jack | 0.39 m inside the rack | Down the right-hand back corner, out low. |
| **P3** red, router power | USB-C charger → router USB-C | 0.40 m inside the rack | Down the left-hand back corner, out low. |
| HDMI, flat 0.5 m | adapter (F) HDMI → screen | 0.35–0.4 m (estimate) | Up the back to the screen's side socket, behind the bezel. |
| Micro-USB, 0.5 m | Pi USB → screen touch + 5 V | 0.35–0.4 m (estimate) | With the HDMI. |
| Internet in | upstream → router WAN | – | Down the left-hand back corner with P3. |

Why two Ethernet cables go to the Pi unit: the adapter (F) takes PoE in on its RJ45 and feeds the Pi through its USB-C plug, so E2 powers the Pi. The adapter's 2.5G port only carries data over its 16-pin PCIe cable, and the AI HAT+ 2 already uses the Pi's one PCIe socket, so the Pi's network goes through its own Ethernet port on E3.

- **The screen is not in the way.** It is 30 mm deep at the front of U6–8; the cables pass about 137 mm behind it.
- **The depth is what matters.** The deepest jack (the switch) is 98 mm behind the front rails, so a straight plug + bend reaches **171 mm**. In the 140 mm frame you chose, the plug boots and bends stand **31 mm out of the back**; unplug them for travel (section 7).
- No cable touches a unit, the rack frame or another cable (E1–E2 13 mm apart, E2–E3 10 mm). The adapters and chargers stay outside the rack. Switch ports 1–2 stay free.

## 6. Power

- **Pi 5 + AI HAT+ 2:** PoE from switch port 4 over E2, into the adapter (F), which feeds the Pi through its USB-C plug. Nothing else plugs into the Pi or the adapter for power.
- **Switch:** its own 53.5 V adapter (P2). The LS105GP has a 65 W PoE budget on ports 1–4.
- **UPS:** one power cable in (P1), at the back. You may use it to power the rack for a while, or later something else, like the B1 just below it at U1–3. When it's out, the blank fills its bay.
- **Router:** USB-C charger (P3).
- **Screen:** 5 V about 0.5 A from a Pi USB port.
- **B1:** USB-C from a charger or the Pi; prints over Bluetooth.

## 7. Travel: the suitcase

`4_renders/R6_in-carry-on-suitcase.png` shows the rack lying **face down** in a generic carry-on clamshell (about 55 × 40 × 23 cm outside, 51 × 36 × 21 cm inside). Unplug the adapters and chargers and pack them beside the rack. Lay a foam sheet over the screen glass before you close the case.

**With the back cover on (recommended).** The three Ethernet cables and the power leads stay plugged in. The rack is 458 × 280 × about 180 mm (frame 140 + cover 37.4 + the ears), which leaves 52 mm along the length, 80 mm across and about **18 mm** on top for thin foam.

**Without the cover.** The three Ethernet plugs and their bends stand about 31 mm out of the back. For travel:

1. Unplug E1, E2 and E3 at both ends and coil them in a pouch. The power leads stay as they are.
2. The rack is then 458 × 280 × about 153 mm (frame plus the power leads' bends), which leaves about **45 mm** above it in the suitcase for soft foam.
3. Plug them back in as in section 5: blue E1 router to switch port 5, yellow E2 switch port 4 to the adapter (F), orange E3 switch port 3 to the Pi.

Moving or shrinking the screen wouldn't change the depth: the devices behind it set it.

## 8. Real sizes used, with sources

| Device | Size used (W × D × H) | Source |
|---|---|---|
| TP-Link TL-WR1502X | 104 × 90 × 28 mm (older listing 105 × 91.3 × 30 also fits), curved edges, ports on the back | https://www.tp-link.com/in/products/details/tl-wr1502x.html; ports on the back from you |
| TP-Link LS105GP | 99.8 × 98 × 25 mm, 53.5 V adapter (loaded turned round, ports to the back) | https://tp-link.com/eg/products/details/ls105gp.html |
| Waveshare Pi5 Connector Adapter (F) | 86 × 52.5 mm, holes 58 × 46.5 measured Ø2.84–2.97 (M2.5), PoE on its RJ45 | https://www.waveshare.com/pi5-connector-adapter-f.htm; holes from its drawing (`06_WALL_FRAME_Waveshare_F/checks/DIMENSIONS_adapter_F.txt`) |
| Cuzor Mini UPS Pro 12V 3A | about 102 × 80 × 28 mm, here on its 80 mm side | Cuzor and seller listings (no official drawing) |
| 7-inch screen | Waveshare 7inch HDMI LCD (C) model | `04_DESIGN_SOURCE/3_Display_7in_3U` |
| Raspberry Pi 5, AI HAT+ 2, adapter (F), NIIMBOT B1 | as in the first 12 Dec stack | `../8_RACK_STACK_12DEC/BUILD_INSTRUCTIONS.md` |

## 9. Not confirmed yet (measure before printing that part)

- **Your cable's real plug + boot length.** Measure from where the plug enters the jack to where the cable starts to bend. The check uses 45 mm; each extra mm makes the rack 1 mm deeper.
- **PoE power the adapter (F) can pass to the Pi.** Waveshare lists PoE but not its wattage. If the Pi shows a low-power warning under load, power it from the adapter's USB-C or 7–24 V terminal instead.
- **Switch power jack.** TP-Link's pages and quick start guide don't show where it is. The design assumes it's on the port side, so it ends up at the back too.
- **UPS height on its edge (the 80 mm side).** The channel takes up to about 81.4 mm. This is the tightest fit in the stack.
- **Router port and USB-C positions on its back.** Every LAN position across the back reaches.
- **Which end of the Pi's port row has the Ethernet jack.** Both ends are checked and fit.
- **Adapter (F) inserts.** The holes are 3.5 mm for M2.5 × 4 inserts that ask for a 3.2–3.6 mm hole. If your insert's listing asks for a 4 mm hole, drill the four holes out to 4.0 mm; the 7 mm bosses still leave a 1.5 mm wall.
