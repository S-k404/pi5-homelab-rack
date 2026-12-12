# 6_STANDARD_10in_2U_DEC: panels for any standard 10-inch rack (12 Dec 2026)

Two 2U panels for the December home-lab build, made to the standard 10-inch rack instead of the 9U T0-look rack.
Together they take **4U**. They bolt into any rack that follows the 10-inch standard (Jeff Geerling's mini-rack
standard, the same one the 9U rack follows): 254 mm wide, rail holes 236.525 mm apart, 10 × 7 mm slots at 6.35 and
38.10 mm in each U, nothing behind the face wider than the 224 mm gap between the rails.

| File | Qty | Material | Size, mm (W × H × D) | What it holds |
|---|---|---|---|---|
| `S1_Pi5_Stack_2U_10in__x1__PETG.stl` | 1 | PETG black · 20 % | 254 × 88.1 × 112 | Pi 5 + AI HAT+ 2 + Argon 30 mm cooler, Waveshare adapter (F) beside it, ports through the front |
| `S2_Router_UPS_2U_10in__x1__PETG.stl` | 1 | PETG black · 20 % | 254 × 88.1 × 128 | TP-Link TL-WR1502X sleeve (left) + Cuzor Mini UPS Pro cradle (right), seen from the front |

**Plates:** `P1S_plates/PlateS1.3mf` and `PlateS2.3mf`, one panel each, face down, **brim off** (254 mm on the 256 mm
bed). Settings in each `_SETTINGS.txt`.

**Measure first** (the checks are on the 3D models):
- the Pi stack's height, and the gap between the Pi and the adapter (F)
- the router's real width and height (sleeve opening 105.5 × 30.5)
- the UPS: it goes in long side front to back, so its jacks face the front window and the rear

**Checks:** `../../03_CHECKS/VERIFICATION_standard-10in-2U-panels_12Dec.txt` (23 PASS). Source and STEP files:
`../../04_DESIGN_SOURCE/11_Standard_10in_2U_panels_Dec/`.
