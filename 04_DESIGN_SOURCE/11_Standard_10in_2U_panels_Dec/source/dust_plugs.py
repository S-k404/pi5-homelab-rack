"""Round 15: printed dust plugs for the ports that stay empty (Shamit asked for Ethernet and HDMI).

RJ45 (switch ports 1-2 and spares): a solid friction plug like a moulded dust cap. The jack opening is 11.9 mm wide;
the body is 11.6 wide with two 0.15 mm crush ribs, 6.6 tall, 9 deep, with a 0.6 mm lead-in, on a 15 x 11 x 2 flange.
HDMI type A (the adapter (F) HDMI or the screen's HDMI when the screen is unplugged for travel): a receptacle has a
contact tongue in the middle, so the plug is a sleeve: outside 13.7 x 4.3 with the 1.2 mm bottom chamfers of a real
plug shell (13.9 x 4.45), a 11.2 x 2.2 slot for the tongue, 6 deep, on a 17 x 7 x 2 flange.
Both print flange down, no supports. Each flange has a pull tab. Print one first and try it."""
import sys
from build123d import *
from panels import box

def rj45():
    p = box(-7.5, 7.5, 0, 2.0, -5.5, 5.5)                         # flange (x across, y up = out of the jack, z height)
    p += box(-2.5, 2.5, 0, 2.0, 5.49, 12.0)                         # pull tab
    p -= Pos(0, 1.0, 9.6) * Cylinder(1.4, 3, rotation=(90, 0, 0))
    body = box(-5.8, 5.8, 1.99, 11.0, -3.3, 3.3)
    body = chamfer(body.edges().group_by(Axis.Y)[-1], 0.6)          # lead-in at the tip
    for sx in (-1, 1):
        body += box(sx * 5.8 - 0.15, sx * 5.8 + 0.15, 3.0, 10.0, -1.5, 1.5)
    return p + body

def hdmi():
    p = box(-8.5, 8.5, 0, 2.0, -3.5, 3.5)
    p += box(-2.5, 2.5, 0, 2.0, 3.49, 10.0)
    p -= Pos(0, 1.0, 7.6) * Cylinder(1.4, 3, rotation=(90, 0, 0))
    w, h, c = 13.7, 4.3, 1.2
    prof = Polygon((-w / 2, h / 2), (w / 2, h / 2), (w / 2, -h / 2 + c), (w / 2 - c, -h / 2), (-w / 2 + c, -h / 2), (-w / 2, -h / 2 + c))
    sleeve = Pos(0, 1.99 + 6.0, 0) * Rot(-90, 0, 0) * extrude(prof, 6.0)
    sleeve -= box(-5.6, 5.6, 3.0, 9.0, -1.1, 1.1)                  # tongue slot, closed at the flange
    return p + sleeve

if __name__ == '__main__':
    out = sys.argv[1]
    parts = []
    for i in range(4): parts.append(Pos(-27 + i * 18, 0, 0) * rj45())
    for i in range(2): parts.append(Pos(-18 + i * 36, 0, 22) * hdmi())
    plate = Compound(children=parts)
    plate = Rot(-90, 0, 0) * plate                                  # flange on the bed (z up = out of the jack)
    bb = plate.bounding_box(); plate = Pos(-bb.min.X, -bb.min.Y, -bb.min.Z) * plate
    export_stl(plate, out); print('saved', out, plate.bounding_box().size)
