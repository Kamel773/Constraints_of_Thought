import cadquery as cq
import math
side_length = 1.5
num_sides = 6
extrude_height = 0.016238
radius = side_length / (2 * math.sin(math.pi / num_sides))
hex_sketch = cq.Workplane("XY").polygon(num_sides, 2 * radius)
prism = hex_sketch.extrude(extrude_height)
prism.val().exportStl("MCTS_with_CoT.stl")