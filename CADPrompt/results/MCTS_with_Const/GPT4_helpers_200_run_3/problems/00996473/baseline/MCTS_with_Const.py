import cadquery as cq

# Dimensions
length = 1.5
width = 0.40625
height = 0.023438
hole_dia = 0.046875
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Build the base rectangle
result = cq.Workplane('XY').box(length, width, height)

# Calculate positions for the holes
# Rectangle center is at (0,0), so half-length and half-width for reference
half_length = length / 2
half_width = width / 2

# Hole 1 (near left end, centered on width)
hole1_x = -half_length + left_padding
hole1_y = 0

# Holes 2 and 3 (near right end), symmetric about width center
hole23_x = half_length - right_padding
hole2_y =  half_width - side_padding - hole_dia / 2
hole3_y = -half_width + side_padding + hole_dia / 2

# Cut the three holes through the block
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .pushPoints([
        (hole1_x, hole1_y),
        (hole23_x, hole2_y),
        (hole23_x, hole3_y)
    ])
    .hole(hole_dia)
)

# Translate so the base aligns with Z=0 (shift up by half the height)
result = result.translate((0, 0, height / 2))

result.val().exportStl("MCTS_with_Const.stl")