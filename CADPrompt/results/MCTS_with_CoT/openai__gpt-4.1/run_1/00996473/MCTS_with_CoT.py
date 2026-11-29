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

# Create base rectangle and extrude
result = cq.Workplane("XY").rect(length, width).extrude(height)

# Hole positions
# 1. Single hole near one end, centered along width
hole1_x = -length/2 + side_padding
hole1_y = 0
# 2. Two holes near opposite end, symmetrically placed across the width
hole2_x = length/2 - right_padding
hole2_y = width/2 - width_padding
hole3_x = length/2 - right_padding
hole3_y = -width/2 + width_padding

# Cut holes
result = (
    result
    .faces("+Z")
    .workplane()
    .pushPoints([(hole1_x, hole1_y), (hole2_x, hole2_y), (hole3_x, hole3_y)])
    .hole(hole_dia)
)

# Move so base is at Z=0 (origin)
result = result.translate((0, 0, height/2))

result.val().exportStl("MCTS_with_CoT.stl")