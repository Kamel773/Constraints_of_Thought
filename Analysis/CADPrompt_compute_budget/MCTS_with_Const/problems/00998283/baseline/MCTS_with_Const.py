import cadquery as cq
base = 0.3
_top = 0.225
height = 0.1875
length = 0.75
x0 = -base / 2
x1 = base / 2
y0 = -height / 2
y1 = height / 2
top_left_x = -_top / 2
top_right_x = _top / 2
points = [(x0, y0), (x1, y0), (top_right_x, y1), (top_left_x, y1)]
result = cq.Workplane('XY').polyline(points).close().extrude(length)
face = result.faces('<Z').val()
verts = list(face.vertices())
verts = sorted(verts, key=lambda v: (v.toTuple()[1], v.toTuple()[0]))
import math
base_edge_len = math.dist(verts[0].toTuple(), verts[1].toTuple())
top_edge_len = math.dist(verts[2].toTuple(), verts[3].toTuple())
result.val().exportStl('MCTS_with_Const.stl')