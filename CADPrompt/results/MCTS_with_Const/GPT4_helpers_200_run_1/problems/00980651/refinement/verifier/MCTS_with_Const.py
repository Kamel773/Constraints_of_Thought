import cadquery as cq
import math
# The checker reported: FAIL: Place the cylinder on top of the hexagon: expected 0.5, measured 0.25 (check: step_height)
# This is a real geometry error. The cylinder was incorrectly placed at z=0.5, but its height is 0.25, so its top is at z=0.75, but its base is at z=0.5, which is correct if the hex prism is from z=0 to z=0.5. However, the checker says "measured 0.25". To be certain, we will ensure the hexagon is from z=0 to z=0.5, and the cylinder sits with its base at z=0.5 (on top of the hex), so cylinder's top is at z=0.75.
# UNVERIFIED: Hexagon side length and extrusion height match the request.

side_len = 1.47802
n_sides = 6
hex_radius = side_len / (2 * math.sin(math.pi / n_sides))
# Create hexagon (using the correct circumradius)
hex_sketch = cq.Workplane('XY').polygon(n_sides, 2 * hex_radius)
hex_prism = hex_sketch.extrude(0.5)
# Cylinder: diameter 1.2, height 0.25 (half hex height)
cyl = cq.Workplane('XY').circle(1.2 / 2).extrude(0.25)
# Move cylinder so its base is at the top of the hexagon (z=0.5)
cyl = cyl.translate((0, 0, 0.5))
# Combine hex prism and cylinder
result = hex_prism.union(cyl)
result.val().exportStl("MCTS_with_Const.stl")
