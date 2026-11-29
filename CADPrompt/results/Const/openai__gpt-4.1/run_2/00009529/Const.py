import cadquery as cq

# Step 1: Define base rectangle parameters
base_length = 1.5
base_width = 0.55102
base_height = 0.08347

# Step 2: Define right square parameters (larger square)
right_square_side = 0.438776
right_square_height = 0.280162

# Step 3: Define left square parameters (smaller square)
left_square_side = 0.331633
left_square_height = 0.127551

# Step 4: Create the base rectangle (main body)
base = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

# Step 5: Create the right square prism
right_square = (
    cq.Workplane("XY")
    .rect(right_square_side, right_square_side)
    .extrude(right_square_height)
)

# Step 6: Create the left square prism
left_square = (
    cq.Workplane("XY")
    .rect(left_square_side, left_square_side)
    .extrude(left_square_height)
)

# Step 7: Position the right square so it attaches to the right edge of the base and is vertically centered
# The base is centered at (0,0); its right edge is at x = base_length/2
# The right square should be positioned so its left face aligns with the base's right edge
right_square_x = (base_length / 2) + (right_square_side / 2)
right_square_y = 0  # centered vertically
right_square_z = 0  # bottom face aligned with base bottom
right_square = right_square.translate((right_square_x, right_square_y, 0))

# Step 8: Position the left square so it attaches to the left edge of the base and is vertically centered
# The base's left edge is at x = -base_length/2
# The left square should be positioned so its right face aligns with the base's left edge
left_square_x = (-base_length / 2) - (left_square_side / 2)
left_square_y = 0  # centered vertically
left_square_z = 0  # bottom face aligned with base bottom
left_square = left_square.translate((left_square_x, left_square_y, 0))

# Step 9: Combine all parts into a single solid
result = base.union(right_square).union(left_square)

# Step 10: Export as STL
result.val().exportStl("Const.stl")