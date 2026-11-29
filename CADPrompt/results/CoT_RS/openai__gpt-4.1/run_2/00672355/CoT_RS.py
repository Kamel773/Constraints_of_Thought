import cadquery as cq

# Parameters
diameter = 0.95
cyl_height = 0.475
rect_width = 0.76  # about 4/5 of diameter
rect_length = 0.7
rect_height = 0.0275  # about 1/10th of width
rect_extrude = 0.2375  # about half the cylinder height

# Create base cylinder
result = (
    cq.Workplane("XY")
    .circle(diameter / 2)
    .extrude(cyl_height)
)

# Add thin rectangle on top, centered
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(rect_width, rect_length)
    .extrude(rect_extrude)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
