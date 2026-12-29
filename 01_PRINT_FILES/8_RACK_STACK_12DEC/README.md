# Rack stack, 12 Dec: router on top, switch, B1 printer, Pi at the bottom

> **Replaced** by `../9_RACK_STACK_SCREEN_12DEC` (router + switch side by side so the screen fits, UPS beside the Pi). Kept for reference.

> **29 Dec: Pi box corrected.** `U01-02_Pi5-Enclosure_2U`, its lid and plates P05 and P06 are new: the old box was a mirror image, with the adapter (F) on the wrong side of the Pi. Don't print copies saved before 29 Dec. **Still a known fault:** the adapter (F) sits 2.8 mm higher than the Pi on the real boards, but this box holds both at the same height. The newest box, `../14_PI_BOX_WITH_DRAWER`, fixes that (Slim Cargo rack).

This folder is the current set. Start with **BUILD_INSTRUCTIONS.md**. Older folders (5_, 6_, 7_) are kept for reference.

![stack](4_preview/rack-stack_front-and-side_12Dec.png)

## Files

Names read: **where it goes _ what it is __ how many to print __ material**. `F` = frame.

| File | Print | Size (mm) |
|---|---|---|
| `1_STL_parts/F1_Frame-Side-Top-1U__x2__PETG.stl` | x2 | 140.0 x 47.5 x 28.0 |
| `1_STL_parts/F2_Frame-Side-Base-2U__x2__PETG.stl` | x2 | 140.0 x 106.9 x 40.0 |
| `1_STL_parts/F3_Frame-Base-Bar__x3__PETG.stl` | x3 | 165.7 x 165.7 x 13.0 |
| `1_STL_parts/F4_Frame-Side-3U__x4__PETG.stl` | x4 | 140.0 x 136.4 x 28.0 |
| `1_STL_parts/F5_Frame-Cap-Half__x2__PETG.stl` | x2 | 147.8 x 140.0 x 22.0 |
| `1_STL_parts/F6_Frame-Handle__x2__PETG.stl` | x2 | 116.0 x 18.0 x 16.0 |
| `1_STL_parts/U01-02_Pi5-Enclosure-Lid__x1__PETG.stl` | x1 | 121.5 x 4.5 x 97.7 |
| `1_STL_parts/U01-02_Pi5-Enclosure_2U__x1__PETG.stl` | x1 | 254.0 x 88.1 x 101.0 |
| `1_STL_parts/U05-07_B1-Dock-Body_3U__x1__PLA.stl` | x1 | 214.0 x 95.0 x 130.0 |
| `1_STL_parts/U05-07_B1-Dock-Ear__x2__PLA.stl` | x2 | 28.0 x 132.6 x 3.0 |
| `1_STL_parts/U08_Switch-Panel_1U__x1__PETG.stl` | x1 | 254.0 x 43.7 x 103.0 |
| `1_STL_parts/U09_Router-UPS-Panel_1U__x1__PETG.stl` | x1 | 254.0 x 43.7 x 128.0 |

## Plates for a 320 x 320 bed (in build order)

| Plate | g | h |
|---|---|---|
| `2_plates_320mm/P01_frame-top-1U_TEST.3mf` | 58 | 3.2 |
| `2_plates_320mm/P02_frame-base-2U_1of2.3mf` | 113 | 5.9 |
| `2_plates_320mm/P03_frame-base-2U_2of2.3mf` | 113 | 5.9 |
| `2_plates_320mm/P04_frame-base-bars.3mf` | 90 | 4.9 |
| `2_plates_320mm/P05_U01-02_pi5-enclosure.3mf` | 155 | 8.0 |
| `2_plates_320mm/P06_U01-02_pi5-lid.3mf` | 29 | 1.7 |
| `2_plates_320mm/P07_frame-3U_1of4.3mf` | 132 | 6.8 |
| `2_plates_320mm/P08_frame-3U_2of4.3mf` | 132 | 6.8 |
| `2_plates_320mm/P09_frame-3U_3of4.3mf` | 132 | 6.8 |
| `2_plates_320mm/P10_frame-3U_4of4.3mf` | 132 | 6.8 |
| `2_plates_320mm/P11_U05-07_B1-dock.3mf` | 162 | 8.5 |
| `2_plates_320mm/P12_U08_switch-panel.3mf` | 104 | 5.5 |
| `2_plates_320mm/P13_U09_router-UPS-panel.3mf` | 142 | 7.3 |
| `2_plates_320mm/P14_frame-top-1U-and-handles.3mf` | 101 | 5.5 |
| `2_plates_320mm/P15_frame-cap_1of2.3mf` | 86 | 4.6 |
| `2_plates_320mm/P16_frame-cap_2of2.3mf` | 86 | 4.6 |

About 1,767 g and 93 h in all (estimate from the part volumes).

## Checks

- `3_checks/VERIFICATION_rack-stack_12Dec.txt`: real device sizes, rack fit, U spans, screws, bed (38 PASS, 0 FAIL)
- `3_checks/VERIFICATION_standard-10in-2U-panels_12Dec.txt`: Pi enclosure screws, holes, tolerances and left/right (81 PASS, 0 FAIL)

Source: `04_DESIGN_SOURCE/11_Standard_10in_2U_panels_Dec/source/` (`panels_stack.py` for the two 1U panels, `check_stack.py`, `plates_stack.py`).
