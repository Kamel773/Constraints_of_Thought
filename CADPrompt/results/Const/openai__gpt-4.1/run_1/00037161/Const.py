import cadquery as cq

# Step 1: Create the square base
square_length = 1.5
square_width = 1.5
square_height = 0.0255
square_base = (
    cq.Workplane("XY")
    .box(square_length, square_width, square_height, centered=(True, True, False))
)

# Step 2: Create the smaller rectangle for the empty center
small_length = 0.12
small_width = 0.24
small_height = square_height  # same height as base
small_rectangle = (
    cq.Workplane("XY")
    .box(small_length, small_width, small_height, centered=(True, True, False))
    .translate((0, 0, 0))  # center alignment, height aligned at bottom
)

# Step 3: Subtract the small rectangle from the square base
final_object = square_base.cut(small_rectangle)

# Export the final object
final_object.val().exportStl("Const.stl")