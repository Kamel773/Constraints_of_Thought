import cadquery as cq

# Step 1: Create the square base
base_length = 1.5
base_width = 1.5
base_height = 0.0255

base = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_height, centered=(True, True, False))
)

# Step 2: Create the smaller rectangle for the central cutout
cutout_length = 0.12
cutout_width = 0.24
cutout_height = base_height

# Step 3: Align the cutout centrally in X and Y, at the top face of the base
cutout = (
    cq.Workplane("XY")
    .box(cutout_length, cutout_width, cutout_height, centered=(True, True, False))
)

# Step 4: Subtract the cutout from the base
result = base.cut(cutout)

# Export the result as STL
result.val().exportStl("Const.stl")