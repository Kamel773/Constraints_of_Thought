import cadquery as cq

width = 0.333333
thickness = 0.083333
length = 0.75 - thickness  # 0.666667
leg_width = thickness

points = [
    (0, 0),
    (length, 0),
    (length, leg_width),
    (leg_width, leg_width),
    (leg_width, width),
    (0, width),
    (0, 0)
]

result = cq.Workplane("XY").polyline(points).close().extrude(thickness)
result.val().exportStl("MCTS_with_Const.stl")