import cadquery as cq

# Dimensions
length = 1.09115
width = 1.5
height = 0.361568
cyl_diameter = 0.427203
cyl_height = 0.271176

# Step 1: Create the rectangular block
block = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Sketch and extrude the cylinder on the top face at the center
result = (
    block
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# Export as STL
result.val().exportStl("CoT.stl")