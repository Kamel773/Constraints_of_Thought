import cadquery as cq

# Dimensions
length = 0.75
width = 0.1875
height = 0.00391
hole_diameter = 0.12512

# Step 1: Create the rectangular block
block = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Step 2: Create the centered hole
result = (
    block.faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter)
)

# Step 3: Export to STL
result.val().exportStl("CoT_RS.stl")
