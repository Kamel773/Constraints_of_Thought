import cadquery as cq
import math
side_len = 1.47802
n_sides = 6
radius = side_len / (2 * math.sin(math.pi / n_sides))
hex_sketch = cq.Workplane('XY').polygon(n_sides, 2 * radius)
hex_prism = hex_sketch.extrude(0.5)
cyl = cq.Workplane('XY').circle(1.2 / 2).extrude(0.25)
cyl = cyl.translate((0, 0, 0.5))
result = hex_prism.union(cyl)
result.val().exportStl("MCTS_with_Const.stl")