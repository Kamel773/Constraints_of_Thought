import cadquery as cq

# Dimensions
length = 0.75
width = 0.1875
height = 0.00391
hole_diameter = 0.12512

# Step 1: Create the rectangular block
block = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Step 2: Add a centered circular hole
result = (
    block
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("CoT.stl")
