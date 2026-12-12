# Standard 10-inch 2U panels (12 Dec 2026)

**What's here:** the CAD source, STEP files and check script for the two 2U panels in
`../../01_PRINT_FILES/6_STANDARD_10in_2U_DEC/`. Don't print from here.

| Panel | Holds | Size (W × H × D) |
|---|---|---|
| `pi5-stack-10in-2u` | Pi 5 + AI HAT+ 2 + Argon 30 mm cooler, Waveshare adapter (F) beside it on two rails, ports through a window in the face | 254 × 88.1 × 112 |
| `router-ups-10in-2u` | TP-Link TL-WR1502X in a 105.5 × 30.5 sleeve (left seen from the front, ports to the rear), Cuzor Mini UPS Pro in a 104 mm wide cradle with strap slots (right) | 254 × 88.1 × 128 |

![Pi 5 stack panel](images/pi5-stack-10in-2u-preview.png)
![Router and UPS panel](images/router-ups-10in-2u-preview.png)

## Standard
- 254 mm wide, rail holes 236.525 mm apart
- 1U = 44.45 mm, panel height 2U − 0.79 = 88.11 mm
- 10 × 7 mm slots at 6.35 and 38.10 mm above each U boundary (M5, M6 cage nuts or 10-32, with side float)
- nothing behind the face past 110 mm from the centre line (the rails leave 224 mm clear)

## Device sizes used
| Device | Size, mm | Source |
|---|---|---|
| TP-Link TL-WR1502X | 105 × 91.3 × 30 | TP-Link's specification page (the product page says 104 × 90 × 28) |
| Waveshare Pi5 Connector Adapter (F) | 86 × 52.5, holes 58 × 46.5 | Waveshare's outline drawing |
| Raspberry Pi 5 | 85 × 56, holes 58 × 49 | Raspberry Pi mechanical drawing |
| Argon THRML 30 mm cooler | 9.6 thick | Geekworm wiki |
| Cuzor Mini UPS Pro 12 V | 100 × 80 × 28 | `../4_Pi_Unit_2U/Component_Models/Cuzor_MiniUPS_Pro_12V3A.step` |
| AI HAT+ 2 | 16 mm stacking header; heatsink height not published | measure it |

## Running things
**Python:** build123d (it runs on the same OpenCascade kernel as CadQuery), plus trimesh, manifold3d, shapely,
networkx and matplotlib: `pip install build123d trimesh manifold3d shapely networkx matplotlib`.

**Script:** `python3 source/build_and_check.py REPO_ROOT`, from a scratch folder. It rebuilds the two panels, writes
the STEP files here, the STLs and P1S plates in `01_PRINT_FILES/6_STANDARD_10in_2U_DEC/`, and the check report in
`03_CHECKS/` and `checks/`.

**Frame:** x across (0 = rack centre line, **+x to the RIGHT seen from the front**, unlike the rack parts), y up
(0 = middle of the panel), z back from the front face. The face is z 0..3, so the parts print face down.

**Files:** `source/panels10.py` has the standard face and the two panels; it uses the helpers and the Pi layout in
`source/panels.py`.
