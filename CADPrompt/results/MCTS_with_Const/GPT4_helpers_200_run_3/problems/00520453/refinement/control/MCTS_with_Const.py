import cadquery as cq
base = 0.95149
height = 0.15482
extrude_depth = 0.11183
x0 = -base / 2
x1 = base / 2
y0 = 0
y1 = height
triangle_pts = [
    (x0, y0),
    (x1, y0),
    (0, y1)
]
# Use .close() only, do not repeat the first point
result = cq.Workplane('XY').polyline(triangle_pts).close().extrude(extrude_depth, both=False)
result.val().exportStl("MCTS_with_Const.stl")
