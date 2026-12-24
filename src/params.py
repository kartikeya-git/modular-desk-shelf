"""Single source of truth for every dimension of the modular desk shelf (mm).

Frame used for all parts (shelf / "use" orientation):
  X = along the dowels (plate thickness), Y = across the shelf (plate width), Z = up.
  Plate occupies X in [0, T], Y in [-W/2, W/2], Z in [0, H].
  Sockets open on the face at X = T ("inner" face); the middle leg also has them on X = 0.
Distances between plates and dowel lengths are NOT in here on purpose: they are free.
"""
IN = 25.4

# ---- plate envelope (from the design renders: 8.2 in x 3.36 in x 0.75 in) ----
PLATE_W = 8.2 * IN       # 208.28
PLATE_H = 3.36 * IN      # 85.344
PLATE_T = 0.75 * IN      # 19.05
CORNER_R = 10.0          # in-plane corner radius of the rounded rectangle
EDGE_R = 1.5             # soft round-over on the perimeter of both big faces

# ---- dowel sockets ----
DOWEL_D = 22.0
CLEARANCE = 0.30         # diametral; tune with the calibration plate
BORE_D = DOWEL_D + CLEARANCE
N_DOWELS = 6
PITCH = 33.0             # centre-to-centre
SOCKET_DEPTH = 8.5       # every socket, every part: middle leg keeps a (T - 2*depth) web
MOUTH_CHAMFER = 0.6      # 45 deg lead-in at the socket mouth (also hides elephant foot)
FLOOR_FILLET = 0.4       # small radius at the socket floor (1.0 stopped the dowel 0.3-0.5 mm short in the Jolt drop test)
TOP_MARGIN = 8.0         # plate top edge -> top of dowel

# ---- decorative grooves (both big faces, below the dowel row) ----
GROOVE_N = 6
GROOVE_W = 1.6
GROOVE_DEPTH = 0.8
GROOVE_Z0 = 9.0          # centre of lowest groove
GROOVE_Z1 = 43.0         # centre of highest groove
GROOVE_END_MARGIN = 14.0 # groove ends stop this far from the plate sides

# ---- derived ----
SOCKET_Z = PLATE_H - TOP_MARGIN - BORE_D / 2
SOCKET_YS = [(i - (N_DOWELS - 1) / 2) * PITCH for i in range(N_DOWELS)]
SIDE_WALL = (PLATE_W - ((N_DOWELS - 1) * PITCH + BORE_D)) / 2
WEB_BETWEEN_SOCKETS = PITCH - BORE_D
MID_WEB = PLATE_T - 2 * SOCKET_DEPTH

# ---- test-fit parts ----
CAL_DIAMETERS = [22.0, 22.1, 22.2, 22.3, 22.4, 22.5, 22.6, 22.7]

# ---- top cover (saddle panel that sits on the dowels) ----
COVER_BAY = 6.0 * IN        # clear gap between the two legs it spans (reference render: 6 in)
COVER_END_GAP = 0.25        # air gap to each leg
COVER_CLEARANCE = 0.70      # diametral extra over DOWEL_D (cut D = 22.7): FDM concave arcs print ~0.15 mm small
COVER_Z_BOTTOM = SOCKET_Z   # fins/skirts stop at the dowel centre-line
COVER_CUT_D = DOWEL_D + COVER_CLEARANCE
FIN_TIP_CHAMFER = 2.0       # 45 deg lead-in on the fin tips so the cover self-centres when set down (0 = off)

# ---- sub-shelf: sliding tray that rides in slots cut into the legs ----
# From the renders: desk -> tray underside = 1.04 in; tray top -> dowel underside = 1.85 in.
TRAY_UNDERSIDE_Z = 1.04 * IN
TRAY_CLEAR = 1.85 * IN
TRAY_T = 8.0                 # tray thickness (rails, rims and rib tops); 6.0 sagged 0.86 mm at 5 kg, 8.0 sags 0.37 mm
TRAY_BASE_T = 3.0            # solid base plate under the waffle; its side extensions are the tabs that ride in the slots
TRAY_RIB_W = 1.6             # = 4 perimeters of a 0.4 nozzle
TRAY_RIB_PITCH = 12.0
TRAY_RIM_W = 4.0             # solid raised rim at the front/back
TRAY_DEPTH = 202.0          # along Y: slot runs from the back wall to the front edge (202.28), tray ends flush
TRAY_ENGAGE = 6.0            # how far each rail goes into a slot
TAB_T = TRAY_BASE_T          # tab thickness = base thickness
WALL_W = 4.0                 # solid side wall inside the bay (full tray height)
TAB_GAP = 1.5                # wall stays this far from each leg face
SLOT_DEPTH = 7.5             # into the leg face (1.5 mm of axial play for bay-length error); middle leg keeps a 4.05 mm web
SLOT_H = TAB_T + 0.8        # 0.8 mm headroom: the tray rests on the slot floor; absorbs +0.3 mm print error on the tray plus leg-height scatter
SLOT_BACK_WALL = 6.0         # slot stops this far from the leg's back edge (hard stop), open at the front (+Y)
SLOT_FLARE = 0.5             # ceiling lead-in at the slot mouth

# leg height for the tray variant: desk -> top of plate
LEG_H_TRAY = TRAY_UNDERSIDE_Z + TRAY_T + TRAY_CLEAR + DOWEL_D + (BORE_D - DOWEL_D) / 2 + TOP_MARGIN
TRAY_NOSE_CHAMFER = 3.0      # 45 deg plan-view taper on the leading rail corners
SLOT_FUNNEL = 1.5            # extra slot depth at the mouth, tapering to zero over SLOT_FUNNEL_LEN
SLOT_FUNNEL_LEN = 12.0

# every decorative groove of the leg is a usable shelf position ("rung"): slot ladder at the groove pitch
RUNG_PITCH = (GROOVE_Z1 - GROOVE_Z0) / (GROOVE_N - 1)     # 6.8 mm
RUNG_MIN_Z = 8.0             # lowest slot bottom (keeps a foot under it)
RUNG_TOP_CLEAR = 10.0        # tray top stays this far below the dowel underside

# ---- hanging wall: plate under the dowel row, snap-in comb fingers through the gaps between dowels ----
WALL_H = 2.9 * IN            # plate height below the saddle plane (73.7 mm); bottom stays ~12 mm above the desk on the tray-height legs
WALL_SEAT = 6.0              # saddle plane sits this far below the dowel centre-line
WALL_CRADLE_CLEAR = 0.35     # radial clearance of the scallops that cradle each dowel from below
FINGER_NECK = 3.4            # neck half-width (prong 1.8 + half the slit)
FINGER_SLIT = 3.2            # slit between the two prongs (lets the head squeeze 2 x ~1 mm)
FINGER_SLIT_DEPTH = 24.0     # slit goes this far below the saddle plane -> prong length ~35 mm
FINGER_BARB_HALF = 6.4       # head half-width (gap half-width is 6.4 at 4.6 mm above the dowel centre-line)
FINGER_BARB_Z = 5.2          # height of the barb corner above the dowel centre-line
FINGER_TOP_Z = 10.0          # finger tip, 1 mm under the dowel tops
FINGER_TIP_HALF = 3.0
FINGER_BARB_RISE = 1.2       # barb lower face rises this much over its run (~22 deg from horizontal): flat shelf resists being pushed through
POST_Y0 = 0.3                # outer posts start this far outside the outermost dowel
POST_Y1 = 100.0              # ... and end here (inside the plate's rounded corners)
POST_TOP_Z = 4.0             # post top above the dowel centre-line
FINGER_RELIEF = 1.0          # relief slot beside each prong (frees it from the surrounding plate so it can bend over its full length)

# ---- back plate: thin curled sheet hanging in ONE dowel gap, snap blocks at both ends of its top strip ----
BACK_LEN = 112.0             # along the dowels (adjustable: modular)
BACK_H = 60.0                # sheet height below the dowel centre-line
BACK_T = 2.4                 # sheet thickness (6 perimeters)
BACK_LIP_R = 5.0             # centre-line bend radius of the bottom curl
BACK_LIP_TAIL = 6.0          # straight tail after the curl (curls outward, +Y)
BACK_CAP_HALF = 22.0         # saddle cap half-width (Y)
BACK_CAP_Z0 = -14.0          # saddle cap bottom (wide part), relative to the dowel centre-line
BACK_STEM_HALF = 5.4         # stem under the cap (holds the prong roots)
BACK_STEM_Z0 = -22.0         # stem bottom -> prong free length ~ 25 mm
BACK_BLOCK = 12.0            # snap block length at each end (X)
BACK_GAP = 4                 # which gap (0..4, from -Y) the plate hangs in; 4 = outermost on the +Y side
