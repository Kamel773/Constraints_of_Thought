import cadquery as cq

# Parameters
tol = 1e-5
length = 1.10769
width = 0.474725
height = 0.18989
base_box = cq.Workplane("XY").box(length, width, height)

# Cylinder
cyl_diam = length / 2
cyl_height = width
# Place the cylinder so it partially protrudes from the base
# Let's center X at 0, and shift so its base aligns with the top of the box, and shift Y so it protrudes
cyl_y_offset = width/4  # adjust to make it partially protrude
cyl_z = height/2 + cyl_height/2
cyl_x = 0
cylinder = (
    cq.Workplane("XY")
    .center(cyl_x, cyl_y_offset)
    .workplane(offset=cyl_z)
    .circle(cyl_diam/2)
    .extrude(cyl_height)
)

# Connector box on top of cylinder
connector_h = cyl_height/2
connector_box = (
    cq.Workplane("XY")
    .center(cyl_x, cyl_y_offset)
    .workplane(offset=cyl_z + cyl_height/2 + connector_h/2)
    .box(cyl_diam, cyl_diam, connector_h, centered=(True, True, True))
)

# Combine
assembly = base_box.union(cylinder).union(connector_box)

# Subtract inner cylinder & inner box
inner_cyl_diam = 0.194358
# Inner cylinder through the center of the big cylinder and connector
inner_cyl = (
    cq.Workplane("XY")
    .center(cyl_x, cyl_y_offset)
    .workplane(offset=cyl_z)
    .circle(inner_cyl_diam/2)
    .extrude(cyl_height + connector_h + tol)
)

# Inner box, same as inner cyl diameter, positioned to cut through center
inner_box = (
    cq.Workplane("XY")
    .center(cyl_x, cyl_y_offset)
    .workplane(offset=cyl_z + connector_h/2)
    .box(inner_cyl_diam, inner_cyl_diam, cyl_height + connector_h + tol, centered=(True, True, True))
)

assembly = assembly.cut(inner_cyl).cut(inner_box)

# Arm polyline: points in XY, extrude along width
poly_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length/2, 0.613244),
    (length/2, 0.434708)
]
# Polyline is in XY, extrude along Z (width)
arm_profile = (
    cq.Workplane("XY")
    .polyline(poly_pts)
    .close()
)
# Place arm at same Z as base top
arm = arm_profile.extrude(width)

# Rotate/translate arm to align with base
# Let's place the arm at the top of the base, on the same side as the cylinder
arm = arm.translate((0, -width/2, height/2))

# Combine arm
assembly = assembly.union(arm)

# Final orientation: rotate if needed (example: rotate 90deg about X for Z-up STL)
assembly = assembly.rotate((1,0,0), (0,0,0), 90)

# Export
assembly.val().exportStl("ToT.stl")