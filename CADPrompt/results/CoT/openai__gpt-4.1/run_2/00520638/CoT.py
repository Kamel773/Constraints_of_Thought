import cadquery as cq

# Base dimensions
length = 1.10769
width = 0.474725
height = 0.18989

# Make the base box
base = cq.Workplane('XY').box(length, width, height)

# Cylinder parameters
cyl_dia = length / 2
cyl_height = width
cyl_x_offset = (length/2) - (cyl_dia/2)  # Protrude half out from base

# Add the cylinder, partially protruding from the base
cylinder = (
    cq.Workplane('XY')
    .transformed(offset=(cyl_x_offset, 0, height/2 + cyl_height/2))
    .circle(cyl_dia / 2)
    .extrude(cyl_height)
)

# Connector box on top of the cylinder
conn_box_len = cyl_dia
conn_box_wid = cyl_dia
conn_box_height = cyl_height / 2

connector = (
    cq.Workplane('XY')
    .transformed(offset=(cyl_x_offset, 0, height/2 + cyl_height + conn_box_height/2))
    .box(conn_box_len, conn_box_wid, conn_box_height)
)

# Combine base, cylinder, and connector
part = base.union(cylinder).union(connector)

# Inner cylinder cutout
inner_cyl_dia = 0.194358
inner_cyl_height = conn_box_height + cyl_height + height
inner_cyl = (
    cq.Workplane('XY')
    .transformed(offset=(cyl_x_offset, 0, height/2))
    .circle(inner_cyl_dia/2)
    .extrude(inner_cyl_height)
)

# Inner box cutout, centered on cylinder/connector
inner_box_dim = inner_cyl_dia
inner_box_height = inner_cyl_height
inner_box = (
    cq.Workplane('XY')
    .transformed(offset=(cyl_x_offset, 0, height/2))
    .box(inner_box_dim, inner_box_dim, inner_box_height)
)

# Subtract inner cylinder and box
part = part.cut(inner_cyl).cut(inner_box)

# Arm polyline points
arm_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length/2, 0.613244),
    (length/2, 0.434708)
]

# Make arm profile
arm_profile = (
    cq.Workplane('XY')
    .polyline(arm_pts)
    .close()
)

# Extrude arm along width
arm = arm_profile.extrude(width)

# Position the arm: place at z = height (on top of base), align y with base
arm = arm.translate((0, -width/2, height))

# Combine arm with part
part = part.union(arm)

# Optional: rotate or translate entire assembly if required
# For demonstration, let's align the assembly so the base is at the world origin
# (No further transforms unless specified)

# Export
part.val().exportStl("CoT.stl")
