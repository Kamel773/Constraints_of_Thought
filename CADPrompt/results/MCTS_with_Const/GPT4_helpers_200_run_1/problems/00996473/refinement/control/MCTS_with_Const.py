import cadquery as cq

length = 1.5
width = 0.40625
height = 0.023438
hole_diameter = 0.046875
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Hole positions (relative to lower-left corner at (0,0))
hole1_x = side_padding
hole1_y = width / 2
hole2_x = length - right_padding
hole2_y = width_padding
hole3_x = length - right_padding
hole3_y = width - width_padding

# Build base solid
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Cut holes from the top face. Workplane centers at middle of top face, so translate positions accordingly
hole_points = [
    (hole1_x - length/2, hole1_y - width/2),
    (hole2_x - length/2, hole2_y - width/2),
    (hole3_x - length/2, hole3_y - width/2)
]

result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints(hole_points)
    .hole(hole_diameter)
)

# Move so bottom face is at Z=0
result = result.translate((0, 0, height/2))

result.val().exportStl("MCTS_with_Const.stl")
