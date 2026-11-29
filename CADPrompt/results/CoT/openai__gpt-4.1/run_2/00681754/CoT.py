import cadquery as cq

# Dimensions
length = 1.09115
width = 1.5
height = 0.361568
cyl_diameter = 0.427203
cyl_height = 0.271176

# Create the rectangular block
block = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Add the cylinder centered on the top face
result = (
    block
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# Export to STL
result.val().exportStl("CoT.stl")
