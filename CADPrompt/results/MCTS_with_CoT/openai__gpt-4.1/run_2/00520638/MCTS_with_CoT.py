import cadquery as cq
import math

# Parameters
length = 1.10769
width = 0.474725
height = 0.18989

cyl_diam = length / 2
cyl_radius = cyl_diam / 2
cyl_height = width

conn_box_w = cyl_diam
conn_box_d = cyl_diam
conn_box_h = cyl_height / 2

inner_cyl_diam = 0.194358
inner_cyl_radius = inner_cyl_diam / 2

# Base box
base = cq.Workplane("XY").box(length, width, height)

# Cylinder: positioned so it partially protrudes from base
# Place cylinder so its center is shifted in +Y so it protrudes from the top (Y+) face
# Let's align the bottom of the cylinder with the top of the base
cyl_center_y = (width / 2) - (cyl_radius * 0.5)  # Protrude about half its radius
cyl_center_z = height / 2 + cyl_height / 2
cylinder = (
    cq.Workplane("XY")
    .center(0, cyl_center_y)
    .workplane(offset=cyl_center_z)
    .circle(cyl_radius)
    .extrude(cyl_height, both=False)
)

# Connector box: sits centrally on top of cylinder
conn_box_z = cyl_center_z + cyl_height / 2 + conn_box_h / 2
connector = (
    cq.Workplane("XY")
    .center(0, cyl_center_y)
    .workplane(offset=conn_box_z)
    .box(conn_box_w, conn_box_d, conn_box_h, centered=(True, True, True))
)

# Union base, cylinder, connector
model = base.union(cylinder).union(connector)

# Inner cylinder subtraction: cuts through the cylinder and connector
# Place at center of cylinder/connector
inner_cyl_z = cyl_center_z + (cyl_height + conn_box_h) / 2 - conn_box_h / 2
inner_cylinder = (
    cq.Workplane("XY")
    .center(0, cyl_center_y)
    .workplane(offset=height / 2)  # Start below base, ensure it cuts all
    .circle(inner_cyl_radius)
    .extrude(height + cyl_height + conn_box_h * 2, both=True)
)

# Inner box subtraction: passes through center of cylinder/connector
inner_box_w = inner_cyl_diam
inner_box_d = inner_cyl_diam
inner_box_h = height + cyl_height + conn_box_h * 2
inner_box = (
    cq.Workplane("XY")
    .center(0, cyl_center_y)
    .workplane(offset=height / 2)
    .box(inner_box_w, inner_box_d, inner_box_h, centered=(True, True, True))
)

# Subtract inner cylinder and box
model = model.cut(inner_cylinder).cut(inner_box)

# Arm: polyline profile, extruded along width of base
# Polyline points, with respect to base origin
arm_points = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length / 2, 0.613244),
    (length / 2, 0.434708)
]

# Move arm down to be at base height (Z=0)
arm_z = height / 2

# Extrude arm profile along width (centered)
arm_profile = (
    cq.Workplane("XY")
    .polyline(arm_points)
    .close()
)

# Center extrusion along width
arm = (
    arm_profile
    .workplane(offset=arm_z)
    .extrude(width, both=False)
)

model = model.union(arm)

# Optional: rotate and translate the assembly if required
# (no explicit instruction for orientation, so leave as is)

model.val().exportStl("MCTS_with_CoT.stl")