import cadquery as cq

# Dimensions
length = 1.5
width = 0.40625
height = 0.023438
hole_diameter = 0.046875
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Hole positions (relative to rectangle origin at bottom left)
# Hole 1: Centered along width, near left end (side_padding from left edge)
hole1_x = side_padding
hole1_y = width / 2

# Holes 2 and 3: Symmetrically near right end (right_padding from right edge, width_padding from top/bottom)
hole2_x = length - right_padding
hole2_y = width_padding

hole3_x = length - right_padding
hole3_y = width - width_padding

# Create the base rectangle at origin (bottom left corner at (0,0,0))
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Cut the holes
result = (
    result.faces("+Z")
    .workplane(origin=(0, 0, height))
    .pushPoints([
        (hole1_x - length/2, hole1_y - width/2),
        (hole2_x - length/2, hole2_y - width/2),
        (hole3_x - length/2, hole3_y - width/2)
    ])
    .hole(hole_diameter)
)

# Translate so that the base is at Z=0, i.e., move up by height/2
result = result.translate((0, 0, height/2))

result.val().exportStl("MCTS_with_Const.stl")
