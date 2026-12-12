"""2U standard 10-inch rack enclosure for the Pi 5 + AI HAT+ 2, with the Waveshare Pi5 Connector Adapter (F)
beside the Pi: the face plate and the enclosure are one part, with a separate vented lid.

Two-piece like the 52Pi P33 tall case Shamit sent (a base with walls and a vented lid), made wider for the
adapter (F) and taller for the AI HAT+ 2 on its 16 mm stacking header with the Argon THRML 30 mm cooler
under it. His uploaded case files are not changed or copied.

Frame (same as panels10.py): x across (+x to the right seen from the front), y up, z back from the front.
case_base(): floor at y 0, front wall at z 0..2.5, ports face the front. Units: mm.
rack_enclosure_std(): that base fused to the back of a 2U face, floor along the bottom edge of the panel.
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
# Round 15 (your photo): seen from OUTSIDE the port window, a real Pi 5 lying component side up has its USB-C and
# micro-HDMI edge, and so the adapter (F), on the LEFT, with its Ethernet jack the port nearest the adapter.
# This frame is right-handed (x across, y up, z in from the window), so a viewer outside the window has -x on the
# right and +x on the left: the adapter goes at +x and the Pi at -x. (Until round 14 they were the other way round,
# a mirror image: the boards fitted their screws, but the Pi's plug edge faced the wall, away from the adapter.)
PI_X0 = XI0 + 3.0             # -55.25
PI_X1 = PI_X0 + PI_W          # 0.75: the Pi's USB-C / micro-HDMI edge
AD_X0 = PI_X1 + GAP           # 3.75: the adapter's plug edge, facing the Pi
AD_X1 = AD_X0 + AD_W          # 56.25
XI1 = AD_X1 + 2.0             # 58.25
PI_Z0 = T + 1.85              # 4.35: Pi port edge. Round 15: set so the adapter's deepest jack face (3.8 mm overhang) is
                              # flush with the outside of the port wall (case z 0, the back face of the rack stack).
                              # The Pi's USB/Ethernet faces (about 2 mm overhang) then sit 2.35 mm inside the 2.5 mm wall.
# 12 Dec (round 15): the adapter's USB-C plug is 7.7 mm from its far hole pair and the Pi's USB-C socket is 7.7 mm from
AD_Z0 = PI_Z0 - 0.55          # 3.80: adapter port edge (its jacks overhang 3.3-3.8 mm, out through the window)
ZI1 = 98.0                    # inner depth, kept as before (room at the rear for the lid screw posts)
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

# Waveshare's drawing (as the October holder, waveshare_f_holder.py): holes at x_d 24.05 / 82.05 from the ports end,
# y_d 3.0 / 49.5 from the plug edge. Here the ports end faces the window (z = AD_Z0) and the plug edge faces the Pi (x = AD_X0).
AD_HOLES_D = [(24.05, 3.0), (82.05, 3.0), (24.05, 49.5), (82.05, 49.5)]
AD_HOLES = [(AD_X0 + yd, AD_Z0 + xd) for xd, yd in AD_HOLES_D]
# 12 Dec: the board's holes measure 2.84-2.97 (M2.5 clearance, DIMENSIONS_adapter_F.txt). Printables cases for Waveshare
# Pi 5 boards use M2.5 heat-set inserts with M2.5 screws, so the bosses now take M2.5 x 4 (OD 3.5) inserts:
# 3.5 hole, 5.0 deep (1 mm below the insert for melt), in 7 mm bosses, and the board goes on with M2.5 x 6 pan heads.
# Round 15: Waveshare gives no assembled gap between the two boards, and the plugs reach only 6.4 mm past the adapter's
# edge, so fixed bosses 3 mm from the Pi could leave the plugs half in. The adapter now FLOATS across x: its four pads
# have 2.9 mm slots that let it slide AD_FLOAT mm toward the Pi, with a captive M2.5 nut in a channel under each slot.
# Plug the adapter into the Pi first, then tighten the four M2.5 x 6 pan heads from above.
AD_FLOAT = 3.0                # travel toward the Pi (-x): board gap 3.0 (as drawn, AD_X0) down to 0.0
AD_PAD_W = 8.5                # pad width along z
AD_SLOT = 2.9                 # M2.5 clearance slot
NUT_AF, NUT_T = 5.0, 2.0      # M2.5 hex nut (DIN 934): 5.0 across flats, 2.0 thick
NUT_CH_W, NUT_CH_H = 5.3, 2.6 # nut channel: the nut slides along x but cannot turn
NUT_CH_Y0 = T + 1.0           # channel floor; 2.4 mm of pad above it under the board
AD_SCREW_L = 6.0              # M2.5 x 6 pan head: 1.6 board + 2.4 pad + 2.0 nut
AD_BOSS = AD_PAD_W            # old names, kept for older scripts
AD_INSERT_D = AD_INSERT_DEPTH = AD_INSERT_L = 0.0
AD_PILOT, AD_PILOT_DEPTH = AD_SLOT, 0.0
PI_CLEAR = 2.9                # M2.5 clearance through the floor and the Pi bosses (FDM holes print ~0.1-0.2 small)
PI_HOLES = [(PI_X0 + 3.5 + dx, PI_Z0 + 23.5 + dz) for dx in (0, 49) for dz in (0, 58)]
# port window (x0, x1, y0, y1). Round 15: no bar. The adapter's HDMI jack slides to within 1.6 mm of the Pi's ports and
# every plug has to pass through the wall, so the window is one opening; its top is 1.5 mm higher to allow for bridge sag.
WIN = (PI_X0 - 1.0, AD_X1 + 1.0, PCB_TOP - 1.2, PCB_TOP + 19.0)
WIN_BAR = None
LID_SCREWS = [(XI0 + POST / 2, ZI1 - POST / 2), (XI1 - POST / 2, ZI1 - POST / 2)]


RACK_HEATSINK_ROOM = 30.0     # the rack enclosure has room to spare in 2U: 30 mm above the HAT


def configure(heatsink_room):
    """Set the room above the AI HAT+ 2 board; the walls, vents and lid follow."""
    global HEATSINK_ROOM, YI1, H_BASE
    HEATSINK_ROOM = heatsink_room
    YI1 = HAT_TOP + HEATSINK_ROOM + 3.0
    H_BASE = YI1
    DIMS.update(H=H_BASE + T, inner=(XI1 - XI0, YI1 - T, ZI1 - T), heatsink_room=HEATSINK_ROOM)


def case_base(tabs=True):
    x0, x1 = XI0 - T, XI1 + T
    b = box(x0, x1, 0, H_BASE, 0, D) - box(XI0, XI1, T, H_BASE + 1, T, ZI1)
    # floor tabs, two per side
    for zc in (TAB_Z if tabs else ()):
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
        b -= cyl_y(hx, hz, -1, T + STAND + 2, PI_CLEAR)
        b -= Pos(hx, 0, hz) * Rot(-90, 0, 0) * Cone(2.9, PI_CLEAR / 2, 1.5, align=(Align.CENTER, Align.CENTER, Align.MIN))
    # adapter (F): four slotted pads on Waveshare's hole pattern (58 x 46.5). Each has a 2.9 mm slot along x and a nut
    # channel under it, open at one end (inner pads away from the Pi, outer pads toward it) to drop the M2.5 nut in.
    # The board slides toward the Pi (-x), so each slot runs from hx - AD_FLOAT to hx.
    for hx, hz in AD_HOLES:
        b += box(hx - AD_FLOAT - 3.5, hx + 3.5, T - 0.01, T + STAND, hz - AD_PAD_W / 2, hz + AD_PAD_W / 2)
    for hx, hz in AD_HOLES:
        b -= box(hx - AD_FLOAT - AD_SLOT / 2, hx + AD_SLOT / 2, NUT_CH_Y0, T + STAND + 1, hz - AD_SLOT / 2, hz + AD_SLOT / 2) \
            + cyl_y(hx, hz, NUT_CH_Y0, STAND + 1, AD_SLOT) + cyl_y(hx - AD_FLOAT, hz, NUT_CH_Y0, STAND + 1, AD_SLOT)
        inner = hx < (AD_X0 + AD_X1) / 2
        cx0, cx1 = (hx - AD_FLOAT - 3.1, hx + 6.0) if inner else (hx - AD_FLOAT - 6.0, hx + 3.1)
        b -= box(cx0, cx1, NUT_CH_Y0, NUT_CH_Y0 + NUT_CH_H, hz - NUT_CH_W / 2, hz + NUT_CH_W / 2)
    # back port window: Pi USB x4 + Ethernet, adapter USB-C + RJ45 PoE + HDMI (one opening, no bar)
    b -= box(WIN[0], WIN[1], WIN[2], WIN[3], -1, T + 1)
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


ZO = FACE_T - T                # the base's front wall sits inside the back of the face


def rack_enclosure_std(heatsink_room=RACK_HEATSINK_ROOM):
    """2U standard 10-inch face with the Pi enclosure built onto its back. Printed floor down."""
    configure(heatsink_room)
    face, h = P10.std_face(2)
    yb = -h / 2
    body = face + Pos(0, yb, ZO) * case_base(tabs=False)
    # port window through the face (one opening, no bar)
    body -= box(WIN[0], WIN[1], yb + WIN[2], yb + WIN[3], -1, FACE_T + 1)
    # front air intake into the enclosure above the window (the rear vents are the exhaust)
    v0, v1 = yb + WIN[3] + 5, yb + YI1 - 4
    for i in range(16):
        x = XI0 + 5 + i * 8.0
        if x > XI1 - 4:
            break
        body -= vslot_xy(x, (v0 + v1) / 2, v1 - v0, 4.0)
    # face vents outside the enclosure
    for side in (-1, 1):
        for i in range(4):
            x = side * (XI1 + T + 9 + i * 8.0)
            if abs(x) > P10.STD_EAR_X - 11:
                break
            body -= vslot_xy(x, 0, h - 26, 4.0)
    # gussets from the face to the enclosure side walls
    for gx in (XI0 - T - 3, XI1 + T):
        body += extrude(Plane.YZ.offset(gx) * make_face(Polyline(
            (yb, FACE_T - 0.01), (yb + YI1 - 6, FACE_T - 0.01), (yb, FACE_T + 35), close=True)), 3.0)
    info = dict(h=h, encl_W=W, encl_H=H_BASE + T, encl_D=ZO + D, inner=(XI1 - XI0, YI1 - T, ZI1 - T),
                heatsink_room=HEATSINK_ROOM, yb=yb)
    return body, info


def rack_lid():
    """The case lid, cut back at the front so it clears the back of the face by 0.3 mm. Printed top down."""
    return case_lid() - box(-200, 200, -20, 20, -1, (FACE_T - ZO) + 0.3)


def rack_assembly():
    """Enclosure and lid in the panel frame, plus the offset that puts case-frame parts in it."""
    encl, info = rack_enclosure_std()
    yb = info['yb']
    lid = Pos(0, yb + H_BASE, ZO) * rack_lid()
    return encl, lid, (0, yb, ZO), info


DIMS = dict(W=W, D=D, H=H_BASE + T, inner=(XI1 - XI0, YI1 - T, ZI1 - T), pcb_top=PCB_TOP, hat_top=HAT_TOP,
            heatsink_room=HEATSINK_ROOM, win=WIN)

if __name__ == '__main__':
    print(DIMS)
    for n, f in (('base', case_base), ('lid', case_lid)):
        p = f(); bb = p.bounding_box(); print(n, p.is_valid, len(p.solids()), [round(v, 2) for v in (bb.size.X, bb.size.Y, bb.size.Z)])
    t, i = case_tray_std(); bb = t.bounding_box(); print('tray', t.is_valid, len(t.solids()), [round(v, 2) for v in (bb.size.X, bb.size.Y, bb.size.Z)], i)
