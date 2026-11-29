import cadquery as cq

# Cylinder parameters
diameter = 0.95
radius = diameter / 2
cyl_height = 0.475

# Rectangle parameters
rect_width = 0.76  # approx 4/5 of diameter
rect_length = 0.7
rect_height = 0.0275  # about 1/10th the width
rect_extrude = 0.2375  # about half the cylinder height

# Create the main cylinder
result = (
    cq.Workplane("XY")
    .circle(radius)
    .extrude(cyl_height)
)

# Create the thin rectangle (as a box) centered on the top face
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(rect_width, rect_length)
    .extrude(rect_extrude)
)

# Export as STL
result.val().exportStl("ToT.stl")