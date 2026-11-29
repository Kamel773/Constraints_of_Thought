import cadquery as cq

# Step 1: Define dimensions
length = 0.75
width = 0.06429
height = 0.03929

# Step 2: Create box centered at origin
prism = cq.Workplane("XY").box(length, width, height, centered=(True, True, True))

# Export to STL
prism.val().exportStl("Const.stl")