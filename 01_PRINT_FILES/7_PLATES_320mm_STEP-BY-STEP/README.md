# Home-lab rack: everything to print, in small steps (12 Dec)

> **12 Dec:** replaced by `../8_RACK_STACK_12DEC/` (router on top, then the switch, the B1 printer and the Pi at the bottom). Kept for reference.

The 9U Slim Cargo rack (140 mm deep) with three units, laid out as 16 small plates for a **320 × 320 mm bed**. Print them in order: after each step you build a bit more of the rack and test it, so a problem shows up before you've spent the filament on the rest.

This folder has each plate as a 3MF with the parts already placed (one object per part), plus a layout picture. The STLs are in `../5_SLIM_CARGO_140mm_TRAVEL_PROTOTYPE`, `../6_STANDARD_10in_2U_DEC`, `../3_WAIT` and `../1_PRINT-NOW` (07, 08). Remake the plates with `04_DESIGN_SOURCE/11_Standard_10in_2U_panels_Dec/source/plates320.py OUT PRINT_ALL_FOLDER`.

## Plates, in build order

| Plate | Parts | Material | ≈ g | ≈ h | Then |
|---|---|---|--:|--:|---|
| P01 | 1U top module | PETG | 58 | 3.2 | Test: set M5 inserts in one rail hole and one joint boss; an M5 × 12 should bite and sit flush. Settle temps here before the big parts |
| P02 | 2U base module | PETG | 113 | 5.9 | 1 of 2 |
| P03 | 2U base module | PETG | 113 | 5.9 | 2 of 2 |
| P04 | base bar ×3 (now laid straight) | PETG | 90 | 4.9 | Build the plinth: 2 base modules + 3 bars (U1–2) |
| P05 | S2 router + UPS | PETG | 161 | 8.3 | Bolt S2 at U1–2. Test: router slides in, UPS straps down |
| P06 | 3U module | PETG | 132 | 6.8 | 1 of 2 for U3–5 |
| P07 | 3U module | PETG | 132 | 6.8 | 2 of 2; stack both on the plinth |
| P08 | S3 Pi enclosure | PETG | 157 | 8.1 | Test-fit the Pi, HAT and adapter (F) on their bosses |
| P09 | S4 lid | PETG | 29 | 1.7 | Close S3 and bolt it at U3–4. Power up the Pi |
| P10 | 3U module | PETG | 132 | 6.8 | 1 of 2 for U6–8 |
| P11 | 3U module | PETG | 132 | 6.8 | 2 of 2 |
| P12 | screen body | PLA (or PETG) | 79 | 4.2 | Measure the screen first: 165.0 wide, 124.2 over the tabs, 8.0 deep (±0.5) |
| P13 | ear ×2, screen clip ×4 | PETG | 28 | 2.0 | Mount the screen at U6–8 |
| P14 | 1U top module, handle ×2 | PETG | 101 | 5.5 | Top of the sides (U9) |
| P15 | cap half | PETG | 86 | 4.6 | |
| P16 | cap half | PETG | 86 | 4.6 | Join the halves, screw the cap and handles on: done |
| | **Total** | | **≈ 1,630** | **≈ 86** | |

- **The grams and hours are rough.** Grams come from each part's volume with 3 walls and the infill its old settings used (20–30 %, 15 % for the screen body). Hours assume about 20 g an hour. Your slicer's numbers win.
- No part needed splitting: the biggest is 254 mm (S2 and S3), so they fit the 320 mm bed with room for a brim if you want one.
- The longest single plate is S2 at about 8 hours. Everything else is under 7.
- The two 1U top, 2U base and 3U module pairs are the same file printed twice.
- Settings as before: 4–5 walls on the frame parts and 3 on the units, no supports. The frame modules print as their STLs are saved, S2 face down, S3 floor down, and the lid top down.

## Where each unit goes (from the bottom)

| U | Unit |
|---|---|
| U9 | gateway mount (Printables 942972, not in this folder) if you keep the UCG-Ultra; otherwise empty |
| U6–U8 | 7-inch screen module |
| U5 | free |
| U3–U4 | S3 Pi 5 enclosure |
| U1–U2 | S2 router + UPS |

The B1 label-printer dock no longer fits alongside these, and the 12 V brick sits outside the slim rack. S2 and S3 were checked against the slim rack's own models at every position.

## Screws and inserts to buy

| Item | Qty | Used for |
|---|:---:|---|
| M5 heat-set inserts, Ø6.4 × 8–10 mm | 44 | 32 for the frame (18 joints, 4 cap, 4 handles, 6 base bars) + 12 in the rails for the three units |
| M5 × 12 button head (ISO 7380) | 44 | 28 frame joints, cap and base bars, 4 handles, 12 units |
| M5 washers | 12 | under the unit screws |
| M3 heat-set inserts, Ø4 × 5–6 mm | 8 | screen module: 4 ears, 4 clip bosses |
| M3 × 8 countersunk (DIN 7991) | 4 | screen ears |
| M3 × 8 button head | 4 | screen clips |
| M2.5 × 14 countersunk (DIN 7991) | 4 | Pi 5 into S3, from under the floor into the AI HAT+ 2 kit's spacers |
| M2.5 × 8 pan head | 4 | adapter (F) onto its bosses in S3 (self-tapping) |
| M2.5 × 8 countersunk (DIN 7991) | 2 | S4 lid |
| M3 × 10 thumb screws (optional) | 2 | router in S2 |
| 20 mm hook-and-loop strap | 1 | UPS in S2 |
| 1 mm foam tape | a little | screen corner tabs |

Add 4 more M5 inserts, screws and washers if you mount the gateway at U9. The AI HAT+ 2 kit's short screws hold the HAT on its spacers. Its long screws aren't used.

## Checks

`../../03_CHECKS/VERIFICATION_standard-10in-2U-panels_12Dec.txt`: 66 PASS, 0 FAIL (rack standard, every screw hole and grip, fits, the parts inside S3, slim-rack fit). Every plate was read back from its 3MF: all parts flat on the bed and inside 310 × 310 mm (5 mm margin).

Left out on purpose: S1 (S3 replaces it), the older Pi case and tray, the v1 own-rack files, the B1 dock, the 200 mm standard frame, the brick cradle, and the old 256 mm plates.
