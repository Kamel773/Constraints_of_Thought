import cadquery as cq
h0 = 0.25
h1 = 0.25
h2 = 0.25
l0 = 0.75
l1 = 0.5
l2 = 0.25
w = 0.5
pts = [
    (0, 0),
    (l0, 0),
    (l0, h0),
    (l1, h0),
    (l1, h0 + h1),
    (l2, h0 + h1),
    (l2, h0 + h1 + h2),
    (0, h0 + h1 + h2),
    (0, 0)
]
profile = cq.Workplane('XY').polyline(pts).close()
result = profile.extrude(w)
result = result.translate((0.375, -0.25, -0.020659))
result.val().exportStl('MCTS_with_Const.stl')