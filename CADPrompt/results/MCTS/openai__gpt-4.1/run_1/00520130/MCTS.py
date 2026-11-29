import cadquery as cq

# Base rectangle dimensions
base_length = 1.05
base_width = 0.375
base_height = 0.9

# Groove (side rectangle) dimensions
side_length = 0.6
side_width = 0.15
side_height = 0.9  # same as base, as per prompt

# Create the main rectangle block
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Create left groove
left_groove = (
    cq.Workplane("XY")
    .center(-base_length / 2 - side_length / 2, 0)
    .rect(side_length, side_width)
    .extrude(base_height)
)

# Create right groove
right_groove = (
    cq.Workplane("XY")
    .center(base_length / 2 + side_length / 2, 0)
    .rect(side_length, side_width)
    .extrude(base_height)
)

# Union the grooves to the main body
result = result.union(left_groove).union(right_groove)

# Export as STL
result.val().exportStl("MCTS.stl")