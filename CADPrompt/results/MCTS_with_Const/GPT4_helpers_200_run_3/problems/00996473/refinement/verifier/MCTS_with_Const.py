import cadquery as cq
length = 1.5
width = 0.40625
height = 0.023438
hole_dia = 0.046875
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228
half_length = length / 2
half_width = width / 2
hole1_x = -half_length + left_padding
hole1_y = 0
hole23_x = half_length - right_padding
hole2_y = half_width - side_padding - hole_dia / 2
hole3_y = -half_width + side_padding + hole_dia / 2
result = cq.Workplane('XY').box(length, width, height)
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
result = result.translate((0, 0, height / 2))
result.val().exportStl("MCTS_with_Const.stl")
