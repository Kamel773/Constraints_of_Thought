import cadquery as cq

# Step 1: Define dimensions
length = 0.19091
width = 0.01705
height = 0.75

# Step 2: Create the rectangular prism (box) centered at the origin
# In cadquery, Box creates a box centered at the origin by default
prism = cq.Workplane('XY').box(length, width, height, centered=(True, True, True))

# Step 3: Export the solid to STL
prism.val().exportStl("Const.stl")