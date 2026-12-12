"""Pi 5 case for the AI HAT+ 2, with the Waveshare Pi5 Connector Adapter (F) beside the Pi, and a 2U
standard 10-inch rack tray that holds it.

Two-piece like the 52Pi P33 tall case Shamit sent (a base with walls and a vented lid), made wider for the
adapter (F) and taller for the AI HAT+ 2 on its 16 mm stacking header with the Argon THRML 30 mm cooler
under it. His uploaded case files are not changed or copied.

Frame (same as panels10.py): x across (+x to the right seen from the front), y up, z back from the front.
Case: floor at y 0, front wall at z 0..2.5, ports face the front. Units: mm.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build123d import *
from panels import box, vslot_xy, cyl_y, floor_slot, wall_slot, FACE_T
import panels10 as P10

T = 2.5                       # wall, floor and lid thickness
# boards, as in panels.pi_panel: adapter (F) on the left, Pi 5 to its right, 3 mm apart
AD_W, AD_L = 52.5, 86.0       # Waveshare outline drawing
PI_W, PI_L = 56.0, 85.0       # Raspberry Pi 5
GAP = 3.0
XI0 = -58.25                  # inner faces of the side walls
AD_X0 = XI0 + 2.0
AD_X1 = AD_X0 + AD_W
PI_X0 = AD_X1 + GAP
PI_X1 = PI_X0 + PI_W
XI1 = PI_X1 + 3.0             # 58.25
PI_Z0 = T + 1.5               # Pi port edge (USB / Ethernet overhang ~2 mm into the front wall)
AD_Z0 = T + 2.5               # adapter port edge (its jacks overhang 3.8 mm)
ZI1 = max(PI_Z0 + PI_L, AD_Z0 + AD_L) + 7.0     # room at the rear for the lid screw posts
STAND = 6.0                   # PCB underside above the floor top
PCB_TOP = T + STAND + 1.6     # 10.1
HEADER = 16.0                 # AI HAT+ 2 stacking header (Raspberry Pi spec)
HAT_TOP = PCB_TOP + HEADER + 1.6
HEATSINK_ROOM = 16.0          # the HAT's heatsink height is not published: room left above the HAT
YI1 = HAT_TOP + HEATSINK_ROOM + 3.0             # inner top (lid underside)
W = (XI1 - XI0) + 2 * T
D = ZI1 + T
H_BASE = YI1                  # walls reach the lid underside; the lid sits on top
LIP = 2.0                     # lid lip that drops inside the walls
FIT = 0.25
TAB_W, TAB_L = 10.0, 9.0      # floor tabs to screw the case to the rack tray
TAB_Z = (14.0, D - 14.0)
POST = 7.0

PI_HOLES = [(PI_X0 + 3.5 + dx, PI_Z0 + 23.5 + dz) for dx in (0, 49) for dz in (0, 58)]
WIN = (AD_X0 - 1.0, PI_X1 + 1.0, PCB_TOP - 1.2, PCB_TOP + 17.5)   # front port window (x0, x1, y0, y1)
WIN_BAR = (-4.5, 0.0)        # between adapter jacks (end x -4.75) and Pi ports (start x 0.25)
LID_SCREWS = [(XI0 + POST / 2, ZI1 - POST / 2), (XI1 - POST / 2, ZI1 - POST / 2)]


def case_base():
    x0, x1 = XI0 - T, XI1 + T
    b = box(x0, x1, 0, H_BASE, 0, D) - box(XI0, XI1, T, H_BASE + 1, T, ZI1)
    # floor tabs, two per side
    for zc in TAB_Z:
        for tx0, tx1 in ((x0 - TAB_L, x0 + 0.01), (x1 - 0.01, x1 + TAB_L)):
            b += box(tx0, tx1, 0, T, zc - TAB_W / 2, zc + TAB_W / 2)
            hx = (tx0 + tx1) / 2
            b -= cyl_y(hx, zc, -1, T + 2, 3.4)
    # rear corner posts for the two lid screws (behind both boards)
    for px, pz in LID_SCREWS:
        b += box(px - POST / 2, px + POST / 2, T - 0.01, H_BASE, pz - POST / 2, pz + POST / 2)
        b -= cyl_y(px, pz, H_BASE - 10, 11, 2.2)          # M2.5 self-tap pilot, 10 deep
    # Pi bosses: M2.5 x 14 from below, through the Pi into the HAT's 16 mm spacers
    for hx, hz in PI_HOLES:
        b += cyl_y(hx, hz, T - 0.01, STAND + 0.01, 6.5)
        b -= cyl_y(hx, hz, -1, T + STAND + 2, 2.8)
        b -= Pos(hx, 0, hz) * Rot(-90, 0, 0) * Cone(2.9, 1.4, 1.5, align=(Align.CENTER, Align.CENTER, Align.MIN))
    # adapter rails (it is located by its plugs in the Pi's side ports) and zip-tie slots
    for rx in (AD_X0 + 0.5, AD_X1 - 3.5):
        b += box(rx, rx + 3.0, T - 0.01, T + STAND, AD_Z0 + 2, AD_Z0 + AD_L - 4)
    for zc in (AD_Z0 + 18, AD_Z0 + 72):
        b -= box(AD_X0 + 4.0, AD_X0 + 7.5, -1, T + 1, zc - 4, zc + 4)
        b -= box(AD_X1 - 7.5, AD_X1 - 4.0, -1, T + 1, zc - 4, zc + 4)
    # front port window: Pi USB x4 + Ethernet, adapter USB-C + RJ45 PoE + HDMI
    b -= box(WIN[0], WIN[1], WIN[2], WIN[3], -1, T + 1)
    # 4.5 mm bar between the adapter's jacks and the Pi's ports, so the wall above prints as two ~55 mm bridges
    b += box(WIN_BAR[0], WIN_BAR[1], WIN[2] - 0.01, WIN[3] + 0.01, 0, T)
    # rear: microSD slot under the Pi's rear edge, vents
    pc = (PI_X0 + PI_X1) / 2
    b -= box(pc - 8, pc + 8, T + STAND - 4.0, T + STAND + 0.5, ZI1 - 1, D + 1)
    for i in range(12):
        x = XI0 + 9 + i * 9.0
        if x > XI1 - 6:
            break
        b -= box(x - 2, x + 2, PCB_TOP + 4, YI1 - 6, ZI1 - 1, D + 1)
    # side vents at the cooler / HAT level (the THRML fan and the HAT heatsink breathe through them)
    for i in range(8):
        zc = 14 + i * 9.5
        if zc > ZI1 - POST - 6:
            break
        for wx in (XI0 - T, XI1):
            b -= box(wx - 1, wx + T + 1, PCB_TOP + 3, YI1 - 5, zc - 2, zc + 2)
    # floor vents under the Pi and the adapter
    for i in range(5):
        b -= floor_slot(PI_X0 + 10 + i * 9.0, PI_Z0 + 52.5, 40, 4.0, 0, T)
    for i in range(3):
        b -= floor_slot(AD_X0 + 13 + i * 10.0, AD_Z0 + 45, 50, 4.0, 0, T)
    return b


def case_lid():
    """Printed top face down. Frame: lid underside at y 0 (in the assembly it sits at y H_BASE)."""
    x0, x1 = XI0 - T, XI1 + T
    l = box(x0, x1, 0, T, 0, D)
    # lip inside the walls, kept clear of the rear posts and the front window strip
    lip = box(XI0 + FIT, XI1 - FIT, -LIP, 0.01, T + FIT, ZI1 - FIT) - \
        box(XI0 + FIT + 1.6, XI1 - FIT - 1.6, -LIP - 1, 0.02, T + FIT + 1.6, ZI1 - FIT - 1.6)
    for px, pz in LID_SCREWS:
        lip -= box(px - POST / 2 - 0.5, px + POST / 2 + 0.5, -LIP - 1, 0.02, pz - POST / 2 - 0.5, pz + POST / 2 + 0.5)
    l += lip
    for px, pz in LID_SCREWS:
        l -= cyl_y(px, pz, -1, T + 2, 2.9)
        l -= Pos(px, T + 0.01, pz) * Rot(90, 0, 0) * Cone(2.9, 1.45, 1.5, align=(Align.CENTER, Align.CENTER, Align.MIN))
    # vents over the HAT (above the Pi) and over the adapter
    for i in range(10):
        x = PI_X0 + 4 + i * 5.2
        if x > PI_X1 - 3:
            break
        l -= box(x - 1.5, x + 1.5, -1, T + 1, PI_Z0 + 22, PI_Z0 + PI_L - 4)
    for i in range(8):
        x = AD_X0 + 5 + i * 6.0
        if x > AD_X1 - 4:
            break
        l -= box(x - 1.5, x + 1.5, -1, T + 1, AD_Z0 + 12, AD_Z0 + AD_L - 12)
    return l


def case_tray_std():
    """2U standard 10-inch panel with a floor the case screws to; its window lines up with the case's."""
    face, h = P10.std_face(2)
    yb = -h / 2
    FT = 3.0
    yf = yb + FT
    cz0 = FACE_T                         # case front wall against the back of the face
    x0, x1 = XI0 - T - TAB_L - 4, XI1 + T + TAB_L + 4
    body = face
    body += box(x0, x1, yb, yf, FACE_T - 0.01, cz0 + D + 6)
    # rear stop and two side guides
    body += box(XI0 - T, XI1 + T, yf - 0.01, yf + 6, cz0 + D + 0.4, cz0 + D + 4)
    for gx0 in (x0, x1 - 3):
        body += box(gx0, gx0 + 3, yf - 0.01, yf + 25, FACE_T - 0.01, cz0 + D + 6)
    for gx in (x0 - 3, x1):
        body += extrude(Plane.YZ.offset(gx) * make_face(Polyline(
            (yb, FACE_T - 0.01), (yb + 40, FACE_T - 0.01), (yb, FACE_T + 30), close=True)), 3.0)
    # M3 pilots under the case tabs
    for zc in TAB_Z:
        for hx in (XI0 - T - TAB_L / 2, XI1 + T + TAB_L / 2):
            body -= cyl_y(hx, cz0 + zc, yb - 1, FT + 2, 2.8)
    # window: the case's front window, 1 mm bigger all round
    body -= box(WIN[0] - 1, WIN[1] + 1, yf + WIN[2] - 1, yf + WIN[3] + 1, -1, FACE_T + 1)
    # face vents above the window and at the sides
    top = yf + WIN[3] + 6
    for i in range(16):
        x = WIN[0] + 4 + i * 8.0
        if x > WIN[1] - 2:
            break
        body -= vslot_xy(x, (top + h / 2 - 6) / 2, (h / 2 - 6) - top, 4.0)
    for side in (-1, 1):
        for i in range(3):
            x = side * (x1 + 7 + i * 8.0) if side > 0 else (x0 - 7 - i * 8.0)
            if abs(x) > P10.STD_EAR_X - 11:
                break
            body -= vslot_xy(x, 0, h - 26, 4.0)
    # floor vents under the case
    for i in range(9):
        x = XI0 + 10 + i * 12.0
        if x > XI1 - 6:
            break
        body -= floor_slot(x, cz0 + D / 2, D - 30, 5.0, yb, FT)
    info = dict(h=h, case_W=W, case_D=D, case_H=H_BASE + T, tray_depth=cz0 + D + 6, reach=max(abs(x0 - 3), x1 + 3))
    return body, info


def assembly():
    """Case base, lid and tray in the tray's frame, for checks and previews."""
    tray, info = case_tray_std()
    yb = -info['h'] / 2 + 3.0
    base = Pos(0, yb, FACE_T) * case_base()
    lid = Pos(0, yb + H_BASE, FACE_T) * case_lid()
    return tray, base, lid, yb


DIMS = dict(W=W, D=D, H=H_BASE + T, inner=(XI1 - XI0, YI1 - T, ZI1 - T), pcb_top=PCB_TOP, hat_top=HAT_TOP,
            heatsink_room=HEATSINK_ROOM, win=WIN)

if __name__ == '__main__':
    print(DIMS)
    for n, f in (('base', case_base), ('lid', case_lid)):
        p = f(); bb = p.bounding_box(); print(n, p.is_valid, len(p.solids()), [round(v, 2) for v in (bb.size.X, bb.size.Y, bb.size.Z)])
    t, i = case_tray_std(); bb = t.bounding_box(); print('tray', t.is_valid, len(t.solids()), [round(v, 2) for v in (bb.size.X, bb.size.Y, bb.size.Z)], i)
