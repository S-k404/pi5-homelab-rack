# Parts to buy for the new rack parts (28 Dec 2026, Echo Dot mount and top panel added 29 Dec)

No special circuit board has to be made: the two boards below are ready-made. Prices are in rupees with GST, without delivery, seen on 28 Dec 2026. **OK** = checked on the maker's or shop's page. **Check** = look at it before you order.

What to print is in `README.md`, how to print it in `PRINT_SETTINGS.md`. The parts of the first build are in `../../PARTS_LIST.md`.

## 1. Display
| Part | Qty | Price | Status |
|---|---|---|---|
| Waveshare 2.42inch OLED Module, 128 x 64, white (SKU 25742). Yellow is SKU 25743. Its own 7-wire cable is in the box | 1 | about 1,356 white, 1,828 yellow ([ElectronicsComp](https://www.electronicscomp.com/index.php?route=product/search&search=2.42inch%20oled): 1,149 and 1,549 + 18 % GST) | OK. Buy exactly this one: other 2.42 inch displays have different holes |
| USB to SPI board, CJMCU FT232H. Needed because the AI HAT+ 2 covers the Pi's pins | 1 | 873 ([DNA Technology](https://www.dnatechindia.com/cjmcu-ft232h-usb-to-jtag-uart-fifo-spi-12c-module-buy-in-india.html), 3 left) | Check: which USB socket it has, and whether its pins are already soldered on. Not tried with this display yet |
| USB-A cable for that board, 0.5 m | 1 | not looked up | Check: the plug must match the board's socket |
| Jumper wires, 20 cm | 7 | not looked up | Check: female or male ends, to match the display's cable |

**Wiring:** VCC to 3.3 V, GND to GND, CLK to D0, DIN to D1, CS to D3, DC to D5, RST to D6. These are the standard pins of the [luma.core](https://github.com/rm-hull/luma.core) software (`ftdi_spi`), with the driver `ssd1309`.
**Where:** tape the board under the top plate, near the display. The wires stay short and one USB cable goes down to the Pi.
**Power:** show light text on black. [Displays of this kind](https://www.siliconchip.com.au/Issue/SC/2025/November/Modules%3A+Large+OLED+Panels) took about 240 to 290 mA with every pixel lit, and the small board may not be able to give that. Text needs far less.

## 2. Colour lights
There is no printed part for them: the strip sticks on with its own tape.

| Part | Qty | Price | Status |
|---|---|---|---|
| WS2812B light strip, 5 V, 60 lights per metre, not waterproof, 1 m. You use 22 cm (13 lights) | 1 | 199 ([Roboman](https://roboman.in/?p=4234)) | OK |
| ESP32 board, 30 pins, USB-C (WROOM-32D) | 1 | 449 ([Probots](https://probots.co.in/esp32-wroom-32d-30-pin-devkit-ch340c-type-c.html)) | OK |
| 5 V USB charger, 2 A, with a USB-C cable | 1 | an old phone charger will do | Not from the Pi: its USB ports already feed the screen and the printer |
| Wire, 3 strands, 15 cm | 1 | not looked up | Needs soldering |

**Wiring:** strip 5V to the board's 5V (or VIN), GND to GND, DIN to GPIO16 (often marked RX2). Keep the wire short. For a longer one, add a level shifter, SN74AHCT125N.
**Software:** [WLED](https://kno.wled.ge/basics/getting-started/), free. You change the colours in a web page, and the Pi can change them over the network. Set 13 lights and leave the current limit at 500 mA or lower.
**Where:** on the outside of the top plate's back edge (280 mm long, 22 mm high). It lights the wall behind the rack. The board goes inside the back cover, with its wires through one of the slots. A place for the board isn't checked yet.

## 3. Screws and inserts
Prices not looked up: sold in mixed packs.

| Part | Needed | For | You may have |
|---|---|---|---|
| Insert M2.5, 4 long, 3.5 wide | 13 | 8 carrier, 5 test strip | |
| Insert M3, for a 4 mm hole, **5.5 long or shorter is best** | 4 | printer dock. Its holes are 6.0 deep and printed sideways, so a 6 long one fits with no spare depth | left over from the first build |
| Insert M3, for a 4 mm hole, up to 6 long | 4 | top panel: the keepers behind the router and switch (holes 7 deep) | left over from the first build |
| M3 x 8 button head | 4 | the same keepers | |
| Insert M5, for a 6.4 mm hole, 6 to 8 long is best | 6 | top plate | the 10 long ones left over from the first build fit too, with no spare depth |
| M2.5 x 6 pan head | 9 | 5 display, 4 carrier | 4 from the old Pi box |
| M2.5 x 8 countersunk | 4 | carrier slots | 2 from the old lid |
| M5 x 35 button head | 4 | handle, holes 20 and 120 mm from the front | |
| M5 x 12 button head | 6 | handle, other holes | 8 from the old handles and cap |

Buy a few more of the small inserts than you need. Print the test strip and try one before you do the real parts.

Used again as they are: the rack screws, the dock's 4 M3 x 8, and the Pi's 4 M2.5 x 14.

## 4. Cables
| Part | Qty | Status |
|---|---|---|
| Network cable Cat 6, 0.5 m, **one end 90 degrees** (that end goes into the switch) | 3 | Check: "up" or "down" angle depends on which side the clip of your switch's ports is on. Straight plugs are about 9 mm too long for the back cover. No 0.5 m ones found in India. Nearest: [3 pieces of 1.5 m](https://www.amazon.in/fdealz-Pieces-90-Degree-Ethernet/dp/B0D2221GQK), Rs 536; ask which way they are angled, and coil up the rest |
| 90 degree HDMI plug for the 7 inch screen | 1 | Check: which way your socket faces. For example [UGREEN 20110, "up"](https://fotocentreindia.com/products/ugreen-hd112-up-angle-hdmi-adapter-20110), Rs 295, or a [plain L-shaped one](https://makerbazar.in/products/hdmi-female-to-hdmi-male-90-degree-right-angle-adapter-l-shape-coupler), Rs 59. It has to turn towards the back of the rack (an "up" or "down" type, not "left" or "right"). Room on the 3D model: at most 27 out from the socket, 24 wide, and 5.7 in front of the socket's middle, so about 11 thick |
| 90 degree power plug for the switch | 1 | **Nothing to buy:** yours is one piece with its cable, was measured on 29 Dec 2026 and fits (picture: `../18_TOP_PANEL_V5/MEASURE_power-plug.png`). Only if its cable won't bend round something about 15 mm thick (a thick marker) right behind the plug, buy a short 90 degree extension lead with the same plug size and polarity, for 53.5 V and 1.31 A |
| Zip ties, thin | 4 | power lead of the switch, mains cable in the dock |
| Thin foam strip | 1 | between the display and the face, on top of the router and switch, inside the keepers |

## Only for the PoE splitter mount
Read `../13_POE_SPLITTER_MOUNT/README.md` first. The splitter powers the router: check that the router's label says 5V 3A.

| Part | Qty | For |
|---|---|---|
| Insert M5, for a 6.4 mm hole | 2 | back rail of the frame |
| M5 x 12 button head | 2 | the mount |
| Zip ties, up to 4.8 wide | 2 | splitter |

## Only for the Echo Dot mount
Read `../15_ECHO_DOT_MOUNT/README.md` first. Measure the Dot: up to 85 mm across fits.

| Part | Qty | For | You may have |
|---|---|---|---|
| Insert M3, for a 4 mm hole, up to 6 long | 4 | the mount (holes 6.5 deep). Together with the printer dock and the top panel you need 12, so 5.5 long suits all three | left over from the first build |
| M3 x 8 button head (x 10 works too, x 12 is too long) | 4 | from below, through the top plate | not left over: the dock uses its 4 again |
| M3 washer, 7 wide | 4 | under those screws, over the vent slots | |

The Dot runs on its own charger and cable. Nothing else to buy.

## 5. Filament
Only if you print yourself. PETG: about 1.08 kg for all 14 parts, so buy 2 spools of 1 kg.

## Total of what has a price
Display 1,356 + USB board 873 + strip 199 + ESP32 449 = **about Rs 2,877**. The angled cables come on top: about Rs 600 to 830 with the examples above.
