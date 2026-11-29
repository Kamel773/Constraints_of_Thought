import cadquery as cq

length = 1.5
width = 0.40625
height = 0.023438
hole_diameter = 0.046875
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

wp = cq.Workplane('XY').rect(length, width).extrude(height)

hole1_x = -length/2 + left_padding
hole1_y = 0
hole2_x = length/2 - right_padding
hole2_y = width/2 - side_padding
hole3_x = hole2_x
hole3_y = -width/2 + side_padding

holes = [
    (hole1_x, hole1_y),
    (hole2_x, hole2_y),
    (hole3_x, hole3_y)
]

for x, y in holes:
    wp = wp.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([(x, y)]).hole(hole_diameter)

wp = wp.translate((0, 0, height/2))

result = wp
result.val().exportStl("MCTS_with_Const.stl")
