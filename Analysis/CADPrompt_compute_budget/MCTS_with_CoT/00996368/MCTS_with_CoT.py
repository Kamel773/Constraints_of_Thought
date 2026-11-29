import cadquery as cq
import math
rect_width = 0.399631
rect_height = 0.091591
semihex_length = (2/3) * rect_width
semihex_max_width = 0.188808
w = rect_width
h = rect_height
l = semihex_length
shw = semihex_max_width
semihex_pts = [
    (0, 0),
    (l/4, shw/2),
    (l/2, shw),
    (3*l/4, shw/2),
    (l, 0)
]
sketch = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(w, 0)
    .lineTo(w, h)
    .lineTo(0, h)
    .close()
    .moveTo(0, 0)
    .spline([cq.Vector(pt[0], pt[1]) for pt in semihex_pts[1:]])
    .close()
)
result = sketch.extrude(0.133054)
result.val().exportStl("MCTS_with_CoT.stl")