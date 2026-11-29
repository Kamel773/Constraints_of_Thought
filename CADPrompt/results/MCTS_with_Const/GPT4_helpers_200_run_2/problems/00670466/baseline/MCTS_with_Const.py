import cadquery as cq
import math
base_length = 0.150756
height = 1.5
extrude_height = 0.188445
half_base = base_length / 2
pt1 = (-half_base, 0)
pt2 = (half_base, 0)
pt3 = (0, height)
triangle = cq.Workplane('XY').polyline([pt1, pt2, pt3, pt1]).close()
result = triangle.extrude(extrude_height)
edges = result.edges('<Y')
base_edge = min(edges, key=lambda e: abs(e.BoundingBox().zlen - 0))
base_len = base_edge.Length()
zmin = result.val().BoundingBox().zmin
zmax = result.val().BoundingBox().zmax
actual_height = zmax - zmin
result.val().exportStl('MCTS_with_Const.stl')