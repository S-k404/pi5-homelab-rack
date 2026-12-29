# 6_STANDARD_10in_2U_DEC: panels for any standard 10-inch rack (12 Dec 2026)

> **12 Dec:** replaced by `../8_RACK_STACK_12DEC/` (router on top, then the switch, the B1 printer and the Pi at the bottom). Kept for reference.

> **29 Dec: Pi box corrected.** `S1`, `S3`, `PlateS1` and `PlateS3` were mirror images: the adapter (F) sat on the wrong side of the Pi. Don't print copies saved before 29 Dec. Now it is on the left of the Pi, seen from the front (the port side). Check: `../../03_CHECKS/VERIFICATION_pi-box-left-right_29Dec.txt`. **Still a known fault:** the adapter (F) sits 2.8 mm higher than the Pi on the real boards, but this box holds both at the same height. The newest box, `../14_PI_BOX_WITH_DRAWER`, fixes that (Slim Cargo rack).

2U panels and a 2U Pi 5 rack enclosure for the December home-lab build, made to the standard 10-inch rack instead of the 9U T0-look rack.
Each part is 2U. S1 and S3 both hold the Pi 5, so S2 + S3 is the usual pair (**4U**). They bolt into any rack that follows the 10-inch standard (Jeff Geerling's mini-rack
standard, the same one the 9U rack follows): 254 mm wide, rail holes 236.525 mm apart, 10 × 7 mm slots at 6.35 and
38.10 mm in each U, nothing behind the face wider than the 224 mm gap between the rails.

| File | Qty | Material | Size, mm (W × H × D) | What it holds |
|---|---|---|---|---|
| `S1_Pi5_Stack_2U_10in__x1__PETG.stl` (**not needed**: S3 replaces it; its holes were not updated on 12 Dec) | 0 | PETG black · 20 % | 254 × 88.1 × 112 | Pi 5 + AI HAT+ 2 + Argon 30 mm cooler, Waveshare adapter (F) beside it, ports through the front |
| `S2_Router_UPS_2U_10in__x1__PETG.stl` | 1 | PETG black · 20 % | 254 × 88.1 × 128 | TP-Link TL-WR1502X sleeve (left) + Cuzor Mini UPS Pro cradle (right), seen from the front |
| `S3_Pi5_AI-HAT2_Rack_Enclosure_2U_10in__x1__PETG.stl` | 1 | PETG black · 20 % | 254 × 88.1 × 101 | face and enclosure in one part: Pi 5 on M2.5 bosses, AI HAT+ 2 on its 16 mm header (30 mm left for its heatsink), Argon 30 mm cooler, adapter (F) to the left of the Pi, on four slotted pads with captive M2.5 nuts; ports through the front window, air in through the face above it and out the rear |
| `S4_Pi5_AI-HAT2_Rack_Enclosure_Lid__x1__PETG.stl` | 1 | PETG black · 20 % | 121.5 × 4.5 × 97.7 | vented lid for S3, 2 × M2.5 screws into the rear posts |

**Plates:** `P1S_plates/PlateS1.3mf` and `PlateS2.3mf`, one panel each, face down, **brim off** (254 mm on the 256 mm
bed). `PlateS3.3mf` has the enclosure (floor down, so the rear wall isn't printed as a ceiling) and its lid (top down). Settings in each `_SETTINGS.txt`.

**Measure first** (the checks are on the 3D models):
- the Pi stack's height, and the gap between the Pi and the adapter (F)
- the router's real width and height (sleeve opening 105.5 × 30.5)
- the AI HAT+ 2 with its heatsink: the enclosure leaves 30 mm above the HAT board (its height isn't published)
- the UPS: it goes in long side front to back, so its jacks face the front window and the rear

**Checks:** `../../03_CHECKS/VERIFICATION_standard-10in-2U-panels_12Dec.txt` (81 PASS, including the Slim Cargo 140 mm rack at every 2U position). Source and STEP files:
`../../04_DESIGN_SOURCE/11_Standard_10in_2U_panels_Dec/`.

## Screws (checked 12 Dec, `03_CHECKS/VERIFICATION_standard-10in-2U-panels_12Dec.txt`)
| Where | Screw | Qty | Into |
|---|---|:---:|---|
| S2, S3 to the rack | M5 × 12 button head (ISO 7380) + M5 washer | 4 each | the rails' M5 heat-set inserts (8 mm left in the insert) |
| Pi 5 in S3 | M2.5 × 14 countersunk (DIN 7991) | 4 | from under the floor, through the Pi into the AI HAT+ 2 kit's spacers (4.3 mm of thread) |
| Adapter (F) in S3 | M2.5 × 6 pan head + M2.5 hex nut (DIN 934) | 4 each | the nuts slide into the channels under its pads. Plug the adapter into the Pi first, then tighten |
| S4 lid | M2.5 × 8 countersunk (DIN 7991) | 2 | 2.2 mm pilots in the rear posts (5.5 mm) |
| Router in S2 (optional) | M3 × 10 thumb screw | 2 | 2.5 mm pilots in the sleeve-top bosses |
| UPS in S2 | 20 mm hook-and-loop strap | 1 | the cradle's strap slots |
