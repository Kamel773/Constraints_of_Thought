import cadquery as cq

# Step 1: Define the dimensions
length = 0.19091
width = 0.01705
height = 0.75

# Step 2: Create the rectangular prism with specified dimensions
# Step 3: Position the prism so its center is at the origin
prism = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Export the solid to STL
prism.val().exportStl("Const.stl")