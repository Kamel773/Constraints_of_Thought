import cadquery as cq
length = 0.375
width = 0.11438
height = 0.75
half_length = length / 2
half_width = width / 2
points = [
    (0, half_width),
    (half_length, 0),
    (0, -half_width),
    (-half_length, 0)
]
result = cq.Workplane('XY').polyline(points + [points[0]]).close().extrude(height)
result.val().exportStl("MCTS_with_Const.stl")