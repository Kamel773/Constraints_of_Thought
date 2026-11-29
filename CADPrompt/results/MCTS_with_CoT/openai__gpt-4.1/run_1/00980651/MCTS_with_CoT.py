import cadquery as cq
import math

# Step 1: Create a regular hexagon with 6 sides and a side length of 1.47802 units
num_sides = 6
side_length = 1.47802
radius = side_length / (2 * math.sin(math.pi / num_sides))
hexagon = cq.Workplane("XY").polygon(num_sides, 2 * radius)

# Step 2: Extrude the hexagon to a height of 0.5 units
hex_solid = hexagon.extrude(0.5)

# Step 3: Create the cylinder and place it on top of the hexagon
cyl_diameter = 1.2
cyl_height = 0.25
cylinder = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Position the cylinder on top of the hexagon, centered
result = hex_solid.union(cylinder.translate((0, 0, 0.5)))

# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")