import cadquery as cq
triangle_pts = [
    (0, 0),
    (0.75, 0),
    (0, 0.75)
]
wp = cq.Workplane("ZX").polyline(triangle_pts).close()
result = wp.extrude(0.03, both=True)
y_center = 0
result = result.translate((0, y_center, 0))
result.val().exportStl("MCTS_with_Const.stl")