"""Printable parts for the modular desk shelf. All dimensions come from params.py."""
from build123d import (
    Axis, Box, Cone, Cylinder, Align, GeomType, Plane, Pos, Rot, RectangleRounded,
    SlotOverall, extrude, fillet, chamfer, export_step, export_stl,
)
import params as P

MIN = (Align.CENTER, Align.CENTER, Align.MIN)


def socket_z(H=None):
    return (H or P.PLATE_H) - P.TOP_MARGIN - P.BORE_D / 2


def _plate_blank(thickness=None, H=None):
    """Rounded-rectangle slab, X in [0,t], Y centred, Z in [0,H], round-over on both big faces."""
    H = H or P.PLATE_H
    profile = Plane.YZ * RectangleRounded(P.PLATE_W, H, P.CORNER_R)
    slab = extrude(profile, amount=thickness or P.PLATE_T)
    slab = Pos(0, 0, H / 2) * slab
    big_face_edges = slab.faces().filter_by(Axis.X).edges()
    return fillet(big_face_edges, P.EDGE_R)


def _pocket_tool(bore_d=None, depth=None):
    """Cutting tool along +Z: floor at z=0, mouth at z=depth, 45deg lead-in, extends 1 mm past the mouth."""
    bore_d = bore_d or P.BORE_D
    depth = depth or P.SOCKET_DEPTH
    r = bore_d / 2
    c = P.MOUTH_CHAMFER
    body = Cylinder(r, depth, align=MIN)
    body = fillet(body.edges().filter_by_position(Axis.Z, -0.01, 0.01), P.FLOOR_FILLET)
    lead_in = Pos(0, 0, depth - c) * Cone(r, r + c, c, align=MIN)
    overshoot = Pos(0, 0, depth) * Cylinder(r + c, 1.0, align=MIN)
    return body + lead_in + overshoot


def _cut_sockets(plate, face_x, inward, H=None):
    """Cut the 6 sockets into the face at x=face_x. inward=-1 means the pocket goes toward -X."""
    tool = _pocket_tool()
    # tool axis +Z -> world +X (mouth toward +X); flip for the other face
    along_x = Rot(0, 90, 0) * tool            # floor at x=0, mouth at x=+depth
    if inward < 0:                              # mouth toward +X, pocket extends to -X
        along_x = Pos(face_x - P.SOCKET_DEPTH, 0, 0) * along_x
    else:                                       # pocket on x=0 face: mouth toward -X
        along_x = Pos(face_x + P.SOCKET_DEPTH, 0, 0) * (Rot(0, 180, 0) * along_x)
    for y in P.SOCKET_YS:
        plate = plate - Pos(0, y, socket_z(H)) * along_x
    return plate


SLOT_Z0 = P.TRAY_UNDERSIDE_Z                       # default rung (1.04 in)
SLOT_ZC = P.TRAY_UNDERSIDE_Z + P.SLOT_H / 2


def rung_bottoms(H=None):
    """Slot bottom heights for every usable rung, on the groove pitch, anchored on the default 1.04 in rung."""
    H = H or P.PLATE_H
    top_limit = socket_z(H) - P.DOWEL_D / 2 - P.RUNG_TOP_CLEAR - P.TRAY_T
    out, k = [], -int((SLOT_Z0 - P.RUNG_MIN_Z) // P.RUNG_PITCH)
    while SLOT_Z0 + k * P.RUNG_PITCH <= top_limit + 1e-6:
        out.append(SLOT_Z0 + k * P.RUNG_PITCH); k += 1
    return out


def groove_zs(H=None, slotted=False):
    """Decorative groove heights. With a slot, the groove ladder is anchored so one rung IS the slot."""
    H = H or P.PLATE_H
    step = (P.GROOVE_Z1 - P.GROOVE_Z0) / (P.GROOVE_N - 1)
    top = socket_z(H) - P.BORE_D / 2 - 8.0 - P.GROOVE_W / 2
    anchor = SLOT_ZC if slotted else P.GROOVE_Z0
    zs, k = [], -int((anchor - P.GROOVE_Z0 + 0.5) // step)
    while anchor + k * step <= top + 1e-6:
        z = anchor + k * step
        if z >= P.GROOVE_Z0 - 0.5:
            zs.append(z)
        k += 1
    return zs


def _cut_grooves(plate, H=None, slot_faces=()):
    """Shallow decorative grooves on both faces; the rung that coincides with a slot is skipped on that face."""
    length = P.PLATE_W - 2 * P.GROOVE_END_MARGIN
    zs = groove_zs(H, slotted=bool(slot_faces))
    slot = extrude(Plane.YZ * SlotOverall(length, P.GROOVE_W), amount=P.GROOVE_DEPTH + 0.5)
    for z in zs:
        at_slot = any(abs(z - (zb + P.SLOT_H / 2)) < 0.01 for zb in rung_bottoms(H))
        if "outer" not in slot_faces or not at_slot:      # face at x=0
            plate = plate - Pos(-0.5, 0, z) * slot
        if "inner" not in slot_faces or not at_slot:      # face at x=T
            plate = plate - Pos(P.PLATE_T - P.GROOVE_DEPTH, 0, z) * slot
    return plate


def _slot_tool(zb, H=None):
    """One rectangular slot (open at the front, +Y) from the inner face x=T, with plan-view funnel + small ceiling flare."""
    from build123d import Polygon
    T, d = P.PLATE_T, P.SLOT_DEPTH
    y0, y1 = -P.PLATE_W / 2 + P.SLOT_BACK_WALL, P.PLATE_W / 2 + 1.0
    zt = zb + P.SLOT_H
    body = Pos((T - d + T + 1) / 2, (y0 + y1) / 2, (zb + zt) / 2) * Box(d + 1, y1 - y0, zt - zb)
    f = P.SLOT_FLARE
    wedge = extrude(Plane.YZ * Polygon((P.PLATE_W / 2 - 8, zt), (y1, zt), (y1, zt + f + 0.15), align=None), amount=d + 1)
    fun = Pos(0, 0, zb) * extrude(Plane.XY * Polygon((T - d, P.PLATE_W / 2 - P.SLOT_FUNNEL_LEN), (T - d, y1), (T - d - P.SLOT_FUNNEL, y1), align=None), amount=zt - zb)
    return body + Pos(T - d, 0, 0) * wedge + fun


def _cut_slots(plate, faces, H=None):
    for zb in rung_bottoms(H):
        tool = _slot_tool(zb, H)
        if "inner" in faces:
            plate = plate - tool
        if "outer" in faces:
            plate = plate - tool.mirror(Plane.YZ.offset(P.PLATE_T / 2))
    return plate


def end_plate(H=None, slot=False):
    """End leg: sockets on the inner face (x=T) only; optional tray slot on the same face.
    Print the outer face (x=0) on the bed."""
    p = _plate_blank(H=H)
    p = _cut_sockets(p, P.PLATE_T, inward=-1, H=H)
    p = _cut_grooves(p, H, ("inner",) if slot else ())
    if slot:
        p = _cut_slots(p, ("inner",), H)
    p.label = "end_plate_tray" if slot else "end_plate"
    return p


def middle_leg(H=None, slot=False):
    """Centre leg: sockets on both faces, a MID_WEB-thick wall between them, no foot; optional slots on both faces."""
    p = _plate_blank(H=H)
    p = _cut_sockets(p, P.PLATE_T, inward=-1, H=H)
    p = _cut_sockets(p, 0.0, inward=+1, H=H)
    p = _cut_grooves(p, H, ("inner", "outer") if slot else ())
    if slot:
        p = _cut_slots(p, ("inner", "outer"), H)
    p.label = "middle_leg_tray" if slot else "middle_leg"
    return p


def calibration_plate():
    """8 through-holes 22.0..22.7 mm in a plate as thick as the real sockets are deep. Labels engraved."""
    from build123d import Text
    cols, rows = 4, 2
    cell_x, cell_y = 34.0, 40.0
    w, h = cols * cell_x + 6, rows * cell_y + 6
    t = P.SOCKET_DEPTH
    plate = Box(w, h, t, align=(Align.CENTER, Align.CENTER, Align.MIN))
    plate = fillet(plate.edges().filter_by(Axis.Z), 4)
    for idx, d in enumerate(P.CAL_DIAMETERS):
        col, row = idx % cols, idx // cols
        cx = (col - (cols - 1) / 2) * cell_x
        cy = ((rows - 1) / 2 - row) * cell_y
        plate = plate - Pos(cx, cy + 3, 0) * _through_tool(d, t)
        label = extrude(Text(f"{d:.1f}", font_size=5, align=(Align.CENTER, Align.CENTER)), amount=0.5)
        plate = plate - Pos(cx, cy + 3 - (d / 2 + 4.5), t - 0.4) * label
    plate.label = "calibration_plate"
    return plate


def _through_tool(d, t):
    """Through-hole with 45deg lead-in chamfer on both faces."""
    r = d / 2
    c = P.MOUTH_CHAMFER
    body = Pos(0, 0, -1) * Cylinder(r, t + 2, align=MIN)
    top = Pos(0, 0, t - c) * Cone(r, r + c + 0.5, c + 0.5, align=MIN)
    bot = Pos(0, 0, c) * Rot(180, 0, 0) * Cone(r, r + c + 0.5, c + 0.5, align=MIN)
    return body + top + bot


def socket_coupon():
    """One blind socket with the real depth / floor fillet / chamfer. Print mouth up."""
    blank = Box(40, 40, P.SOCKET_DEPTH + 3, align=(Align.CENTER, Align.CENTER, Align.MIN))
    blank = fillet(blank.edges().filter_by(Axis.Z), 4)
    tool = Pos(0, 0, 3) * _pocket_tool()
    c = blank - tool
    c.label = "socket_coupon"
    return c


def cover(bay=None, clearance=None, H=None):
    """Saddle top cover. Outer profile = the plates' rounded profile (so it blends into the legs),
    top flush with the plate tops, underside = 6 channels that wrap the dowels down to their centre-line,
    leaving fins between and skirts outside. Length = bay - 2*END_GAP. Print top face on the bed."""
    bay = bay or P.COVER_BAY
    cut_d = P.DOWEL_D + (P.COVER_CLEARANCE if clearance is None else clearance)
    length = bay - 2 * P.COVER_END_GAP
    H = H or P.PLATE_H
    szr = socket_z(H)
    blank = _plate_blank(length, H)
    keep = Pos(0, 0, szr) * Box(length + 2, P.PLATE_W + 2, H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    keep = Pos(length / 2, 0, 0) * keep
    c = blank & keep
    for y in P.SOCKET_YS:
        ch = Pos(length / 2, y, szr) * (Rot(0, 90, 0) * Cylinder(cut_d / 2, length + 4))
        c = c - ch
    if P.FIN_TIP_CHAMFER > 0:
        tips = c.edges().filter_by(Axis.X).filter_by_position(Axis.Z, szr - 0.01, szr + 0.01)
        tips = [e for e in tips if abs(e.center().Y) < P.PLATE_W / 2 - 1.0]
        c = chamfer(tips, P.FIN_TIP_CHAMFER)
    c.label = "cover"
    return c


def tray_rails(bay=None, t_extra=0.0):
    """Convex hull point lists (x,y,z) of the two tabs (base extension) with the nose taper, tray frame."""
    bay = bay or P.COVER_BAY
    d, tt, c = P.TRAY_DEPTH, P.TAB_T + t_extra, P.TRAY_NOSE_CHAMFER
    out = []
    for sx in (-1, 1):
        o = sx * (bay / 2 + P.TRAY_ENGAGE)
        i = sx * (bay / 2 - P.TAB_GAP - P.WALL_W)
        poly = [(i, 0), (o - sx * c, 0), (o, c), (o, d), (i, d)]
        out.append([(x, y, z) for (x, y) in poly for z in (0, tt)])
    return out


def tray_boxes(bay=None):
    """Tray body as boxes (cx, cy, cz, hx, hy, hz); tabs come from tray_rails. Local frame: x centred, y in [0,d], z in [0,T]."""
    bay = bay or P.COVER_BAY
    d, t, bt = P.TRAY_DEPTH, P.TRAY_T, P.TRAY_BASE_T
    xi = bay / 2 - P.TAB_GAP                         # outer face of the side walls
    boxes = [(0, d / 2, bt / 2, xi, d / 2, bt / 2)]                                      # base plate between the legs
    for sx in (-1, 1):                                                                   # full-height side walls
        boxes.append((sx * (xi - P.WALL_W / 2), d / 2, t / 2, P.WALL_W / 2, d / 2, t / 2))
    for y in (P.TRAY_RIM_W / 2, d - P.TRAY_RIM_W / 2):                                   # front / back rims
        boxes.append((0, y, t / 2, xi, P.TRAY_RIM_W / 2, t / 2))
    ix, iy = xi - P.WALL_W, d - 2 * P.TRAY_RIM_W
    rh = t - bt
    kx = int((ix - P.TRAY_RIB_W / 2) // P.TRAY_RIB_PITCH)
    for k in range(-kx, kx + 1):                                                         # ribs along Y
        boxes.append((k * P.TRAY_RIB_PITCH, d / 2, bt + rh / 2 - 0.005, P.TRAY_RIB_W / 2, iy / 2 + 0.01, rh / 2 + 0.005))
    ky = int((iy / 2 - P.TRAY_RIB_W / 2) // P.TRAY_RIB_PITCH)
    for k in range(-ky, ky + 1):                                                         # ribs along X
        boxes.append((0, d / 2 + k * P.TRAY_RIB_PITCH, bt + rh / 2 - 0.005, ix + 0.01, P.TRAY_RIB_W / 2, rh / 2 + 0.005))
    return boxes


def tray(bay=None):
    """Sliding sub-shelf: 3 mm base with 3 mm tabs that ride in ANY leg slot, 4 mm full-height side walls, raised
    waffle ribs, front/back rims. Flat underside: print as modelled (base on the bed), no supports."""
    from build123d import Polygon
    bay = bay or P.COVER_BAY
    solid = None
    for cx, cy, cz, hx, hy, hz in tray_boxes(bay):
        b = Pos(cx, cy, cz) * Box(2 * hx, 2 * hy, 2 * hz)
        solid = b if solid is None else solid + b
    for pts in tray_rails(bay):                                                      # tabs with nose taper
        poly = [(x, y) for (x, y, z) in pts if z == 0]
        tab = extrude(Plane.XY * Polygon(*[(x, y) for x, y in dict.fromkeys(poly)], align=None), amount=P.TAB_T)
        if tab.bounding_box().min.Z < -0.01:                                      # clockwise polygon extrudes downward
            tab = Pos(0, 0, P.TAB_T) * tab
        solid = solid + tab
    solid = solid.clean()
    solid = chamfer(solid.edges().filter_by_position(Axis.Z, -0.01, 0.01), 0.5)     # elephant-foot relief on the bed side
    solid.label = "tray"
    return solid


def hanging_wall(barb_half=None, wall_h=None):
    """Plate (leg profile, 6 decorative grooves) that hangs UNDER the dowel row. Frame: X thickness, Y centred, Z up with the
    plate bottom at z=0 and the saddle plane at z=WALL_H; dowel centre-line at z = WALL_H + WALL_SEAT.
    Top: 6 scallops cradle the dowels from below; 5 split-arrowhead fingers rise through the dowel gaps and snap open above the
    throat; 2 rigid posts outside the outermost dowels stop sideways drift. Print with the x=0 face on the bed (layers in the
    finger plane, so the prongs bend along their filaments)."""
    from build123d import Polygon, Cylinder
    wall_h = wall_h or P.WALL_H
    bh = P.FINGER_BARB_HALF if barb_half is None else barb_half
    zc = wall_h + P.WALL_SEAT
    plate = _plate_blank(H=wall_h)
    plate = _cut_grooves(plate, wall_h, ())
    n, T = P.FINGER_NECK, P.PLATE_T
    zb, zt_ = P.FINGER_BARB_Z, P.FINGER_TOP_Z
    z0 = wall_h - 1.0                                                   # start inside the plate for a solid union
    gaps = [(i - (P.N_DOWELS - 2) / 2) * P.PITCH for i in range(P.N_DOWELS - 1)]
    for yg in gaps:
        pts = [(-n, z0), (n, z0), (n, zc + zb - P.FINGER_BARB_RISE), (bh, zc + zb), (bh, zc + zb + 1.4), (P.FINGER_TIP_HALF, zc + zt_), (-P.FINGER_TIP_HALF, zc + zt_),
               (-bh, zc + zb + 1.4), (-bh, zc + zb), (-n, zc + zb - P.FINGER_BARB_RISE)]
        plate = plate + Pos(0, yg, 0) * extrude(Plane.YZ * Polygon(*pts, align=None), amount=T)
    r_out = P.DOWEL_D / 2 + P.WALL_CRADLE_CLEAR
    ys = [(i - (P.N_DOWELS - 1) / 2) * P.PITCH for i in range(P.N_DOWELS)]
    for sy in (-1, 1):                                                  # rigid posts
        y_in = ys[-1] + P.DOWEL_D / 2 + P.POST_Y0
        h = zc + P.POST_TOP_Z - (wall_h - 3.0)
        post = Pos(T / 2, sy * (y_in + P.POST_Y1) / 2, wall_h - 3.0) * Box(T, P.POST_Y1 - y_in, h, align=(Align.CENTER, Align.CENTER, Align.MIN))
        plate = plate + post
    for y in ys:                                                        # scallops cradling the dowels
        plate = plate - Pos(T / 2, y, zc) * (Rot(0, 90, 0) * Cylinder(r_out, T + 2))
    for yg in gaps:                                                     # split the finger into two prongs
        slit_bot = wall_h - P.FINGER_SLIT_DEPTH
        sl = Pos(T / 2, yg, (slit_bot + zc + zt_ + 1) / 2) * Box(T + 2, P.FINGER_SLIT, zc + zt_ + 1 - slit_bot)
        rd = Pos(T / 2, yg, slit_bot) * (Rot(0, 90, 0) * Cylinder(P.FINGER_SLIT / 2, T + 2))
        plate = plate - (sl + rd)
        for sg in (-1, 1):                                              # relief beside each prong: without it the prong is welded to the plate and only ~11 mm can flex
            yr = yg + sg * (n + P.FINGER_RELIEF / 2)
            rl = Pos(T / 2, yr, (slit_bot + wall_h + 1) / 2) * Box(T + 2, P.FINGER_RELIEF, wall_h + 1 - slit_bot)
            rr = Pos(T / 2, yr, slit_bot) * (Rot(0, 90, 0) * Cylinder(P.FINGER_RELIEF / 2, T + 2))
            plate = plate - (rl + rr)
    plate.label = "hanging_wall"
    return plate


def _prism(plane, pts, amount):
    """Extrude a polygon along the plane normal regardless of point order (clockwise polygons would otherwise extrude backwards)."""
    from build123d import Polygon
    area = sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))
    pts = list(pts) if area > 0 else list(reversed(pts))
    return extrude(plane * Polygon(*pts, align=None), amount=amount)


def back_plate(length=None, barb_half=None):
    """Thin curled back sheet. Frame: X along the dowels (0..length), Y=0 on the centre of the dowel gap it hangs in, Z=0 on the
    dowel centre-line. A saddle cap cradles the two neighbouring dowels, a stem holds two split snap blocks (same arrowhead
    as the hanging wall) at both ends of the top strip, the sheet hangs below with a J curl at the bottom. Print standing on
    its x=0 end: everything is a vertical extrusion of the YZ profile, the block wings are chamfered in plan (no supports)."""
    from build123d import Polygon, Cylinder
    L = length or P.BACK_LEN
    zc = 0.0
    n, bh, zb, zt_ = P.FINGER_NECK, (P.FINGER_BARB_HALF if barb_half is None else barb_half), P.FINGER_BARB_Z, P.FINGER_TOP_Z
    B_ = P.BACK_BLOCK
    seat = -P.WALL_SEAT                                                  # cap top plane
    # --- saddle cap + stem (full length) ---
    cap = _prism(Plane.YZ, [(-P.BACK_CAP_HALF, seat), (P.BACK_CAP_HALF, seat), (P.BACK_CAP_HALF, P.BACK_CAP_Z0),
                            (P.BACK_STEM_HALF, P.BACK_CAP_Z0), (P.BACK_STEM_HALF, P.BACK_STEM_Z0),
                            (-P.BACK_STEM_HALF, P.BACK_STEM_Z0), (-P.BACK_STEM_HALF, P.BACK_CAP_Z0), (-P.BACK_CAP_HALF, P.BACK_CAP_Z0)], L)
    # --- neck strip (full length, flat top) ---
    neck = _prism(Plane.YZ, [(-n, seat - 1.0), (n, seat - 1.0), (n, zt_ - 1.0), (n - 0.8, zt_), (-n + 0.8, zt_), (-n, zt_ - 1.0)], L)
    # --- heads (wings) at both ends, chamfered in plan so the far block needs no support ---
    head_pts = [(-n, seat - 1.0), (n, seat - 1.0), (n, zb - P.FINGER_BARB_RISE), (bh, zb), (bh, zb + 1.4), (P.FINGER_TIP_HALF, zt_),
                (-P.FINGER_TIP_HALF, zt_), (-bh, zb + 1.4), (-bh, zb), (-n, zb - P.FINGER_BARB_RISE)]
    head = _prism(Plane.YZ, head_pts, L)
    ch = bh - n
    def block_mask(x_lo, x_hi, inner_low):                               # plan prism: full width at the outer end, 45 deg taper at the inner end
        if inner_low:
            pts = [(x_lo, -n), (x_lo + ch, -bh), (x_hi, -bh), (x_hi, bh), (x_lo + ch, bh), (x_lo, n)]
        else:
            pts = [(x_hi, -n), (x_hi - ch, -bh), (x_lo, -bh), (x_lo, bh), (x_hi - ch, bh), (x_hi, n)]
        return Pos(0, 0, -60) * _prism(Plane.XY, pts, 120)
    m1, m2 = block_mask(-1.0, B_, False), block_mask(L - B_, L + 1.0, True)
    blocks = (head & m1) + (head & m2)
    # --- sheet + J curl ---
    t, rc, tail = P.BACK_T, P.BACK_LIP_R, P.BACK_LIP_TAIL
    z_a = -P.BACK_H + rc + t / 2
    sheet = Pos(L / 2, 0, (P.BACK_STEM_Z0 + 2.0 + z_a) / 2) * Box(L, t, (P.BACK_STEM_Z0 + 2.0) - z_a)
    ring = Pos(L / 2, rc, z_a) * (Rot(0, 90, 0) * (Cylinder(rc + t / 2, L) - Cylinder(rc - t / 2, L)))
    quad = Pos(L / 2, rc / 2 + 1.0, z_a - rc / 2 - 1.0) * Box(L + 2, rc + 2.0, rc + 2.0)
    curl = ring & Pos(0, 0, 0) * quad
    curl = curl & (Pos(L / 2, rc / 2 - t, z_a - rc / 2) * Box(L + 2, rc + t * 2, rc + 2.0))
    tail_b = Pos(L / 2, rc + tail / 2, z_a - rc) * Box(L, tail, t)
    body = cap + neck + blocks + sheet + curl + tail_b
    # --- scallops cradling the two dowels, then slit + relief slots through the blocks' prongs ---
    r_out = P.DOWEL_D / 2 + P.WALL_CRADLE_CLEAR
    for y in (-P.PITCH / 2, P.PITCH / 2):
        body = body - Pos(L / 2, y, zc) * (Rot(0, 90, 0) * Cylinder(r_out, L + 2))
    slit_bot = P.BACK_STEM_Z0 + P.FINGER_SLIT / 2 + 1.6
    top = zt_ + 1
    slit = Pos(L / 2, 0, (slit_bot + top) / 2) * Box(L + 2, P.FINGER_SLIT, top - slit_bot)
    slit = slit + Pos(L / 2, 0, slit_bot) * (Rot(0, 90, 0) * Cylinder(P.FINGER_SLIT / 2, L + 2))
    body = body - slit
    for sg in (-1, 1):
        yr = sg * (n + P.FINGER_RELIEF / 2)
        rl = Pos(L / 2, yr, (slit_bot + seat + 1) / 2) * Box(L + 2, P.FINGER_RELIEF, seat + 1 - slit_bot)
        rr = Pos(L / 2, yr, slit_bot) * (Rot(0, 90, 0) * Cylinder(P.FINGER_RELIEF / 2, L + 2))
        body = body - (rl + rr)
    body.label = "back_plate"
    return body


def print_orientation(part):
    """Rotate a plate so its x=0 face is on the bed (z=0), sockets/pockets opening upward."""
    r = Rot(0, -90, 0) * part              # (x,y,z)->(-z,y,x): thickness axis becomes up
    bb = r.bounding_box()
    return Pos(-bb.min.X, -bb.min.Y, -bb.min.Z) * r


def export(part, name, step=True, stl=True, to_print=False, root=None):
    import os
    root = root or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "exports")
    obj = print_orientation(part) if to_print else part
    if step:
        export_step(part, os.path.join(root, "step", f"{name}.step"))
    if stl:
        export_stl(obj, os.path.join(root, "stl", f"{name}.stl"), tolerance=0.01, angular_tolerance=0.1)
