import cadquery as cq

# Base box dimensions
length = 1.10769
width = 0.474725
height = 0.18989

# Create the base box
result = cq.Workplane('XY').box(length, width, height)

# Cylinder dimensions
cyl_diameter = length / 2  # approx 0.553845
cyl_height = width

# Position: Place cylinder so it partially protrudes from the base
# Let's have it protrude halfway along the length
cyl_offset_x = (length - cyl_diameter) / 2 + cyl_diameter * 0.25  # Push it out a bit more
cyl_center_z = height + cyl_height / 2  # sits on top of base

result = result.union(
    cq.Workplane('XY')
    .center(cyl_offset_x - length/2, 0)
    .workplane(offset=height)
    .circle(cyl_diameter/2)
    .extrude(cyl_height)
)

# Connector box on top of the cylinder
conn_box_width = cyl_diameter
conn_box_length = cyl_diameter
conn_box_height = cyl_height / 2
conn_center_z = height + cyl_height + conn_box_height / 2

result = result.union(
    cq.Workplane('XY')
    .center(cyl_offset_x - length/2, 0)
    .workplane(offset=height + cyl_height)
    .box(conn_box_length, conn_box_width, conn_box_height, centered=(True, True, True))
)

# Subtract inner cylinder
inner_cyl_diameter = 0.194358
inner_cyl_height = height + cyl_height + conn_box_height + 0.1  # ensure it cuts through all
result = result.cut(
    cq.Workplane('XY')
    .center(cyl_offset_x - length/2, 0)
    .workplane(offset=0)
    .circle(inner_cyl_diameter/2)
    .extrude(inner_cyl_height)
)

# Subtract inner box through center of cylinder and connector
inner_box_size = inner_cyl_diameter
inner_box_length = inner_box_size
inner_box_width = conn_box_width + 0.1  # slightly oversize to fully cut
inner_box_height = inner_cyl_height
result = result.cut(
    cq.Workplane('XY')
    .center(cyl_offset_x - length/2, 0)
    .workplane(offset=0)
    .box(inner_box_length, inner_box_width, inner_box_height, centered=(True, True, False))
)

# Add the arm: polyline in XY plane, extruded along Z (width of base)
# The arm points must be relative to the base's center
arm_points = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length/2, 0.613244),
    (length/2, 0.434708)
]

# The arm will be extruded along the width (Y axis), centered on the Y axis
# We'll create the polyline in the XZ plane and extrude along Y
result = result.union(
    cq.Workplane('XZ')
    .center(-length/2, 0)  # align to base origin
    .polyline(arm_points)
    .close()
    .extrude(width, both=True)
)

# Rotate and translate the entire assembly if needed
# For demonstration, we'll align the base to the XY plane, with the base bottom at Z=0
# (Already done). If any more specific rotation/translation is needed, adjust here.

# Export to STL
result.val().exportStl("CoT_RS.stl")
