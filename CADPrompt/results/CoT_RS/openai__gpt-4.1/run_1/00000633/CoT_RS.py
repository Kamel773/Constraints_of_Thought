import cadquery as cq

# Dimensions
length = 0.75          # Length of the block
width = 0.1875         # Width of the block
height = 0.00391       # Height of the block
hole_dia = 0.12512     # Diameter of the center hole

# Step 1: Create the rectangular block
block = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Step 2: Add a circular hole in the center
# The block's base is at Z=0, so hole goes through the height
result = (
    block.faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
