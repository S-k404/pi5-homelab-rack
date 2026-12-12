# Rack stack with the screen (12 Dec, second stack)

Router + switch side by side at U9, the 7-inch screen at U6–8, the Pi 5 + UPS at U4–5, the NIIMBOT B1 at U1–3, in the 9U Slim Cargo rack (140 mm deep). Every cable leaves at the back, and the Pi runs on PoE from the switch. Round 15: the Pi enclosure is no longer a mirror image (adapter (F) on the Pi's left seen from the back), the adapter floats on captive nuts, the back is flush, and there are dust plugs for the empty ports.

- `1_STL_parts`: every part, named where it goes \_ what it is \_\_ how many \_\_ material.
- `1_STL_parts` also holds the optional back cover: `C1`, `C2` and `C3`, three hoods that screw into the rear rail inserts and keep the plugged-in cables covered.
- `2_plates_320mm`: 18 plates in build order for a 320 × 320 bed (P22 is the dust plugs), plus P18 (the optional UPS bay blank), P19–P21 (the optional back cover) and P23 (the optional Belkin strip holder): about 2,474 g and 130 h with all of them.
- `1_STL_parts/A2_Belkin-Strip-Holder_right-side`: holds the Belkin 3-socket strip on the rack's right-hand side at the back (round 16). Check `3_checks/VERIFICATION_strip-holder_13Dec.txt`, drawing `4_renders/R8_belkin-strip-holder.png`.
- `3_checks`: `VERIFICATION_screen-stack_12Dec.txt` (59 PASS, 0 FAIL), `VERIFICATION_cables-to-scale_12Dec.txt` (your UGREEN shielded cables with real plugs and bends, 10 PASS + 2 info), `VERIFICATION_fasteners_12Dec.txt` (every hole measured, 44 PASS), `VERIFICATION_standard-10in-2U-panels_12Dec.txt` (the Pi case, 81 PASS), `VERIFICATION_back-cover_12Dec.txt` (19 PASS), `VERIFICATION_cables-full-length_12Dec.txt` (11 PASS), `cables_routes.json`, `cables_full_length.json`.
- `4_renders`: six new true-scale renders with 100 mm scale bars and every cable at its full 0.5 m length, labelled: R1 front and back, R2 3/4 front with the cover, R3 3/4 back with the cables, R4 the back cover, R5 side section, R6 packed in a carry-on suitcase, R7 the Pi enclosure close up from behind.
- `BUILD_INSTRUCTIONS.md`: buy list (every screw and nut), print order, assembly, cabling, power, travel.
- `PRINT_DIMENSIONS.md`: every printed part's size on the bed, quantity, material, infill and weight, plus PLA and PETG settings.

Source: `04_DESIGN_SOURCE/11_Standard_10in_2U_panels_Dec/source/panels_stack.py` (`router_switch_1u`, `pi_enclosure_rear_2u`, `pi_ups_enclosure_2u`, `ups_blank`), `check_screen_stack.py`, `cable_scale.py`, `fastener_audit.py`, `ear_button_head.py`, `plates_screen.py`, `render_screen_stack.py`, `back_cover.py`, `back_cover_check.py`, `cable_full_length.py`, `render_final.py`, `dust_plugs.py`.
