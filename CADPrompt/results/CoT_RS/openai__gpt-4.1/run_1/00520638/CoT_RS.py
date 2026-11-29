import cadquery as cq

# Base box dimensions
base_length = 1.10769
base_width = 0.474725
base_height = 0.18989

# Cylinder on top
cyl_diameter = base_length / 2
cyl_radius = cyl_diameter / 2
cyl_height = base_width

# Connector box
conn_length = cyl_diameter
conn_width = cyl_diameter
conn_height = cyl_height / 2

# Inner cylinder (to subtract)
inner_cyl_diameter = 0.194358
inner_cyl_radius = inner_cyl_diameter / 2

# Inner box (to subtract)
inner_box_length = inner_cyl_diameter
inner_box_width = inner_cyl_diameter
inner_box_height = base_height + cyl_height + conn_height  # enough to cut through all

# 1. Create base box
base = cq.Workplane('XY').box(base_length, base_width, base_height)

# 2. Add cylinder on top, partially protruding (offset along X)
cyl_offset_x = base_length/2 - cyl_radius  # so it protrudes by half its diameter
cyl_center_z = base_height / 2 + cyl_height / 2  # on top of the base
cylinder = (
    cq.Workplane('XY')
    .center(cyl_offset_x, 0)
    .workplane(offset=cyl_center_z)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# 3. Add connector box, centered on top of the cylinder
conn_center_z = base_height + cyl_height + conn_height / 2
connector = (
    cq.Workplane('XY')
    .center(cyl_offset_x, 0)
    .workplane(offset=conn_center_z)
    .box(conn_length, conn_width, conn_height)
)

# 4. Combine base, cylinder, and connector
model = base.union(cylinder).union(connector)

# 5. Subtract inner cylinder
inner_cyl_center_z = base_height + cyl_height / 2  # through center of cylinder
inner_cyl = (
    cq.Workplane('XY')
    .center(cyl_offset_x, 0)
    .workplane(offset=inner_cyl_center_z)
    .circle(inner_cyl_radius)
    .extrude(cyl_height + conn_height)
)
model = model.cut(inner_cyl)

# 6. Subtract inner box through center
inner_box_center_z = base_height + cyl_height + conn_height / 2
inner_box = (
    cq.Workplane('XY')
    .center(cyl_offset_x, 0)
    .workplane(offset=conn_center_z)
    .box(inner_box_length, inner_box_width, inner_box_height, centered=(True, True, True))
)
model = model.cut(inner_box)

# 7. Add arm as polyline, extruded along width
# Polyline points (XY), need to be placed relative to base
arm_points = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (base_length/2, 0.613244),
    (base_length/2, 0.434708)
]
# Place arm at Z = base_height/2 (on top of base)
arm_profile = (
    cq.Workplane('XY')
    .workplane(offset=base_height/2)
    .polyline(arm_points)
    .close()
    .extrude(base_width)
)
model = model.union(arm_profile)

# 8. Rotate/translate as required (example: align so base is at Z=0, no extra rotation)
# If specific rotation/translation is needed, add here.

# 9. Export STL
model.val().exportStl('CoT_RS.stl')