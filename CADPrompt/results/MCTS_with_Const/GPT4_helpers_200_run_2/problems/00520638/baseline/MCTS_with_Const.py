import cadquery as cq

# Parameters
length = 1.10769
width = 0.474725
height = 0.18989
base_box = (length, width, height)

# Cylinder parameters
d_cyl = length / 2
h_cyl = width

# Connector box parameters
conn_box_w = d_cyl
conn_box_l = d_cyl
conn_box_h = h_cyl / 2

# Inner subtraction parameters
inner_cyl_d = 0.194358
inner_box_x = inner_cyl_d
inner_box_y = inner_cyl_d
inner_box_z = conn_box_h + h_cyl  # Should cut through connector & cylinder

# Arm polyline points (XY), extrude along width
poly_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length/2, 0.613244),
    (length/2, 0.434708)
]

# Build base box
result = cq.Workplane("XY").box(length, width, height)

# Place cylinder - center it along Y, shift in X to protrude from front (let's say by 1/4 its diameter)
cyl_x = (length/2) - (d_cyl/2)  # Cylinder starts at 1/4 length from left of box
cyl_y = 0  # Centered along Y
cyl_z = (height/2) + (h_cyl/2)  # On top of base box
result = result.union(
    cq.Workplane("XY")
    .center(cyl_x, cyl_y)
    .workplane(offset=height/2)
    .circle(d_cyl/2)
    .extrude(h_cyl)
)

# Connector box - centered on top of cylinder
conn_z = height + h_cyl + (conn_box_h/2) - h_cyl  # Top of cylinder + half connector height
result = result.union(
    cq.Workplane("XY")
    .center(cyl_x, cyl_y)
    .workplane(offset=height/2 + h_cyl)
    .box(conn_box_l, conn_box_w, conn_box_h, centered=(True, True, True))
)

# Subtract inner cylinder (centered on cylinder)
result = result.cut(
    cq.Workplane("XY")
    .center(cyl_x, cyl_y)
    .workplane(offset=height/2)
    .circle(inner_cyl_d/2)
    .extrude(h_cyl + conn_box_h)
)

# Subtract inner box (cut through center of cylinder and connector)
result = result.cut(
    cq.Workplane("XY")
    .center(cyl_x, cyl_y)
    .workplane(offset=height/2)
    .box(inner_box_x, inner_box_y, inner_box_z, centered=(True, True, False))
)

# Add arm: create polyline, extrude along width, position appropriately
# The polyline is in XY, extrude along Z = width. Place base of polyline at z=0.
# We'll locate the arm so that its Z is flush with the bottom of the base box
arm_wplane = cq.Workplane("XY")
arm_wire = arm_wplane.polyline(poly_pts).close()
arm_solid = arm_wire.extrude(width)
# Position arm: place at X=0, Y=-(width/2), Z=0
arm_solid = arm_solid.translate((0, -width/2, 0))
result = result.union(arm_solid)

# Optionally, rotate or translate the assembly as required
# (If a specific orientation/position is needed, modify here)

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
