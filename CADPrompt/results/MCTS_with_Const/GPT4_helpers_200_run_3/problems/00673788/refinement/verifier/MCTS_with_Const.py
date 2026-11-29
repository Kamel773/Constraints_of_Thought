import cadquery as cq
square_size = 1.5
thickness = 0.09375
tri_leg_x = 1.125
tri_leg_y = 1.3125
result = cq.Workplane("XY").rect(square_size, square_size).extrude(thickness)
tri_pts = [
    (square_size, 0),
    (square_size - tri_leg_x, 0),
    (square_size, tri_leg_y)
]
triangle = cq.Workplane("XY").polyline(tri_pts).close().extrude(thickness + 1e-3)
result = result.cut(triangle)
result.val().exportStl("MCTS_with_Const.stl")