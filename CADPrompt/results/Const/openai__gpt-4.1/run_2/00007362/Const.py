import cadquery as cq

# Step 1: Define dimensions according to constraints
length = 0.75
width = 0.06429
height = 0.03929

# Step 2: Create the rectangular prism centered at the origin
prism = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Export the result as STL
prism.val().exportStl("Const.stl")