import cadquery as cq

# Base rectangle
length = 1.5
width = 0.55102
base_height = 0.08347

# Right square parameters
right_sq_size = 0.438776
right_sq_height = 0.280162

# Left square parameters
left_sq_size = 0.331633
left_sq_height = 0.127551

# Create the base rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(base_height)
)

# Attach right square to the right edge (centered vertically, on top of the base)
right_sq_center_x = length / 2 + right_sq_size / 2
right_sq_center_y = 0  # centered in Y
result = (
    result.union(
        cq.Workplane("XY")
        .center(right_sq_center_x, right_sq_center_y)
        .rect(right_sq_size, right_sq_size)
        .extrude(right_sq_height)
        .translate((0, 0, base_height))
    )
)

# Attach left square to the left edge (centered vertically, on top of the base)
left_sq_center_x = -length / 2 - left_sq_size / 2
left_sq_center_y = 0  # centered in Y
result = (
    result.union(
        cq.Workplane("XY")
        .center(left_sq_center_x, left_sq_center_y)
        .rect(left_sq_size, left_sq_size)
        .extrude(left_sq_height)
        .translate((0, 0, base_height))
    )
)

# Export as STL
result.val().exportStl("MCTS.stl")