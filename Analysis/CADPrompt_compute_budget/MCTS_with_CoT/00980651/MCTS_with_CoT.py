import cadquery as cq
import math
# Step 1: Create a regular hexagon sketch with 6 sides and a side length of 1.47802 units
num_sides = 6
side_length = 1.47802
hex_radius = side_length / (2 * math.sin(math.pi / num_sides))
hexagon = cq.Workplane("XY").polygon(num_sides, 2 * hex_radius)
# Step 2: Extrude the hexagon sketch to a height of 0.5 units
hex_solid = hexagon.extrude(0.5)
# Step 3: Create a cylinder with a diameter of 1.2 units and a height of 0.25 units
cylinder = cq.Workplane("XY").circle(1.2 / 2).extrude(0.25)
# Position the cylinder on top of the hexagon
cylinder = cylinder.translate((0, 0, 0.5))
# Combine the solids
result = hex_solid.union(cylinder)
result.val().exportStl("MCTS_with_CoT.stl")