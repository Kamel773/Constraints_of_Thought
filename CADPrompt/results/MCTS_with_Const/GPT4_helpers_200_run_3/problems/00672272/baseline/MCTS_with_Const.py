import cadquery as cq
length = 0.647727
width = 0.051136
height = 0.025568
sq_length = length / 16
sq_height = height / 3
# Main rectangle
result = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))
# Positions for the two small squares (centered on short edges)
sq_x = (length / 2) - (sq_length / 2)
sq_y = 0
sq_z = height
# First square (left edge)
result = result.union(
    cq.Workplane("XY")
    .workplane(offset=height)
    .center(-sq_x, sq_y)
    .box(sq_length, width, sq_height, centered=(True, True, False))
)
# Second square (right edge)
result = result.union(
    cq.Workplane("XY")
    .workplane(offset=height)
    .center(sq_x, sq_y)
    .box(sq_length, width, sq_height, centered=(True, True, False))
)
result.val().exportStl("MCTS_with_Const.stl")