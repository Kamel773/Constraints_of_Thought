import cadquery as cq

# Step 1: Define parameters for the rectangular prism
length = 0.19091
width = 0.01705
height = 0.75

# Step 2: Create the rectangular prism centered at the origin
prism = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Export the solid to STL
prism.val().exportStl("Const.stl")