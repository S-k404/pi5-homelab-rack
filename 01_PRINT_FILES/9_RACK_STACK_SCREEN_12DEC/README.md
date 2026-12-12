# Rack stack with the screen (12 Dec, second stack)

Router + switch side by side at U9, the 7-inch screen at U6–8, the Pi 5 + UPS at U4–5, the NIIMBOT B1 at U1–3, in the 9U Slim Cargo rack (140 mm deep). Every cable leaves at the back, and the Pi runs on PoE from the switch.

- `1_STL_parts`: every part, named where it goes \_ what it is \_\_ how many \_\_ material.
- `2_plates_320mm`: 17 plates in build order for a 320 × 320 bed, plus P18, the optional UPS bay blank (about 1,874 g, 99 h with it).
- `3_checks`: `VERIFICATION_screen-stack_12Dec.txt` (60 PASS, 0 FAIL), `VERIFICATION_cables-to-scale_12Dec.txt` (your UGREEN shielded cables with real plugs and bends, 11 PASS), `VERIFICATION_fasteners_12Dec.txt` (every hole measured, 48 PASS), `VERIFICATION_standard-10in-2U-panels_12Dec.txt` (66 PASS), `cables_routes.json`.
- `4_renders`: front and back views with the 0.5 m cables, 3/4 view, back 3/4 view, packed face down in a carry-on suitcase, and `R5_cables-to-scale.png` (true-scale side, back and top views of the cables).
- `BUILD_INSTRUCTIONS.md`: buy list, print order, assembly, cabling, power, travel.

Source: `04_DESIGN_SOURCE/11_Standard_10in_2U_panels_Dec/source/panels_stack.py` (`router_switch_1u`, `pi_enclosure_rear_2u`, `pi_ups_enclosure_2u`, `ups_blank`), `check_screen_stack.py`, `cable_scale.py`, `fastener_audit.py`, `ear_button_head.py`, `plates_screen.py`, `render_screen_stack.py`.
