import cadquery as cq

# Dimensions
length = 0.647727
width = 0.051136
height = 0.025568
sq_length = length / 16  # 0.0404829375
sq_width = width         # 0.051136
sq_height = height / 3   # 0.008522666666666667

# Base rectangle
base = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# Positions for square features: centered on short (width) sides
# Place at the middle of the width (y=0), at each end of the length (x=+/- half-length)
sq_x_offset = (length / 2)
sq_y = 0
sq_z = height

# Each square is centered on the end, so shift by half its own length back toward center
sq_center_offset = sq_length / 2

# Left small square (at negative x edge)
sq1 = (
    cq.Workplane("XY")
    .workplane(offset=height)
    .center(-sq_x_offset + sq_center_offset, sq_y)
    .box(sq_length, sq_width, sq_height, centered=(True, True, False))
)

# Right small square (at positive x edge)
sq2 = (
    cq.Workplane("XY")
    .workplane(offset=height)
    .center(sq_x_offset - sq_center_offset, sq_y)
    .box(sq_length, sq_width, sq_height, centered=(True, True, False))
)

# Union all features
result = base.union(sq1).union(sq2)

result.val().exportStl("MCTS_with_Const.stl")
