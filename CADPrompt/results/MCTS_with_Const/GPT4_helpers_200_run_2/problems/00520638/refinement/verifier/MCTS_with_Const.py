import cadquery as cq

# Review of request and checker feedback:
# - The base box dimensions are correct per the request.
# - Cylinder: height must be exactly the width of the base (0.474725), and diameter = length/2.
# - Connector box: width and length = cylinder diameter, height = half the cylinder height.
# - Inner cylinder cutout: diameter = 0.194358, must be centered and cut through both cylinder and connector.
# - Inner box cutout: square, side = 0.194358, cut through center of cylinder and connector.
# - Arm: polyline by given points, extruded along width.

# Parameters
length = 1.10769
width = 0.474725
height = 0.18989

# Cylinder parameters
cyl_diameter = length / 2  # 0.553845
cyl_height = width         # 0.474725

# Connector box parameters
conn_box_size = cyl_diameter       # both length and width
conn_box_height = cyl_height / 2   # 0.2373625

# Inner subtraction parameters
inner_cyl_d = 0.194358
inner_box_side = inner_cyl_d
inner_box_height = cyl_height + conn_box_height  # must cut through both cylinder and connector

# Arm polyline points
poly_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length/2, 0.613244),
    (length/2, 0.434708)
]

# --- Build base box ---
result = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# --- Place cylinder ---
# Centered along Y, partially protruding from the base in X.
# Define 'partially protrudes' as the cylinder's center is offset forward from base center by 1/4 its diameter.
# Place so that part of the cylinder is off the front edge (in +X). Base is at Z=0.
cyl_offset_x = (length/2) - (cyl_diameter/2)  # Cylinder's base tangent to base's front face at X = length/2
cyl_center_x = cyl_offset_x
cyl_center_y = 0
cyl_center_z = height  # Cylinder sits on top of base box
result = result.union(
    cq.Workplane("XY")
    .center(cyl_center_x, cyl_center_y)
    .workplane(offset=height)
    .circle(cyl_diameter/2)
    .extrude(cyl_height, both=False)
)

# --- Connector box ---
# Centered on cylinder top (same X, Y), sits on top of cylinder (base at height + cyl_height, center at that + conn_box_height/2)
conn_base_z = height + cyl_height
conn_center_z = conn_base_z + conn_box_height/2
result = result.union(
    cq.Workplane("XY")
    .center(cyl_center_x, cyl_center_y)
    .workplane(offset=conn_base_z + conn_box_height/2)
    .box(conn_box_size, conn_box_size, conn_box_height, centered=(True, True, True))
)

# --- Inner cylinder cut (centered on cylinder, cuts through cylinder+connector) ---
result = result.cut(
    cq.Workplane("XY")
    .center(cyl_center_x, cyl_center_y)
    .workplane(offset=height)
    .circle(inner_cyl_d/2)
    .extrude(inner_box_height, both=False)
)

# --- Inner box cut (square, centered on cylinder, cuts through cylinder+connector) ---
result = result.cut(
    cq.Workplane("XY")
    .center(cyl_center_x, cyl_center_y)
    .workplane(offset=height)
    .box(inner_box_side, inner_box_side, inner_box_height, centered=(True, True, False))
)

# --- Arm ---
# Polyline starts at (0, 0.316484), extrude along width, Z=0 (bottom of base)
# Place arm so that its extrusion is along Y (width), and its Z is flush with base bottom
arm_wire = cq.Workplane("XY").polyline(poly_pts).close()
arm_solid = arm_wire.extrude(width)
arm_solid = arm_solid.translate((0, -width/2, 0))  # Center along Y
result = result.union(arm_solid)

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
