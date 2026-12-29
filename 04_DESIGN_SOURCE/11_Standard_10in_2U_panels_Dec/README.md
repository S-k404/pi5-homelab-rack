# Standard 10-inch 2U panels (12 Dec 2026)

**What's here:** the CAD source, STEP files and check script for the 2U panels and the 2U Pi 5 rack enclosure in
`../../01_PRINT_FILES/6_STANDARD_10in_2U_DEC/`. Don't print from here.

| Panel | Holds | Size (W × H × D) |
|---|---|---|
| `pi5-stack-10in-2u` | Pi 5 + AI HAT+ 2 + Argon 30 mm cooler, Waveshare adapter (F) beside it on two rails, ports through a window in the face | 254 × 88.1 × 112 |
| `pi5-rack-enclosure-10in-2u` + `pi5-rack-enclosure-lid` | Pi 5 + AI HAT+ 2 (16 mm header, 30 mm left for its heatsink) + Argon 30 mm cooler, Waveshare adapter (F) beside it, all inside an enclosure built onto the back of the face; ports through one window; air in through the face above the window, out through the rear, side and lid vents | 254 × 88.1 × 101; enclosure 121.5 wide, 63.2 tall with the lid |
| `router-ups-10in-2u` | TP-Link TL-WR1502X in a 105.5 × 30.5 sleeve (left seen from the front, ports to the rear), Cuzor Mini UPS Pro in a 104 mm wide cradle with strap slots (right) | 254 × 88.1 × 128 |

![Pi 5 stack panel](images/pi5-stack-10in-2u-preview.png)
![Router and UPS panel](images/router-ups-10in-2u-preview.png)
![Pi 5 + AI HAT+ 2 rack enclosure](images/pi5-rack-enclosure-preview.png)

## Source as printed, December build (rounds 15 and 16)
The source is now the version that was printed for `../../01_PRINT_FILES/9_RACK_STACK_SCREEN_12DEC/`. Until round 15 the
Pi box was a mirror image: +x was taken as right seen from the front, so the adapter (F) sat on the wrong side of the Pi.

**Corrected on 29 Dec:** the older sets had kept the mirrored box. `S3`, its lid and `U01-02` in `8_RACK_STACK_12DEC` are now
the round 15 box (81 checks). `S1` and `pi5-stack-10in-2u.step` are the old part turned left to right; `pi_panel_std()` in
`source/panels10.py` now does the same, but was not run after that change. Don't print copies saved before 29 Dec. Check:
`../../03_CHECKS/VERIFICATION_pi-box-left-right_29Dec.txt`.

**Known fault in the printed box:** the Pi and the adapter (F) stand on supports of the same height (8.5 mm), but on the
real boards the adapter sits at a different height. The next version fixes this.

## Slim Cargo 140 mm rack
All three 2U parts (the enclosure with its lid on) were placed in the Slim Cargo rack's own in-rack STLs at every 2U position (U1–2 to U8–9) and
tested for overlap: none. The deepest part ends at 125 mm, before the rear posts at 126 mm, and nothing behind the
face goes past 110 mm from the centre line (the rails are at 112). The rack is 9U and the October units fill it, so
these replace October units. S1 and the enclosure both hold the Pi, so most builds need only S2 + the enclosure (4U).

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

**Script:** `python3 source/build_and_check.py REPO_ROOT`, from a scratch folder. It rebuilds the panels and the enclosure, checks the enclosure against the boards and the slim rack, writes
the STEP files here, the STLs and P1S plates in `01_PRINT_FILES/6_STANDARD_10in_2U_DEC/`, and the check report in
`03_CHECKS/` and `checks/`.

**Frame:** x across (0 = rack centre line, **+x to the LEFT seen from the front**, like the rack parts), y up
(0 = middle of the panel), z back from the front face. The face is z 0..3, so the parts print face down.

**Files:** `source/panels10.py` has the standard face and the two panels; it uses the helpers and the Pi layout in
`source/panels.py`. `source/case_ai_hat2.py` has the enclosure (`rack_enclosure_std`) and its lid; the room above the HAT is `RACK_HEATSINK_ROOM`.
