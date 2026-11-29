import cadquery as cq

# Base rectangle parameters
rect_length = 1.5
rect_width = 0.55102
rect_height = 0.08347

# Right square parameters
right_sq_size = 0.438776
right_sq_height = 0.280162

# Left square parameters
left_sq_size = 0.331633
left_sq_height = 0.127551

# Start with base rectangle
base = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Attach right square on the right edge, centered vertically and flush with top of rectangle
right_sq = (
    cq.Workplane("XY")
    .workplane(offset=0)  # On base plane
    .center(rect_length / 2 + right_sq_size / 2, 0)  # Move to right edge, center vertically
    .rect(right_sq_size, right_sq_size)
    .extrude(right_sq_height)
)

# Attach left square on the left edge, centered vertically and flush with top of rectangle
left_sq = (
    cq.Workplane("XY")
    .workplane(offset=0)  # On base plane
    .center(-rect_length / 2 - left_sq_size / 2, 0)  # Move to left edge, center vertically
    .rect(left_sq_size, left_sq_size)
    .extrude(left_sq_height)
)

# Combine all parts
result = base.union(right_sq).union(left_sq)

# Export the result as STL
result.val().exportStl("MCTS.stl")