import cadquery as cq
import math
side_length = 1.5
num_sides = 6
prism_height = 0.016238
# The polygon() function in CadQuery sets the distance from center to vertex as the radius.
# To get the correct side length, calculate the radius from side length:
# side_length = 2 * radius * sin(pi / num_sides) => radius = side_length / (2 * sin(pi/num_sides))
# But CadQuery's polygon() uses "circumscribed" radius (center to vertex), so this formula is correct.
radius = side_length / (2 * math.sin(math.pi / num_sides))
# However, there can be floating point issues. Let's explicitly construct the hexagon from points:
pts = []
for i in range(num_sides):
    angle = 2 * math.pi * i / num_sides
    x = (side_length / (2 * math.sin(math.pi / num_sides))) * math.cos(angle)
    y = (side_length / (2 * math.sin(math.pi / num_sides))) * math.sin(angle)
    pts.append((x, y))
hex_base = cq.Workplane("XY").polyline(pts + [pts[0]]).close()
result = hex_base.extrude(prism_height)
result.val().exportStl("MCTS_with_Const.stl")
