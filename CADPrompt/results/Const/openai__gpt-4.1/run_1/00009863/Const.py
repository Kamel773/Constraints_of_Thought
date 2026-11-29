import cadquery as cq

# Step 1: Define dimensions
length = 1.5
width = 0.83721
height = 0.07849

# Step 2: Create the rectangular prism (box)
# By default, box() creates it centered at the origin.
# We'll move it so its base is centered at z=0 (i.e., bottom face at z=0).
prism = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Step 3: The box base is now at z=0 and centered in XY.

# Export the result
prism.val().exportStl("Const.stl")