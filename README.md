<!-- datasheet:banner -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/banner-dark.svg">
    <img src=".github/assets/banner-light.svg" alt="Pi 5 HomeLab Rack: A printed 10-inch, 9U mini rack in the DeskPi RackMate look, built around a Raspberry Pi 5, a 7-inch screen and a UPS." width="100%">
  </picture>
</p>
<!-- /datasheet:banner -->

# Pi 5 HomeLab Rack

**A printed 10-inch, 9U mini rack that holds a Raspberry Pi 5, a 7-inch screen, a label printer and a gateway, built to look like a DeskPi RackMate.**

<p align="center">
  <img src="02_RENDERS/Pi5_MiniRack_360_Turntable.gif" alt="A 360-degree turntable render of the finished 9U mini rack" width="60%">
</p>

A **printed 10-inch, 9U mini rack** in the DeskPi RackMate T0 look: 280 W × 200 D, silver sides, a vented cap and U handles. It's printed by Robu's print service or on a **Bambu P1S** (256 mm bed): PLA for the rack, dock and screen; PETG near heat.

The whole build is checked on the 3D models (calculations, not physical tests). More renders: [`02_RENDERS/FINAL_sheet.png`](02_RENDERS/FINAL_sheet.png) shows all of them on one page, and [`02_RENDERS/Pi5_MiniRack_Exploded_Assembly.gif`](02_RENDERS/Pi5_MiniRack_Exploded_Assembly.gif) is the exploded assembly.

<!-- datasheet:figure -->
## At a glance

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/diagram-dark.svg">
    <img src=".github/assets/diagram-light.svg" alt="Block diagram: the 9U build, decided 28 Oct" width="100%">
  </picture>
</p>

| Characteristic | Detail |
| --- | --- |
| **Size** | 10-inch, 9U mini rack, 280 W × 200 D, silver sides, vented cap, U handles |
| **Standard** | Follows Jeff Geerling's 10-inch standard: 236.525 mm rail holes, EIA pattern, 224 mm clear; M5 mounts |
| **Print** | Robu's print service or a Bambu P1S (256 mm bed); PLA for the rack, dock and screen, PETG near heat |
| **CAD** | Master 2-in-1 STEP and an Onshape import package in the repo root |
| **Gateway mount** | The ready-made Printables 942972 mount: download it from Printables, it is not in this repository |
| **Checklist** | [`FINAL_TODO/FINAL_TODO.md`](FINAL_TODO/FINAL_TODO.md) covers orders, printing, building, wiring and power-up |
<!-- /datasheet:figure -->

## Current build: the slim rack stack (12 December 2026)

<p align="center">
  <img src="01_PRINT_FILES/9_RACK_STACK_SCREEN_12DEC/4_renders/R2_three-quarter-front.png" alt="Three-quarter render of the 140 mm slim rack stack with its back cover on, at true scale" width="48%">
  <img src="01_PRINT_FILES/9_RACK_STACK_SCREEN_12DEC/4_renders/R1_front-and-back_to-scale.png" alt="Front and back of the slim rack stack at true scale, every cable labelled" width="48%">
</p>

The current design, in the 9U Slim Cargo rack (140 mm deep): a TP-Link router and PoE switch side by side at U9,
the 7-inch touchscreen at U6–8, the Pi 5 with its AI HAT+ 2 and the UPS at U4–5, and the NIIMBOT B1 label printer at U1–3.
The Pi runs on PoE from the switch, every cable leaves at the back, and an optional printed cover in three parts hides
them. Unplug the three network cables and it packs into a carry-on. Print files, plates, checks and renders:
[`01_PRINT_FILES/9_RACK_STACK_SCREEN_12DEC/`](01_PRINT_FILES/9_RACK_STACK_SCREEN_12DEC/), starting with its
[`BUILD_INSTRUCTIONS.md`](01_PRINT_FILES/9_RACK_STACK_SCREEN_12DEC/BUILD_INSTRUCTIONS.md). As everywhere here, the
checks are calculations on the 3D models, not physical tests.

## December 2026: panels for a standard 10-inch rack

Two 2U panels for the current build, made for **any** standard 10-inch rack rather than only the 9U one: a Pi 5 stack
panel (Pi 5 + AI HAT+ 2 + Argon 30 mm cooler, Waveshare adapter (F) beside it) and a TP-Link TL-WR1502X + Cuzor UPS
panel, plus a 2U rack enclosure for the Pi 5 + AI HAT+ 2 with the face built on. All three fit the Slim Cargo 140 mm
rack at any 2U position. Print files: [`01_PRINT_FILES/6_STANDARD_10in_2U_DEC/`](01_PRINT_FILES/6_STANDARD_10in_2U_DEC/);
source: [`04_DESIGN_SOURCE/11_Standard_10in_2U_panels_Dec/`](04_DESIGN_SOURCE/11_Standard_10in_2U_panels_Dec/);
checks: [`03_CHECKS/VERIFICATION_standard-10in-2U-panels_12Dec.txt`](03_CHECKS/VERIFICATION_standard-10in-2U-panels_12Dec.txt).
The rest of this page is the October 9U build.

## Quick start

1. **Read the to-do list:** [`FINAL_TODO/FINAL_TODO.md`](FINAL_TODO/FINAL_TODO.md) is the one list for orders, measuring, printing, building, wiring and power-up.
2. **Buy the parts:** [`PARTS_LIST.md`](PARTS_LIST.md), with prices.
3. **Print:** every print file is in [`01_PRINT_FILES/`](01_PRINT_FILES/), sorted into `1_PRINT-NOW`, `2_CHECK-UPS-FIRST` and `3_WAIT`. The gateway mount is a download from Printables (see Credits).
4. **Build, wire and power up** with the checklist.

## Folders and CAD downloads
| Folder / file | What it is |
|---|---|
| **`FINAL_TODO/`** | **The one to-do list** (orders, measuring, printing, building, wiring, power-up) |
| `ULTRAREVIEW/` | The 28 Oct review: findings, every change (with the old files in `before/`), new checks and renders |
| **[`Pi5_HomeLab_9U_COMBINED_FOR_ONSHAPE.step`](Pi5_HomeLab_9U_COMBINED_FOR_ONSHAPE.step)** | **Master 2-in-1 Combined STEP**: Standard 200 mm & Slim Cargo 140 mm racks side-by-side in one file for Onshape. For viewing only: its UCG unit is the unused custom shelf, it has the pre-28-Oct holder, and its Slim Cargo rack shows a brick cradle that doesn't fit there (`04_DESIGN_SOURCE/ONSHAPE_PROJECT/README.md`) |
| **[`Pi5_HomeLab_9U_Onshape_Project_Package.zip`](Pi5_HomeLab_9U_Onshape_Project_Package.zip)** | **Complete Onshape Import Archive**: Both master assemblies, 30 component STEPs, and dimensioned schematics |
| **`01_PRINT_FILES/`** | **Every print file, and nothing else**, sorted: `1_PRINT-NOW`, `2_CHECK-UPS-FIRST`, `3_WAIT`, `4_OPTIONAL_spare-spacers`, and `5_SLIM_CARGO_140mm_TRAVEL_PROTOTYPE` (an *alternative* rack frame, not part of the October order: the brick cradle doesn't fit it; the December stack uses the Slim Cargo rack with the parts in `8_` and `9_RACK_STACK_*_12DEC`). STLs for Robu plus P1S plates. Start with its `README.md` |
| **`01_PRINT_FILES/6_STANDARD_10in_2U_DEC/`** | **December: two 2U panels for any standard 10-inch rack** (Pi 5 stack; travel router + UPS), with P1S plates |
| `02_RENDERS/` | 18 renders of this build, re-rendered 28 Oct with every cable (`FINAL_sheet.png` = all on one page; 17–18 = the wiring), the Blender scene; plus 360° turntable / exploded videos made by another tool before the review |
| `03_CHECKS/` | Every check report (calculations on the 3D models, not physical tests) |
| **`04_DESIGN_SOURCE/ONSHAPE_PROJECT/`** | **Official Onshape CAD Project**: Master assemblies, Part Studio compounds, component library, and technical schematics |
| `04_DESIGN_SOURCE/11_Standard_10in_2U_panels_Dec/` | Source, STEP files and check script for the December 2U panels |
| `04_DESIGN_SOURCE/` | CAD source, STEP files and check scripts for every part. Don't print from here |
| `START_HERE.md` | A pointer to `FINAL_TODO/` and the other lists |
| `PARTS_LIST.md` | What to buy, with prices (corrected 28 Oct; re-checked against the Robu cart in the evening) |
| `_Old_versions/` | Everything older. Today's retired folders are in `2026-10-28_retired/`. **Don't print from here** |

## The build (decided 28 Oct)
| U | Unit | Holds | Prints |
|---|---|---|---|
| 1U | Gateway | UniFi UCG-Ultra (141.8 × 127.6 × 30) | the ready-made Printables 942972 3-keystone mount, trimmed 0.8 mm to clear the cap |
| 3U | Screen | Waveshare / REES52 7" HDMI LCD (C) touch | Display7C module + 4 clips (body waits for the screen, 4 Nov) |
| 3U | B1 dock | NIIMBOT B1 (132 × 91 × 62), face out | dock v5 |
| 2U | Pi unit | Pi 5 in the **Argon Poly+ 5** (THRML cooler inside), Waveshare adapter (F) + NVMe in a holder beside it, Cuzor Mini UPS Pro 12 V | shelf (gusset arch for the 12 V lead); **clean faceplate** (no window, no notch); UPS tray (check the UPS first); Poly+ 5 tray (measure the case); F holder (fit test) |
| — | 12 V brick | Robu 12 V 5 A (110 × 50 × 30) inside the rack, left of the Pi unit seen from the front | cradle + 8 mm spacer |

**Power:**
- **Into the UPS:** brick → a 30 cm right-angle extension → UPS DC-IN, **all behind the faceplate** (28 Oct): along the shelf floor, through an arch in the shelf's right gusset, into the brick cradle's open front. Nothing shows at the front.
- **Out to the adapter:** UPS OUT (rack rear) → right-angle pigtail (≥ 30 cm) → the adapter (F)'s screw terminal.
- **USB loads:** the screen and the B1 run off the Pi's USB (they use ~1.3–1.5 A of its 1.6 A).
- **If the holder fit test fails:** UPS OUT → 12 V → 5 V USB-C step-down → Pi, with the UGREEN extender for HDMI.
- **The gateway** runs on its own USB-C adapter from the wall, not the UPS.

**Cables** (all checked on the models, 28 Oct): HDMI and micro-USB to the screen and Cat6 to the gateway run up the back on the right (seen from the front); a 50 cm USB-C goes to the B1. Table and lengths: `FINAL_TODO/FINAL_TODO.md` §5.

**Standard:** it follows Jeff Geerling's 10-inch standard (236.525 mm rail holes, EIA pattern, 224 mm clear), so any 10-inch mount bolts in with M5 screws and washers.

## Credits

* **The 1U gateway mount** is the ready-made "UniFi Cloud Gateway Ultra 10" rackmount, Printables model 942972: [printables.com/model/942972-unifi-cloud-gateway-ultra-10-rackmount](https://www.printables.com/model/942972-unifi-cloud-gateway-ultra-10-rackmount). Its files are not in this repository; download it from Printables, and print it as plate 12-ALT2 (settings in [`01_PRINT_FILES/1_PRINT-NOW/P1S_plates/Plate12-ALT2_SETTINGS.txt`](01_PRINT_FILES/1_PRINT-NOW/P1S_plates/Plate12-ALT2_SETTINGS.txt)). The build trims 0.8 mm off its top so it clears the cap.
* **The 10-inch standard** is Jeff Geerling's Project MINI RACK: [mini-rack.jeffgeerling.com](https://mini-rack.jeffgeerling.com/).
* **The look** follows the DeskPi RackMate T0.

## Typical application

* **A home-lab desk rack:** a UniFi gateway, a Pi 5 with an NVMe drive, a 12 V UPS, a 7-inch screen for a dashboard and a label printer, all in one 10-inch rack.
* **A print project in stages:** print the rack first, check the UPS tray and faceplate when the UPS arrives (`2_CHECK-UPS-FIRST`), then the parts that wait for measurements (`3_WAIT`).

## Absolute maximum ratings

| Parameter | Limit |
|---|---|
| Rack | 10-inch, 9U, 280 W × 200 D |
| Rail holes | 236.525 mm apart, 224 mm clear |
| Print bed | 256 mm (Bambu P1S) |
| Pi 5 USB budget | the screen and the label printer use about 1.3 to 1.5 A of the Pi's 1.6 A |
| Poly+ 5 case | up to 96.0 × 66.5 mm fits the holder |
| UPS | up to 101 mm long |
| Supply | 12 V 5 A brick, inside the rack |
| Tip-over | tips forward at about 5.8 N on the back of the gateway |

## Errata

* The checks are calculations on the 3D models, not physical tests.
* The rack tips forward at about 5.8 N on the back of the gateway: fix it to the desk, or plug the gateway in before racking it.
* For the October 9U build, the 9U Slim Cargo (140 mm) variant in `05_PLATES_250x250_BED/` and `ROBU_UPLOAD_SLIM_CARGO/` is an alternative, not part of that order (its brick cradle does not fit). The current December build is different: it uses the Slim Cargo rack with its own parts, in `01_PRINT_FILES/9_RACK_STACK_SCREEN_12DEC/` (see "Current build" at the top).
* The open items, and the notes on the retired "Antigravity v7.3" version, are at the end of [`FINAL_TODO/FINAL_TODO.md`](FINAL_TODO/FINAL_TODO.md).

## First power-up
1. Boot from the microSD, then (if the FFC route works) move the OS to the NVMe.
2. Add `usb_max_current_enable=1` to `/boot/firmware/config.txt`.
3. **Check the polarity** of every 5.5 × 2.1 lead and the terminal wires before switching on.

## Links
- Jeff Geerling's Project MINI RACK: https://mini-rack.jeffgeerling.com/
- Printables 942972, the gateway mount: https://www.printables.com/model/942972-unifi-cloud-gateway-ultra-10-rackmount

## License

MIT. See [LICENSE](LICENSE).

<!-- datasheet:footer -->
---

<p align="center">
  <a href="https://github.com/S-k404/solder-reflow-pad">&larr; U17 solder-reflow-pad</a> &middot;
  <a href="https://github.com/S-k404/S-k404">SK-404 index</a> &middot;
  <a href="https://github.com/S-k404/mc-server-manager">U19 mc-server-manager &rarr;</a>
</p>
<!-- /datasheet:footer -->
