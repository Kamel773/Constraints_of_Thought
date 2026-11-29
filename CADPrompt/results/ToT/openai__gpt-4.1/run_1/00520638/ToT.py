import cadquery as cq

# Parameters
length = 1.10769
width = 0.474725
height = 0.18989

# Cylinder on top
cyl_diam = length / 2
cyl_height = width

# Connector
conn_diam = cyl_diam
conn_height = cyl_height / 2

# Inner cutouts
inner_cyl_diam = 0.194358
inner_box_dim = inner_cyl_diam

# Build base box
model = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Cylinder positioned to partially protrude from the base (one quarter protruding off the base in +X direction)
# We'll shift it in X so that its center is at (length/2 + (cyl_diam/4), 0, height/2 + cyl_height/2)
cyl_x = (length / 2) - (cyl_diam / 4)
cyl_z = height / 2 + cyl_height / 2
model = (
    model
    .union(
        cq.Workplane("XY")
        .center(cyl_x, 0)
        .workplane(offset=cyl_z)
        .cylinder(cyl_height, cyl_diam / 2, centered=(True, True, True))
    )
)

# Connector box on top of cylinder, aligned centrally
conn_z = cyl_z + cyl_height / 2 + conn_height / 2
model = (
    model
    .union(
        cq.Workplane("XY")
        .center(cyl_x, 0)
        .workplane(offset=conn_z)
        .box(conn_diam, conn_diam, conn_height, centered=(True, True, True))
    )
)

# Subtract inner cylinder (through center of cylinder, along Z)
model = (
    model
    .cut(
        cq.Workplane("XY")
        .center(cyl_x, 0)
        .workplane(offset=height/2)
        .cylinder(
            cyl_height + conn_height + height,
            inner_cyl_diam / 2,
            centered=(True, True, False)
        )
    )
)

# Subtract inner box (centered, passes through center of cylinder and connector)
model = (
    model
    .cut(
        cq.Workplane("XY")
        .center(cyl_x, 0)
        .workplane(offset=height/2)
        .box(
            inner_box_dim,
            inner_box_dim,
            cyl_height + conn_height + height,
            centered=(True, True, False)
        )
    )
)

# Polyline arm - points given, extruded along width
poly_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length / 2, 0.613244),
    (length / 2, 0.434708)
]
# Close the polyline for extrusion
poly_wire = cq.Workplane("XY").polyline(poly_pts).close()
# Extrude along width, centered on base (Y direction)
arm = (
    poly_wire
    .extrude(width, both=True)
)
# Position arm at base level
arm = arm.translate((0, 0, height / 2))

# Add arm to assembly
model = model.union(arm)

# Final rotation/translation if needed (for example, rotate 180 deg about Z)
# model = model.rotate((0,0,0), (0,0,1), 180)

# Export
model.val().exportStl("ToT.stl")