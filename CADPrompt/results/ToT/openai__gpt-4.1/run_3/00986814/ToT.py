import cadquery as cq

# Rectangle dimensions
length = 0.25
width = 0.75
height = 0.02

# Cylinder dimensions
cyl_diameter = 0.07
cyl_radius = cyl_diameter / 2
cyl_height = 0.04

# Offset from edge for the cylinders
y_offset = (width / 2) - cyl_radius - 0.01  # 0.01 units from side
x_pos = (length / 2) - cyl_radius - 0.01    # 0.01 units from front edge

# Create base rectangle
base = cq.Workplane("XY").rect(length, width).extrude(height)

# Place two cylinders on one end, next to each other
delta = cyl_diameter + 0.01  # 0.01 units between cylinders
cyl1_center = (x_pos,  delta/2)
cyl2_center = (x_pos, -delta/2)

result = (
    base
    .faces('>Z').workplane()
    .pushPoints([cyl1_center, cyl2_center])
    .circle(cyl_radius)
    .extrude(cyl_height)
)

result.val().exportStl("ToT.stl")