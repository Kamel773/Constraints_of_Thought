import cadquery as cq

# Base box dimensions
base_length = 1.10769
base_width = 0.474725
base_height = 0.18989

# Cylinder dimensions
cyl_diameter = base_length / 2  # 0.553845
cyl_height = base_width         # 0.474725

# Connector box dimensions
conn_box_len = cyl_diameter     # 0.553845
conn_box_width = cyl_diameter   # 0.553845
conn_box_height = cyl_height / 2  # 0.2373625

# Inner cuts
inner_cyl_diameter = 0.194358
inner_box_dim = inner_cyl_diameter

# Polyline arm points
defined_points = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (base_length / 2, 0.613244),
    (base_length / 2, 0.434708)
]

# 1. Base box
base = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_height)
)

# 2. Cylinder on top, partially protruding from one side
cyl_x = base_length/2  # center along X
# Protrude so that cylinder's center is offset along Y by (cyl_diameter/2), so that it sticks out from +Y side
cyl_y = (base_width/2) - (cyl_diameter/2)
cyl_z = base_height/2 + cyl_height/2  # on top of base
cylinder = (
    cq.Workplane("XY")
    .center(cyl_x - base_length/2, cyl_y)
    .workplane(offset=cyl_z)
    .circle(cyl_diameter/2)
    .extrude(cyl_height)
)

# 3. Connector box on top of cylinder, centered on cylinder
conn_box_z = base_height + cyl_height + conn_box_height/2
connector_box = (
    cq.Workplane("XY")
    .center(cyl_x - base_length/2, cyl_y)
    .workplane(offset=base_height + cyl_height)
    .box(conn_box_len, conn_box_width, conn_box_height, centered=(True, True, True))
)

# Union base, cylinder, and connector box
assembly = base.union(cylinder).union(connector_box)

# 4. Subtract inner cylinder (through cylinder and connector)
inner_cyl_center = (
    cyl_x - base_length/2,   # X
    cyl_y,                  # Y
    base_height + cyl_height/2 + conn_box_height/2  # Z: centered through cylinder and connector
)
cut_cyl_height = cyl_height + conn_box_height + 0.2  # Slightly more than total height to ensure full cut
inner_cyl = (
    cq.Workplane("XY")
    .center(inner_cyl_center[0], inner_cyl_center[1])
    .workplane(offset=base_height)
    .circle(inner_cyl_diameter/2)
    .extrude(cut_cyl_height, both=True)
)

# Subtract inner box (through center of cylinder and connector)
inner_box_z = base_height + cyl_height/2 + conn_box_height/2
inner_box = (
    cq.Workplane("XY")
    .center(inner_cyl_center[0], inner_cyl_center[1])
    .workplane(offset=inner_box_z)
    .box(inner_box_dim, inner_box_dim, cut_cyl_height, centered=(True, True, True))
)

assembly = assembly.cut(inner_cyl).cut(inner_box)

# 5. Add arm as extruded polyline
# The polyline is defined in X-Y plane and extruded along Y direction (width of base)
polyline_pts = defined_points + [defined_points[0]]  # close the shape
arm_profile = (
    cq.Workplane("XY")
    .polyline(polyline_pts)
    .close()
)
# Arm is extruded symmetrically about Y=0 (centered along width)
arm = arm_profile.extrude(base_width, both=True)

assembly = assembly.union(arm)

# 6. (Optional) final alignment/rotation if necessary
# (No specific alignment instructions, so output as is)

# 7. Export STL
assembly.val().exportStl("MCTS.stl")