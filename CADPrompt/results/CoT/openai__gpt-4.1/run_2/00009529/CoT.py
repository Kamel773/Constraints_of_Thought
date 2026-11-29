import cadquery as cq

# Step 1: Create the base rectangle
length = 1.5
width = 0.55102
height = 0.08347
base = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Define the right square
right_sq_size = 0.438776
right_sq_height = 0.280162

# Step 3: Define the left square
left_sq_size = 0.331633
left_sq_height = 0.127551

# Step 4: Position the right square - it should be attached to the right edge of the rectangle
right_sq_center_x = (length / 2) + (right_sq_size / 2)
right_sq = (
    cq.Workplane("XY")
    .center(right_sq_center_x, 0)
    .rect(right_sq_size, right_sq_size)
    .extrude(right_sq_height)
)

# Step 5: Position the left square - it should be attached to the left edge of the rectangle
left_sq_center_x = -(length / 2) - (left_sq_size / 2)
left_sq = (
    cq.Workplane("XY")
    .center(left_sq_center_x, 0)
    .rect(left_sq_size, left_sq_size)
    .extrude(left_sq_height)
)

# Step 6: Combine all parts together
result = base.union(right_sq).union(left_sq)

# Export to STL
result.val().exportStl("CoT.stl")