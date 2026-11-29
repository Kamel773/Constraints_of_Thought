import cadquery as cq

# Parameters
diameter = 0.95
cyl_height = 0.475
rect_width = 0.76  # ~4/5 diameter
rect_length = 0.7
rect_height = 0.0275  # ~1/10th the width
rect_extrude = 0.2375  # ~half cylinder height

# Create the base cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(diameter / 2)
    .extrude(cyl_height)
)

# Create the rectangle on top of the cylinder
rect_on_top = (
    cylinder.faces("+Z")
    .workplane(centerOption='CenterOfMass')
    .rect(rect_width, rect_length)
    .extrude(rect_extrude)
)

# Export as STL
rect_on_top.val().exportStl("CoT_RS.stl")