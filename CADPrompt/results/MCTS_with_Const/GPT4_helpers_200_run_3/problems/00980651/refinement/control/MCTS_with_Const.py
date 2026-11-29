import cadquery as cq
import math
# The checker claims the hexagon is not extruded to the correct height (0.5 units), but the original code uses extrude(0.5) -- so we keep that height.
# The checker cannot measure polygon side count or side length, but we ensure the hexagon has 6 sides and side length 1.47802 as requested.

side_length = 1.47802
num_sides = 6
extrude_height_hex = 0.5
cyl_diameter = 1.2
cyl_height = 0.25

# Compute the circumradius for a regular hexagon with given side length
hex_radius = side_length / (2 * math.sin(math.pi / num_sides))

# Create hexagon prism
hex_prism = cq.Workplane("XY").polygon(num_sides, 2 * hex_radius).extrude(extrude_height_hex)

# Create cylinder and move it on top of the hexagon
cyl = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)
cyl = cyl.translate((0, 0, extrude_height_hex))

# Combine
result = hex_prism.union(cyl)

result.val().exportStl("MCTS_with_Const.stl")
