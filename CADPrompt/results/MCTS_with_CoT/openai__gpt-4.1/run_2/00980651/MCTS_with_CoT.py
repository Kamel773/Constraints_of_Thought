import cadquery as cq
import math
# Step 1: Create a regular hexagon sketch with 6 sides and a side length of 1.47802 units
num_sides = 6
side_length = 1.47802
radius = side_length / (2 * math.sin(math.pi / num_sides))
hex_sketch = cq.Workplane('XY').polygon(num_sides, 2 * radius * math.sin(math.pi / num_sides) / math.sin(math.pi / (num_sides/2)))
# Step 2: Extrude the hexagon sketch to a height of 0.5 units
hex_solid = hex_sketch.extrude(0.5)
# Step 3: Create a cylinder with a diameter of 1.2 units and a height of 0.25 units, placing it on top of the hexagon
cyl = cq.Workplane('XY').circle(1.2/2).extrude(0.25)
cyl = cyl.translate((0, 0, 0.5))
# Combine the hexagonal prism and the cylinder
result = hex_solid.union(cyl)
result.val().exportStl("MCTS_with_CoT.stl")