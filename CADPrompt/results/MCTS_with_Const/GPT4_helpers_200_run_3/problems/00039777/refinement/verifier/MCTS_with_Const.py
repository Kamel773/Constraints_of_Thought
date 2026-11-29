import cadquery as cq
length = 0.725228
height = 0.103604
quarter = length / 4
half = length / 2
obtuse_offset = 0.0155
pts = [
    (0, 0),
    (length, 0),
    (0.932436, quarter + obtuse_offset),
    (1.05676, half),
    (0.932436, length - (quarter + obtuse_offset)),
    (length, length),
    (0, length)
]
wp = cq.Workplane('XY').polyline(pts).close()
solid = wp.extrude(height)
result = solid
result.val().exportStl("MCTS_with_Const.stl")
