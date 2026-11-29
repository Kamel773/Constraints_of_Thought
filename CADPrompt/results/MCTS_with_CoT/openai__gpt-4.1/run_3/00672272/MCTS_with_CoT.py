import cadquery as cq

# Dimensions
rect_length = 0.647727
rect_width = 0.051136
rect_height = 0.025568
sq_width = rect_width
sq_length = rect_length / 16
sq_height = rect_height / 3

# Main rectangle
result = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Positions for the two squares (centered on short edges)
sq_offset_x = (rect_length / 2) - (sq_length / 2)
sq_center_y = 0
sq_center_z = rect_height  # place on top of main rectangle

# First square (positive X edge)
sq1 = (
    cq.Workplane("XY")
    .center(sq_offset_x, 0)
    .rect(sq_length, sq_width)
    .extrude(sq_height)
)

# Second square (negative X edge)
sq2 = (
    cq.Workplane("XY")
    .center(-sq_offset_x, 0)
    .rect(sq_length, sq_width)
    .extrude(sq_height)
)

# Move both squares to sit on top of the main rectangle
sq1 = sq1.translate((0, 0, rect_height))
sq2 = sq2.translate((0, 0, rect_height))

# Combine all parts
final = result.union(sq1).union(sq2)

final.val().exportStl("MCTS_with_CoT.stl")