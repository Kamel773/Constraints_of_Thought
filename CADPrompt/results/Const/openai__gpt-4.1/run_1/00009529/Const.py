import cadquery as cq

# Step 1: Main rectangle base parameters
rect_length = 1.5
rect_width = 0.55102
rect_height = 0.08347

# Step 2: Right square parameters
right_sq_side = 0.438776
right_sq_height = 0.255102  # FIXED: 2 * left_sq_height to satisfy the constraint

# Step 3: Left square parameters
# left_sq_side^2 == 0.25 * right_sq_side^2
left_sq_side = (0.25 * right_sq_side ** 2) ** 0.5  # This evaluates to 0.219388
left_sq_height = 0.127551  # FIXED: right_sq_height / 2

# Step 4: Area check (left_sq_side^2 == 0.25 * right_sq_side^2)
assert abs(left_sq_side ** 2 - 0.25 * right_sq_side ** 2) < 1e-6, "Left square area does not match constraint."
# Step 5: Height check (right_sq_height == 2 * left_sq_height)
assert abs(right_sq_height - 2 * left_sq_height) < 1e-6, "Right square extrusion does not match constraint."

# Step 1: Create the main base rectangle
base = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Calculate vertical center of base
base_center_y = 0

# Step 6: Position for left square (flush to left, vertically centered)
left_sq_x = -(rect_length / 2) + (left_sq_side / 2)  # aligned left
left_sq_y = base_center_y  # vertical center
left_sq_z = rect_height  # sits on top of base

left_square = (
    cq.Workplane("XY")
    .center(left_sq_x, left_sq_y)
    .rect(left_sq_side, left_sq_side)
    .extrude(left_sq_height)
    .translate((0, 0, left_sq_z))
)

# Step 7: Position for right square (flush to right, vertically centered)
right_sq_x = (rect_length / 2) - (right_sq_side / 2)  # aligned right
right_sq_y = base_center_y
right_sq_z = rect_height  # sits on top of base

right_square = (
    cq.Workplane("XY")
    .center(right_sq_x, right_sq_y)
    .rect(right_sq_side, right_sq_side)
    .extrude(right_sq_height)
    .translate((0, 0, right_sq_z))
)

# Step 8: Combine all solids
result = base.union(left_square).union(right_square)

# Export the model
result.val().exportStl("Const.stl")