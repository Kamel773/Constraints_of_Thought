import cadquery as cq

# Dimensions
rect_length = 0.647727
rect_width = 0.051136
rect_height = 0.025568
sq_width = rect_width
sq_length = rect_length / 16
sq_height = rect_height / 3

# Base rectangle (centered at origin)
base = cq.Workplane("XY").rect(rect_length, rect_width).extrude(rect_height)

# Positions for small squares (centered on short edges)
sq_y = 0  # centered in Y
offset_x = (rect_length / 2) - (sq_length / 2)

# First small square (negative X edge)
sq1 = (
    cq.Workplane("XY")
    .center(-offset_x, sq_y)
    .rect(sq_length, sq_width)
    .extrude(sq_height)
)

# Second small square (positive X edge)
sq2 = (
    cq.Workplane("XY")
    .center(offset_x, sq_y)
    .rect(sq_length, sq_width)
    .extrude(sq_height)
)

# Combine all solids
result = base.union(sq1).union(sq2)

result.val().exportStl("MCTS_with_CoT.stl")