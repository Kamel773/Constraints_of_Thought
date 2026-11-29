import cadquery as cq
import math
# Step 1: Create a regular hexagon with 6 sides and side length 1.47802
side_len = 1.47802
n_sides = 6
radius = side_len / (2 * math.sin(math.pi / n_sides))
hex_sketch = cq.Workplane('XY').polygon(n_sides, 2 * radius)
# Step 2: Extrude hexagon to a height of 0.5 units
hex_prism = hex_sketch.extrude(0.5)
# Step 3: Create a cylinder with diameter 1.2 and height 0.25
cyl = cq.Workplane('XY').circle(1.2 / 2).extrude(0.25)
# Position cylinder on top of hexagon
cyl = cyl.translate((0, 0, 0.5))
# Combine hex prism and cylinder
result = hex_prism.union(cyl)
result.val().exportStl("MCTS_with_Const.stl")