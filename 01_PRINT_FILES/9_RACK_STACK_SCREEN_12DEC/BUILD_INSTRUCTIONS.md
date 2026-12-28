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
- **The Pi runs on PoE** from the switch, through the Waveshare adapter (F). Since round 15 the adapter sits on **4 slotted pads with captive M2.5 nuts** (its holes are M2.5). Every cable is listed in section 5.
- **Round 12 (12 Dec, late):** your 0.5 m UGREEN Cat 6 **shielded** cables are checked **to scale** with straight plugs and real bends (`4_renders/R5_side-section_cables-and-cover.png`). All three reach and none touches the screen, but they need **171 mm** of depth, so in the 140 mm frame the plugs and bends stand **31 mm out of the back**. You chose to **keep the 140 mm frame** and unplug the three short cables for travel (section 7). Every screw hole was measured from the print files: the 3U ears now take **M3 button heads** (their countersink left a 0.8 mm edge). New: an optional **blank for the UPS bay**.
- **Round 14 (12 Dec, night):** a printed **back cover** in three hoods (U1–3, U4–6, U7–9). Each is 37.4 mm deep and screws into the free rear rail inserts with 4 × M5 × 12. The inside of its back plate is at 175 mm, **4 mm past the deepest plug and bend (171 mm)**, so the cables can stay plugged in for travel. The power leads drop into two notches in the bottom hood. All renders are new and drawn from scratch: every cable at its **full 0.5 m length** with the stiff plug + boot and 25 mm bends, labelled E1, E2 and E3, with 100 mm scale bars. You need **three** 0.5 m cables (E1, E2, E3); you have two, so one more is needed.
- **Round 15 (12 Dec, late night), from your photo of the adapter (F) on the Pi 5:**
  - **The Pi enclosure was a mirror image.** Seen from the back, a real Pi 5 has its USB-C / micro-HDMI edge, and so the adapter (F), on the **left**. The old case had the adapter on the right. Both boards' screw patterns are symmetric, so it would have screwed together, but the plugs would have faced away from the Pi's sockets. Now the **Pi is on the right and the adapter on the left, seen from the back** (`4_renders/R7_pi5-enclosure_close-up_from-behind.png`). A new check proves the side.
  - **The plugs line up exactly** front to back: the adapter's USB-C and micro-HDMI plugs sit at the same depth as the Pi's sockets (they were 1.55 mm off).
  - **The adapter floats.** Its four inserts are gone. It sits on 4 pads with 3 mm slots and **captive M2.5 nuts** underneath, so it slides to wherever the plugs put it (0 to 3 mm from the Pi) before you tighten it. No strain on the Pi's sockets.
  - **Flush back.** The adapter's deepest jack is level with the outer back face; its other jack is 0.5 mm inside and the Pi's ports 2.4 mm inside. Nothing sticks out of the enclosure.
  - **One clean window.** The bar across the back window is gone (it sat in front of the adapter's HDMI).
  - **The Pi's Ethernet is the jack next to the adapter**, as on every Pi 5. E2 (switch port 4, PoE+) now goes to the adapter on the left and E3 (port 3) to the Pi; both lean the same way, so they never cross.
  - **From your photos:** the router's vent, mode switch and reset are on its left side (seen from the front). The vent's front half sat behind the sleeve wall, so that wall now has **4 vent slots**; set the mode switch before you slide the router in. The UPS has **IN at one end** and **OUT, the button and the light at the other**: IN goes to the back (its one cable), and the button, light and OUT face the front window.
  - **Your cables are UGREEN Cat7 braided 0.5 m** (30 AWG, F/FTP, round). They are thinner than the 6 mm cable the checks use, so every cable check still holds.
  - **Dust plugs** for the empty ports: 4 for RJ45 (switch ports 1 and 2, plus 2 spare) and 2 for HDMI, on plate P22.
- **Round 16 (13 Dec), shorter screw list.** No print file changed: every hole is still there, you just fill fewer of them.
  - **Frame joints:** 2 screws per joint (the front and back bosses), not 3. The two printed alignment keys in each joint keep the sides lined up, so the middle boss stays empty.
  - **Router panel, B1 dock and screen:** 2 rack screws each, on opposite corners. The Pi enclosure keeps all 4, because it carries the UPS.
  - **Back cover:** 2 screws per hood, on opposite corners.
  - **No washers:** the 10 rack screws in the unit slots are flanged button heads instead. The other 32 M5 screws stay plain button heads, because a flange (about 11 to 12 mm across) is too wide for the frame's 10.5 mm counterbores and the cover's 11 mm bores.
  - **Set screws:** none, unless your UPS is the 2.4 cm version (then 2).
  - M5: 42 inserts and 42 screws, down from 60 and 60, and no washers. Only melt an insert where a screw goes.
- **Round 16, Belkin strip holder.** A new part, `A2_Belkin-Strip-Holder_right-side`, holds your Belkin 3-socket strip (Economy Series F9E300) upright on the outside of the rack's **right-hand side (seen from the front), at the back**, sockets facing back and flush with the frame. That is the side where the UPS (P1) and switch (P2) leads come out.
  - It stands on the desk beside the rack (0.3 mm higher than the feet, so the rack still stands on its own feet) and is held upright by 2 × M5 × 12 into inserts in the **2U base side's rear post**.
  - **F2 (2U base side) changed:** it now has 4 insert holes (Ø6.4 × 10) in the outer face of its posts, 2 per post, so either printed copy can carry the holder. They sit in solid post, 8.5 mm from the rail inserts. If you already printed F2, drill the 2 rear ones yourself: Ø6.4 mm, 10 mm deep, 7 mm in from the back face, 33 and 88 mm above the bottom of the feet.
  - The strip size is from the listing you sent: about 135 × 41 mm, with the height taken as 41 mm. The channel is 42 × 42 mm. No lips cover the socket face, so a wide adapter sits right on it.
  - For travel, two zip ties go round the strip through the holder, or you lift the strip out.
  - Check: `3_checks/VERIFICATION_strip-holder_13Dec.txt` (19 PASS). Drawing: `4_renders/R8_belkin-strip-holder.png`.

| U | Unit | Printed parts |
|---|---|---|
| U9 | TP-Link TL-WR1502X router (left) + TP-Link LS105GP PoE switch (right) | `U09_Router-Switch-Panel_1U__x1__PETG` |
| U6–8 | 7-inch HDMI touch screen (Waveshare 7inch HDMI LCD (C) layout) | `U06-08_Screen-7in-Body_3U__x1__PLA` + 2 ears + `U06-08_Screen-Clip__x4__PLA` |
| U4–5 | Raspberry Pi 5 + AI HAT+ 2 + Waveshare adapter (F), Cuzor UPS on its edge beside it | `U04-05_Pi5-UPS-Enclosure_2U__x1__PETG` + `U04-05_Pi5-Enclosure-Lid__x1__PETG` |
| U1–3 | NIIMBOT B1 label printer, standing face out | `U01-03_B1-Dock-Body_3U__x1__PLA` + 2 ears |
| U4–5, optional | blank that fills the UPS bay when the UPS is out | `U04-05_UPS-Bay-Blank__x1__PETG` |
| back, optional | back cover, three hoods (C1 U1–3, C2 U4–6, C3 U7–9) | `C1_Back-Cover-Lower_U01-03__x1__PETG`, `C2_Back-Cover-Middle_U04-06__x1__PETG`, `C3_Back-Cover-Upper_U07-09__x1__PETG` |
| right side, at the back, optional | holder for the Belkin 3-socket strip | `A2_Belkin-Strip-Holder_right-side__x1__PETG` |
| ears | the same 3U ear for the B1 dock and the screen | `Ear_3U_B1-and-screen__x4__PLA` (print 4) |
| frame | side modules, base bars, cap, handles | `F1`…`F6` files (F2 now has 4 insert holes for the strip holder; the rest unchanged) |

File names read: **where it goes \_ what it is \_\_ how many to print \_\_ material**.

Checks: `3_checks/VERIFICATION_screen-stack_12Dec.txt` (59 PASS, 0 FAIL: real device sizes, the rack, every U span, the UPS blank, every data and power cable, the bed), `3_checks/VERIFICATION_cables-to-scale_12Dec.txt` (10 PASS + 2 info: plugs, bends, lengths, clearances, depth), `3_checks/VERIFICATION_fasteners_12Dec.txt` (44 PASS: every round hole measured from the STL files) and `3_checks/VERIFICATION_standard-10in-2U-panels_12Dec.txt` (the Pi case itself: screws, nuts, the adapter's slide, plug line-up, which side is which, flush back, 81 PASS; the enclosure uses that same case, turned 180°), `3_checks/VERIFICATION_back-cover_12Dec.txt` (19 PASS: no clash with the frame, rims on solid post, all 12 screws over inserts, every cable clear, the bed) and `3_checks/VERIFICATION_cables-full-length_12Dec.txt` (11 PASS: E1 laid at its full 0.5 m with a flat loop, every bend 25 mm or more, clear of the other cables and the cover).

Renders, all new (`4_renders/`, true scale, 100 mm black and white scale bars in every view):

- `R1_front-and-back_to-scale.png`: straight-on front and back, every cable labelled.
- `R2_three-quarter-front.png`: 3/4 front with the back cover on.
- `R3_three-quarter-back_cables.png`: 3/4 back, cover off, every cable labelled.
- `R4_back-cover.png`: the cover fitted, and pulled 110 mm back to show the screw towers, ribs and notches.
- `R5_side-section_cables-and-cover.png`: side section with the 140, 171 and 177.4 mm dimensions.
- `R6_in-carry-on-suitcase.png`: packed face down with the cover on and the cables plugged in.
- `R7_pi5-enclosure_close-up_from-behind.png`: the Pi enclosure seen from behind: top view with the lid off, the back window with every jack, and a cut through one adapter pad with its nut and screw.
- `R8_belkin-strip-holder.png`: the strip holder seen from above and from behind, with its screws and the strip.

Every printed part's size and weight: `PRINT_DIMENSIONS.md`.

## 1. Buy first

| Item | Qty | For |
|---|---|---|
| M5 heat-set inserts (Ø6.4 hole, 10 deep) | 44 | 12 frame joints (2 per joint), 4 cap, 4 handles, 6 base bars, 10 unit rack holes (Pi enclosure 4, router panel 2, B1 dock 2, screen 2), 6 back cover (2 per hood), 2 strip holder (rear post of the right-hand 2U base side) |
| M5 × 12 flanged button head (ISO 7380-2) | 10 | unit rack holes only: the flange (about 11 to 12 mm across) covers the 10 × 7 mm slots, so no washers |
| M5 × 12 button head (ISO 7380, plain) | 34 | frame joints, cap, handles, base bars, back cover and strip holder (their counterbores are 10.5 and 11 mm, too narrow for a flange) |
| M3 heat-set inserts (Ø4 hole, 6 deep) | 12 | 4 in the B1 dock, 8 in the screen module (4 ears, 4 clip bosses) |
| M3 × 8 button head (ISO 7380) | 12 | 8 for the ears (B1 dock and screen body), 4 for the screen clips |
| M3 × 10 set screws, only for a 2.4 cm UPS | 0 or 2 | press the UPS against the channel wall if it rattles |
| M2.5 × 14 countersunk (DIN 7991) | 4 | Pi 5 into the AI HAT+ 2 kit's spacers |
| M2.5 hex nuts (DIN 934 / ISO 4032, 5.0 mm across flats, 2.0 mm thick) | 4 | captive under the adapter (F) pads |
| M2.5 × 6 pan head (ISO 7045 or DIN 7985) | 4 | adapter (F) down into the nuts |
| M2.5 × 8 countersunk | 2 | lid |
| 1 mm foam tape | a strip | under the screen's 4 corner tabs |
| Zip ties, up to 4.8 mm wide | 2 | hold the Belkin strip in its holder for travel |
| Your UGREEN Cat 6 shielded patch cables, **0.5 m**, straight plugs | 3 (you have 2: one more) | E1 router to switch, E2 PoE to the adapter (F), E3 switch to the Pi's own Ethernet (section 5) |
| Flat HDMI, 0.5 m | 1 | screen to the adapter (F) HDMI at the back of the Pi unit (route about 0.35–0.4 m, estimate) |
| Micro-USB (USB-A to micro-B), 0.5 m | 1 | screen touch + 5 V power from a Pi USB port at the back |

## 2. Print settings

- **PETG**: 0.2 mm layers, 4 walls, 20 % infill (frame 25 %), no supports.
- **PLA** (B1 dock, screen, ears, clips): 0.2 mm, 3 walls, 15 % infill, no supports.
- Already oriented in the 3MFs: panels face down, the Pi enclosure standing on its floor, the lid top down, the screen body bezel down.
- Bed 320 × 320 with a 5 mm margin. Every plate reads back inside it.

## 3. Print order (18 small plates + 5 optional, about 2,474 g and 130 h with the blank, the back cover and the strip holder)

| Plate | Parts | Material | g | h | After it |
|---|---|---|---|---|---|
| P01_frame-top-1U_TEST | top1U x1 | PETG | 58 | 3.2 | Test plate. Melt an M5 insert into one rail hole and one joint boss; an M5 x 12 should bite and sit flush. Tune temperature here before the big parts. |
| P02_frame-base-2U_1of2 | base2U x1 | PETG | 113 | 5.9 | 2U base side, 1 of 2. Its outer face has 4 small holes at the posts: they take the M5 inserts for the strip holder. |
| P03_frame-base-2U_2of2 | base2U x1 | PETG | 113 | 5.9 | 2U base side, 2 of 2. |
| P04_frame-base-bars | bar x3 | PETG | 90 | 4.9 | Build the plinth: 2 base sides + 3 bars. |
| P05_frame-3U_1of4 | mod3U x1 | PETG | 132 | 6.8 | 3U side, left, for the middle of the rack. |
| P06_frame-3U_2of4 | mod3U x1 | PETG | 132 | 6.8 | 3U side, right. Stack both on the plinth: the rack is now 5U (U1-5). |
| P07_U01-03_B1-dock-and-ears | dock x1, ear x2 | PLA | 162 | 8.5 | B1 dock body and its 2 ears. Inserts in, ears on, bolt it at U1-3, stand the B1 in it. |
| P08_U04-05_pi5-UPS-enclosure | encl x1 | PETG | 216 | 11.0 | Pi + UPS enclosure. Test-fit the Pi 5, AI HAT+ 2, adapter (F) and slide the UPS into its channel. |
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
| P22_dust-plugs_RJ45-and-HDMI | dust plugs x1 plate | PETG | 7 | 0.6 | 4 RJ45 plugs and 2 HDMI plugs, flanges down, 100 % infill. Try one before relying on the rest. |
| P23_belkin-strip-holder | holder x1 | PETG | 69 | 3.7 | Belkin strip holder. The flat face that goes against the rack goes down on the bed, no supports. |

## 4. Assembly

1. **Inserts.** Soldering iron at about 220 °C for PETG, 200 °C for PLA. Test on P01 first: an M5 × 12 should bite and sit flush.
2. **Plinth.** If you'll fit the Belkin strip holder, first melt 2 M5 inserts into the 2 holes in the outer face of the right-hand base side (seen from the front), the ones next to the back. Then join the two 2U base sides with the three base bars (6 × M5).
3. **First 3U sides.** Stack them on the plinth so the 2 keys drop into their slots. Each joint takes **2 × M5 × 12**, in the front and back bosses; leave the middle boss empty. The rack is now U1–5.
4. **B1 dock (U1–3).** 4 M3 inserts in the body, ears on with M3 × 8 button heads, bolt it at U1–3 with **2 flanged M5 × 12** on opposite corners (top left, bottom right), stand the B1 in it face out.
5. **Pi + UPS enclosure (U4–5).** The enclosure is turned round: its **port window is in the back wall**.
   - **Nuts first:** push one M2.5 hex nut into the open end of each of the 4 channels under the adapter pads, flat side down, and slide it along until it sits under the slot. A dab of glue or tape keeps it there if the enclosure is tipped. The channel stops it turning.
   - Pi 5 + AI HAT+ 2 exactly as before (4 × M2.5 × 14 countersunk up through the floor into the HAT kit's spacers). Seen from the back, the Pi is on the **right**.
   - Adapter (F), on the **left** seen from the back: push its USB-C and micro-HDMI plugs fully into the Pi's sockets first, then lower it onto the 4 pads. Let it sit wherever the plugs put it (0 to 3 mm from the Pi), then drive the 4 × **M2.5 × 6 pan heads** down through its holes and the slots into the nuts. Snug, not tight. Its RJ45 and HDMI face the back window, flush. The microSD card faces the slot in the front face.
   - **UPS:** stand it on its long edge and slide it into the right-hand channel **from the back**, the end with the button, light and OUT first (IN stays at the back), until it stops on the 3 mm lip round the front window. Its sockets are at the back, 2 mm proud of the channel. The 2 mm ledges at the top stop it lifting out. Set screws only if it rattles (the 2.4 cm version): 2 through the outer wall.
   - **No UPS?** Slide `U04-05_UPS-Bay-Blank` into the same channel from the back, vents to the front: its plug fills the face window flush, the top ledges hold it down, and the 2 set screws (if you fitted them) press on its side plate. Pull it out with a finger in the slot in its back plate.
   - Lid on (2 × M2.5 × 8), bolt the panel at U4–5 with **all 4 flanged M5 × 12**: it is the heaviest unit, with the UPS in it.
6. **Second 3U sides.** Stack them, 2 × M5 per joint as in step 3. The rack is now U1–8.
7. **Screen (U6–8).** 8 M3 inserts in. Lay the screen face down in the body on 1 mm foam tape, press the 4 clips onto its corner tabs (M3 × 8 button heads), screw the 2 ears on (M3 × 8 button heads), bolt it at U6–8 with **2 flanged M5 × 12** on opposite corners. Plug HDMI and micro-USB into its side sockets before you bolt it, and lead both back along the side.
8. **Router + switch (U9).** Both load from the back with their ports to the back.
   - **Switch** (right, seen from the front): turn it round so its **ports face the back**, slide it in from the back, LED end first, until it stops on the face. Its port end stands about 6 mm proud of the sleeve.
   - **Router** (left): set its mode switch (Hotspot / AP / Router) first, because it ends up against the side of the rack. Then slide it in **from the back**, front first, until it stops on the 2 mm lip round the rounded window. Its ports sit over the open tray behind the sleeve.
   - No set screws needed: the sleeves hold both. The pilot holes are there if one ever rattles.
   - Plug the router-to-switch cable in now (section 5), then bolt the panel at U9 with **2 flanged M5 × 12** on opposite corners.
9. **Top.** 1U top sides (2 × M5 per joint), cap halves (4 × M5), handles (4 × M5).
10. **Cables.** Plug in and dress every cable as in section 5. Tie E1's spare as one flat loop down the back (R3 shows it). Push a dust plug into each empty RJ45 (switch ports 1 and 2), and into the HDMI when the screen is unplugged.
11. **Back cover (fit last).** Melt 6 M5 inserts into the rear rail holes, 2 per hood on opposite corners: the middle hole of the bottom U on the left and of the top U on the right, seen from the back (the hoods show all 4 places; the other 2 stay empty). Drop the lower hood C1 over the power leads so they sit in its two bottom notches, then fit C2 and C3 above it. Each hood takes 2 plain M5 × 12 button heads down its diagonal screw towers with a 3 mm hex key. Nothing touches a cable: the closest is 4 mm away.
12. **Belkin strip holder (optional).** The 2 inserts went into the right-hand base side in step 2. Stand the holder on the desk against that side, flush with the back, and fix it with 2 plain M5 × 12 button heads from inside the empty channel (3 mm hex key). Slide the strip in from the top, sockets facing back, cord down through the slot in the floor (or out of the top, if its cord leaves the other end). Plug in the UPS adapter (P1), the switch's 53.5 V adapter (P2) and the router's USB-C charger (P3). Hold the strip with one hand when you pull a plug out, because the back is open. P3 comes out on the left, so run it along the bottom of the back cover to the holder (about 0.35 m).

## 5. Every cable and how it runs (all at the back)

Checked **to scale** for your UGREEN Cat 6 shielded 0.5 m cables with straight plugs (`3_checks/VERIFICATION_cables-to-scale_12Dec.txt`, `3_checks/VERIFICATION_cables-full-length_12Dec.txt`, `4_renders/R5_side-section_cables-and-cover.png`). UGREEN doesn't publish the plug or bend sizes, so the check uses estimates: **45 mm** of stiff plug + boot straight out of each jack, then bends of at least **25 mm** radius (4 × a 6 mm cable). Colours match the renders.

| Cable | From → to | Length used | Route |
|---|---|---|---|
| **E1** blue | router LAN → switch port 5 (uplink) | shortest path 0.18 m, full 0.5 m drawn | Out of both jacks and bent down the back. Its 0.3 m spare is laid as one flat hairpin loop, down to about 200 mm above the rack floor behind the screen, 12 mm clear of E2. Hold it flat with a velcro tie. |
| **E2** yellow | switch port 4 (PoE+) → adapter (F) RJ45 (left, seen from the back) | about 0.38 m, 122 mm spare | Out of the switch, down the back to about 44 mm above the Pi's jacks, then leaning across above E3 to the adapter. **This powers the Pi.** |
| **E3** orange | switch port 3 → the Pi's own Ethernet (the jack next to the adapter) | about 0.37 m, 133 mm spare | Down the back beside E2, further down to about 22 mm above the jacks, then leaning under E2 to the Pi's jack. Both lean the same way, so they never cross (13 mm apart). **This is the Pi's network.** |
| **P1** red, UPS power cable | wall adapter → UPS DC-IN | 0.19 m inside the rack | Straight back from the UPS, down the right-hand back corner, out low. |
| **P2** red, switch power | 53.5 V adapter → switch DC jack | 0.39 m inside the rack | Down the right-hand back corner, out low. |
| **P3** red, router power | USB-C charger → router USB-C | 0.40 m inside the rack | Down the left-hand back corner, out low. |
| HDMI, flat 0.5 m | adapter (F) HDMI → screen | 0.35–0.4 m (estimate) | Up the back to the screen's side socket, behind the bezel. |
| Micro-USB, 0.5 m | Pi USB → screen touch + 5 V | 0.35–0.4 m (estimate) | With the HDMI. |
| Internet in | upstream → router WAN | – | Down the left-hand back corner with P3. |

Why two Ethernet cables go to the Pi unit: the adapter (F) takes PoE in on its RJ45 and feeds the Pi through its USB-C plug, so E2 powers the Pi. The adapter's 2.5G port only carries data over its 16-pin PCIe cable, and the AI HAT+ 2 already uses the Pi's one PCIe socket, so the Pi's network goes through its own Ethernet port on E3.

- **The screen is not in the way.** It is 30 mm deep at the front of U6–8; the cables pass about 137 mm behind it.
- **The depth is what matters.** The deepest jack (the switch) is 98 mm behind the front rails, so a straight plug + bend reaches **171 mm**. In the 140 mm frame you chose, the plug boots and bends stand **31 mm out of the back**; unplug them for travel (section 7).
- No cable touches a unit, the rack frame or another cable (E1–E2 13 mm apart, E2–E3 13 mm, E1–E3 32 mm). The adapters and chargers stay outside the rack. Switch ports 1–2 stay free.

## 6. Power

- **Pi 5 + AI HAT+ 2:** PoE from switch port 4 over E2, into the adapter (F), which feeds the Pi through its USB-C plug. Nothing else plugs into the Pi or the adapter for power.
- **Switch:** its own 53.5 V adapter (P2). The LS105GP has a 65 W PoE budget on ports 1–4.
- **UPS:** one power cable in (P1), at the back. You may use it to power the rack for a while, or later something else, like the B1 just below it at U1–3. When it's out, the blank fills its bay.
- **Router:** USB-C charger (P3).
- **Screen:** 5 V about 0.5 A from a Pi USB port.
- **B1:** USB-C from a charger or the Pi; prints over Bluetooth.

## 7. Travel: the suitcase

`4_renders/R6_in-carry-on-suitcase.png` shows the rack lying **face down** in a generic carry-on clamshell (about 55 × 40 × 23 cm outside, 51 × 36 × 21 cm inside). Unplug the adapters and chargers and pack them beside the rack. With the strip holder on, the rack is about 332 mm across, which leaves about **28 mm** across: put 2 zip ties round the strip through the holder (front wall holes, side grooves) and coil its cord, or lift the strip out. Lay a foam sheet over the screen glass before you close the case.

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

- **Belkin strip height.** The listing you sent gives about 135 × 41 mm but not the height clearly; the holder takes it as 41 mm (channel 42 × 42). A strip up to 41.5 mm fits; a thinner one still stands in it, and the zip ties pull it against the front wall. Measure it before printing P23.
- **UPS thickness.** Your photo makes it look thicker than the 28 mm in the seller listings. Cuzor lists 10 × 8 × 2.8 cm and the channel is 29.5 × 81.5 mm, so a UPS up to about 29 mm thick fits; measure it before printing P08.
- **Your cable's real plug + boot length.** Measure from where the plug enters the jack to where the cable starts to bend. The check uses 45 mm; each extra mm makes the rack 1 mm deeper.
- **PoE power the adapter (F) can pass to the Pi.** Waveshare lists PoE but not its wattage. If the Pi shows a low-power warning under load, power it from the adapter's USB-C or 7–24 V terminal instead.
- **Switch power jack.** TP-Link's pages and quick start guide don't show where it is. The design assumes it's on the port side, so it ends up at the back too.
- **UPS height on its edge (the 80 mm side).** The channel takes up to about 81.4 mm. This is the tightest fit in the stack.
- **Router port and USB-C positions on its back.** Every LAN position across the back reaches.
- **The Pi's Ethernet end.** Confirmed from your photo and the Pi 5 layout: the jack next to the adapter (F). The enclosure is built that way.
- **Where the adapter's USB-C power socket sits across its edge.** Waveshare's drawing doesn't show it. It isn't used (the Pi runs on PoE), and the window is open along the whole edge.
