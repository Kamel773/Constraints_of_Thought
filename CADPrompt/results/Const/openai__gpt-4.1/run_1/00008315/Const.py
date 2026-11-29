import cadquery as cq

# Step 1: Define dimensions
length = 0.75
width = 0.0075
height = 0.075

# Step 2: Create a rectangular prism centered at the origin
prism = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Export the solid as STL
prism.val().exportStl("Const.stl")