import cadquery as cq
base = 0.037173
height = 0.759401
thickness = 0.015931
triangle_points = [
    (0, 0),
    (base, 0),
    (0, height),
    (0, 0)
]
result = cq.Workplane("XY").polyline(triangle_points).close().extrude(thickness)
result.val().exportStl("MCTS_with_Const.stl")