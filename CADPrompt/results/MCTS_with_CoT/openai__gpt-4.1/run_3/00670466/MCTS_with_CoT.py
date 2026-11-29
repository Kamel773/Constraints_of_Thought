import cadquery as cq
import math
base = 0.150756
height = 1.5
half_base = base / 2
t1 = (-half_base, 0)
t2 = (half_base, 0)
t3 = (0, height)
triangle = cq.Workplane('XY').polyline([t1, t2, t3, t1]).close()
solid = triangle.extrude(0.188445)
vertical_edges = solid.edges('|Z')
solid = vertical_edges.fillet(0.02)
solid.val().exportStl('MCTS_with_CoT.stl')