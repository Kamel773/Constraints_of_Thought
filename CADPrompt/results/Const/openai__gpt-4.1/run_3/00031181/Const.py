import cadquery as cq

# Step 1: Define dimensions (in meters)
length = 0.61135
width = 0.36026
height = 0.33843

# Step 2: Create a rectangular prism (box) centered at the origin
# In CadQuery, box() is centered at the origin by default
prism = cq.Workplane("XY").box(length, width, height)

# Step 3: (Implicit) The box is already centered at (0, 0, 0)

# Export the solid to STL
prism.val().exportStl("Const.stl")