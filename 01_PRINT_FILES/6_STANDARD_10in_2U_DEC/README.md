# 6_STANDARD_10in_2U_DEC: panels for any standard 10-inch rack (12 Dec 2026)

2U panels and a Pi 5 case for the December home-lab build, made to the standard 10-inch rack instead of the 9U T0-look rack.
S1 and S2 together take **4U**; the S3 tray with the S4/S5 case is another 2U. They bolt into any rack that follows the 10-inch standard (Jeff Geerling's mini-rack
standard, the same one the 9U rack follows): 254 mm wide, rail holes 236.525 mm apart, 10 × 7 mm slots at 6.35 and
38.10 mm in each U, nothing behind the face wider than the 224 mm gap between the rails.

| File | Qty | Material | Size, mm (W × H × D) | What it holds |
|---|---|---|---|---|
| `S1_Pi5_Stack_2U_10in__x1__PETG.stl` | 1 | PETG black · 20 % | 254 × 88.1 × 112 | Pi 5 + AI HAT+ 2 + Argon 30 mm cooler, Waveshare adapter (F) beside it, ports through the front |
| `S2_Router_UPS_2U_10in__x1__PETG.stl` | 1 | PETG black · 20 % | 254 × 88.1 × 128 | TP-Link TL-WR1502X sleeve (left) + Cuzor Mini UPS Pro cradle (right), seen from the front |
| `S3_Pi5_Case_Tray_2U_10in__x1__PETG.stl` | 1 | PETG black · 20 % | 254 × 88.1 × 109.5 | 2U tray the S4/S5 case screws to (4 × M3), window lined up with the case's ports |
| `S4_Pi5_AI-HAT2_Case_Base__x1__PETG.stl` | 1 | PETG black · 20 % | 139.5 × 46.7 × 100.5 (with tabs) | case base: Pi 5 on M2.5 bosses with the AI HAT+ 2 on its 16 mm header and the Argon 30 mm cooler, adapter (F) on rails beside it |
| `S5_Pi5_AI-HAT2_Case_Lid__x1__PETG.stl` | 1 | PETG black · 20 % | 121.5 × 4.5 × 100.5 | vented lid, 2 × M2.5 screws into the rear posts |

The case also works on its own, off the rack: it's a two-piece case like the 52Pi P33 tall case, made wider for the
adapter (F) and taller for the AI HAT+ 2.

**Plates:** `P1S_plates/PlateS1.3mf`, `PlateS2.3mf` and `PlateS3.3mf`, one panel each, face down, **brim off** (254 mm on the 256 mm
bed). `PlateS4.3mf` has the case base (floor down) and lid (top down) together. Settings in each `_SETTINGS.txt`.

**Measure first** (the checks are on the 3D models):
- the Pi stack's height, and the gap between the Pi and the adapter (F)
- the router's real width and height (sleeve opening 105.5 × 30.5)
- the AI HAT+ 2 with its heatsink: the case leaves 16 mm above the HAT board (its height isn't published)
- the UPS: it goes in long side front to back, so its jacks face the front window and the rear

**Checks:** `../../03_CHECKS/VERIFICATION_standard-10in-2U-panels_12Dec.txt` (52 PASS, including the Slim Cargo 140 mm rack at every 2U position). Source and STEP files:
`../../04_DESIGN_SOURCE/11_Standard_10in_2U_panels_Dec/`.
