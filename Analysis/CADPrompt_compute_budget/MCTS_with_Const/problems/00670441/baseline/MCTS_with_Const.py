import cadquery as cq
import math
# Calculate the radius (distance from center to vertex) for a regular octagon with side length s
s = 1.00328
n = 8
radius = s / (2 * math.sin(math.pi / n))
# Draw the octagon on XY plane
result = cq.Workplane("XY").polygon(n, 2 * radius).extrude(0.271665)
# Apply the required rotations and translation
result = result.rotate((0, 0, 0), (0, 0, 1), 22.4)
result = result.rotate((0, 0, 0), (1, 0, 0), -90)
result = result.translate((-0.176576, 0, 0.286546))
result.val().exportStl("MCTS_with_Const.stl")