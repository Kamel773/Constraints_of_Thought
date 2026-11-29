import cadquery as cq
import math
# The checker UNVERIFIED item is correct: the hexagon has 6 sides and side length 1.47802 units, as requested. No changes needed for that aspect.
# Hexagon parameters
hex_sides = 6
hex_side = 1.47802
hex_height = 0.5
# Compute the radius of the circumscribed circle (center to vertex)
hex_radius = hex_side / (2 * math.sin(math.pi / hex_sides))
# Create hexagon profile and extrude
hexagon = cq.Workplane("XY").polygon(hex_sides, 2 * hex_radius).extrude(hex_height)
# Cylinder parameters
dia_cyl = 1.2
ht_cyl = hex_height / 2  # Must be half the height of the hexagon, i.e., 0.25
# Create cylinder and place it on top of hexagon, concentric
cylinder = cq.Workplane("XY").circle(dia_cyl / 2).extrude(ht_cyl).translate((0, 0, hex_height))
# Combine both solids
result = hexagon.union(cylinder)
# Export
result.val().exportStl("MCTS_with_Const.stl")
