import cadquery as cq

# Step 1: Create the square base
square_length = 1.5
square_width = 1.5
square_height = 0.0255
square_base = (
    cq.Workplane("XY")
    .box(square_length, square_width, square_height, centered=(True, True, False))
)

# Step 2: Create the smaller central rectangle (cutout)
cutout_length = 0.12
cutout_width = 0.24
cutout_height = 0.0255
# Step 3: Ensure the cutout is centrally aligned; since both are centered, default location is fine
small_rectangle = (
    cq.Workplane("XY")
    .box(cutout_length, cutout_width, cutout_height, centered=(True, True, False))
)

# Step 4: Subtract the cutout from the base
result = square_base.cut(small_rectangle)

# Export the result as STL
result.val().exportStl("Const.stl")