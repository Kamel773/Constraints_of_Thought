import cadquery as cq
import math
# Step 1: Create a regular octagon sketch with each side measuring 1.00328 units.
sides = 8
side_length = 1.00328
# The radius (distance from center to vertex) of a regular polygon is:
# R = side_length / (2 * sin(pi / n)), where n = number of sides
radius = side_length / (2 * math.sin(math.pi / sides))
wp = cq.Workplane('XY').polygon(sides, 2 * radius)
# Step 2: Extrude the octagon sketch to a height of 0.271665 units.
height = 0.271665
solid = wp.extrude(height)
# Step 3: Rotate the extruded solid 22.4 degrees around Z, then -90 degrees around X.
rotated = solid.rotate((0, 0, 0), (0, 0, 1), 22.4).rotate((0, 0, 0), (1, 0, 0), -90)
# Translate to (-0.176576, 0, 0.286546)
translated = rotated.translate((-0.176576, 0, 0.286546))
# Export the final solid
translated.val().exportStl("MCTS_with_CoT.stl")