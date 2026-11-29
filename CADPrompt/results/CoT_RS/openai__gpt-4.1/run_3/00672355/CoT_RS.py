import cadquery as cq

# Parameters
cyl_diameter = 0.95
cyl_height = 0.475
rect_width = 0.76  # approx 4/5th of diameter
rect_length = 0.7
rect_height = 0.0275  # approx 1/10th of width
extrude_rect_height = 0.2375  # approx half the cylinder height

# 1. Make base cylinder
result = (
    cq.Workplane("XY")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# 2. Centered rectangle on top, extrude upward
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(rect_width, rect_length)
    .extrude(extrude_rect_height)
)

# Export
result.val().exportStl("CoT_RS.stl")