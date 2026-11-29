import cadquery as cq
triangle_points = [
    (0, 0),
    (1.04094, 0),
    (0, 0.465517)
]
result = cq.Workplane("XY").polyline(triangle_points).close().extrude(0.75)
result.val().exportStl("MCTS_with_Const.stl")