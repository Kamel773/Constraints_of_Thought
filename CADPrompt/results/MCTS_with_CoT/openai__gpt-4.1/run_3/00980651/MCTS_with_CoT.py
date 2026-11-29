import cadquery as cq
import math

# Step 1: Create a regular hexagon sketch with 6 sides and a side length of 1.47802 units.
num_sides = 6
side_length = 1.47802
radius = side_length / (2 * math.sin(math.pi / num_sides))
hexagon = cq.Workplane("XY").polygon(num_sides, 2 * radius)

# Step 2: Extrude the hexagon sketch to a height of 0.5 units.
hexagon_extruded = hexagon.extrude(0.5)

# Step 3: Create a cylinder with a diameter of 1.2 units and a height of 0.25 units.
cyl_diameter = 1.2
cyl_height = 0.25
cylinder = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Place the cylinder on top of the hexagon
cylinder_on_hex = cylinder.translate((0, 0, 0.5))
result = hexagon_extruded.union(cylinder_on_hex)

result.val().exportStl("MCTS_with_CoT.stl")