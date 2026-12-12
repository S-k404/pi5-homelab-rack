# Print dimensions: 10-inch slim rack with the screen (round 15, 12 Dec)

Every printed part, measured from the STL files **in the pose it prints in** (the same pose as the 3MFs and the 320 mm plates). Sizes are **X × Y on the bed × Z height**, in mm. Weights are per part, from the part's volume with the walls and infill below (a slicer may differ by about 10 %).

All of it prints in **PLA or PETG** as you like. PETG is listed for the frame, the enclosures and the cover because it takes heat-set inserts and a warm Pi better; PLA works everywhere if the rack stays indoors and out of the sun.

## Settings

| | Layer | Walls | Top / bottom | Infill | Supports |
|---|---|---|---|---|---|
| PETG | 0.2 mm | 4 | 5 / 4 | as in the table (15–35 %) | none |
| PLA | 0.2 mm | 3 | 5 / 4 | as in the table (15–30 %) | none |

- Bed 320 × 320 mm; every plate fits with a 5 mm margin. The biggest single part is a back-cover hood at 280 × 133 mm.
- The only long bridge is the top of the Pi enclosure's back window, 113.5 mm. Its top edge is drawn 1.5 mm high to allow for sag; slow the bridge speed if your printer droops more than that.
- Hole sizes are already set for FDM (M2.5 clearance 2.9, M3 inserts 4.0, M5 inserts as tested on plate P01). Print P01 first.

## Every part

| Part | File | Qty | Material | Size on the bed (X × Y × Z) | Infill | Weight each | Plates |
|---|---|---|---|---|---|---|---|
| Frame side, top 1U | `F1_Frame-Side-Top-1U__x2__PETG` | 2 | PETG | **140.0 × 47.5 × 28.0** | 25 % | 58 g | P01, P15 |
| Frame side, base 2U (4 insert holes for the strip holder) | `F2_Frame-Side-Base-2U__x2__PETG` | 2 | PETG | **140.0 × 106.9 × 40.0** | 25 % | 113 g | P02, P03 |
| Frame base bar | `F3_Frame-Base-Bar__x3__PETG` | 3 | PETG | **223.4 × 15.0 × 13.0** | 30 % | 30 g | P04 |
| Frame side, 3U module | `F4_Frame-Side-3U__x4__PETG` | 4 | PETG | **140.0 × 136.4 × 28.0** | 25 % | 132 g | P05, P06, P10, P11 |
| Frame cap half | `F5_Frame-Cap-Half__x2__PETG` | 2 | PETG | **147.8 × 140.0 × 22.0** | 20 % | 86 g | P16, P17 |
| Frame handle | `F6_Frame-Handle__x2__PETG` | 2 | PETG | **116.0 × 18.0 × 16.0** | 35 % | 22 g | P15 |
| Router + switch panel (U9) | `U09_Router-Switch-Panel_1U__x1__PETG` | 1 | PETG | **254.0 × 43.7 × 95.0** | 20 % | 144 g | P14 |
| 7-inch screen body (U6-8) | `U06-08_Screen-7in-Body_3U__x1__PLA` | 1 | PLA | **214.0 × 130.0 × 30.0** | 15 % | 79 g | P12 |
| Screen clip | `U06-08_Screen-Clip__x4__PLA` | 4 | PLA | **20.0 × 9.0 × 3.0** | 30 % | 1 g | P13 |
| 3U ear (B1 dock and screen) | `Ear_3U_B1-and-screen__x4__PLA` | 4 | PLA | **28.0 × 132.6 × 3.0** | 20 % | 13 g | P07, P13 |
| Pi 5 + UPS enclosure (U4-5) | `U04-05_Pi5-UPS-Enclosure_2U__x1__PETG` | 1 | PETG | **254.0 × 103.0 × 88.1** | 20 % | 216 g | P08 |
| Pi 5 enclosure lid | `U04-05_Pi5-Enclosure-Lid__x1__PETG` | 1 | PETG | **121.5 × 97.7 × 4.5** | 20 % | 29 g | P09 |
| UPS bay blank (optional) | `U04-05_UPS-Bay-Blank__x1__PETG` | 1 | PETG | **103.0 × 80.0 × 28.0** | 15 % | 39 g | P18 |
| B1 dock body (U1-3) | `U01-03_B1-Dock-Body_3U__x1__PLA` | 1 | PLA | **214.0 × 95.0 × 130.0** | 15 % | 137 g | P07 |
| Back cover, lower hood (optional) | `C1_Back-Cover-Lower_U01-03__x1__PETG` | 1 | PETG | **280.0 × 133.1 × 37.4** | 20 % | 183 g | P19 |
| Back cover, middle hood (optional) | `C2_Back-Cover-Middle_U04-06__x1__PETG` | 1 | PETG | **280.0 × 132.9 × 37.4** | 20 % | 158 g | P20 |
| Back cover, upper hood (optional) | `C3_Back-Cover-Upper_U07-09__x1__PETG` | 1 | PETG | **280.0 × 133.1 × 37.4** | 20 % | 185 g | P21 |
| Dust plugs, 4 RJ45 + 2 HDMI (one plate) | `A1_Dust-Plugs_4x-RJ45_2x-HDMI__x1__PETG` | 1 | PETG | **69.0 × 37.5 × 11.0** | 100 % | 7 g | P22 |
| Belkin strip holder (optional) | `A2_Belkin-Strip-Holder_right-side__x1__PETG` | 1 | PETG | **45.0 × 126.0 × 51.5** | 30 % | 69 g | P23 |

Total: about **2,204 g PETG + 270 g PLA**, about **130 h** on 23 plates (P18–P21 are the optional UPS blank and back cover, P23 the optional strip holder: without them about 1,840 g and 98 h). P22 is the dust plugs: print them solid (100 % infill); they're tiny.

## The Pi 5 enclosure (U4–5), the part you asked about

- Outside: 254.0 × 88.1 (2U face) × 103.0 mm deep, printed standing on its face as in the 3MF.
- Pi bay inside: 116.5 mm across × 95.5 mm deep. Seen from the back: **Pi 5 on the right, Waveshare adapter (F) on the left**, plugs lined up.
- Back window: one opening, 113.5 × 20.2 mm, no bar. The adapter's deepest jack is level with the outer back face; nothing sticks out.
- Adapter pads: 4 pads, each with a 2.9 mm wide slot 3 mm long and a 5.3 × 2.6 mm channel underneath for an M2.5 hex nut (5.0 AF × 2.0). The adapter can slide 0 to 3 mm toward the Pi.
- Lid: 121.5 × 97.7 × 4.5 mm, prints top face down.
- Close-up drawing: `4_renders/R7_pi5-enclosure_close-up_from-behind.png`.

## The finished rack

458 mm tall × 280 mm wide (10-inch rack with its ears) × 140 mm deep; 177.4 mm deep with the back cover on.
