import cadquery as cq

# Step 1: Define dimensions (in meters)
length = 0.61135
width = 0.36026
height = 0.33843

# Step 2: Create the rectangular prism (box) centered at the origin
# CadQuery's box creates a box centered at the current workplane origin
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Export the solid to STL
result.val().exportStl("Const.stl")