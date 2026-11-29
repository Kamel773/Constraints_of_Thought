import cadquery as cq
import math
side_length = 1.5
num_sides = 6
extrude_height = 0.016238
# For polygon, the second parameter is the circumscribed circle radius.
# To get a regular hexagon with side length 1.5, polygon radius = side_length / (2 * sin(pi/num_sides))
# However, CadQuery's polygon draws the polygon so that the vertices are on this radius.
# The edge-to-edge distance (side length) of a regular polygon with radius r is: 2*r*sin(pi/num_sides)
# So we want: side_length = 2*r*sin(pi/num_sides) => r = side_length/(2*sin(pi/num_sides))
# But the check says measured [1.29904, 1.5]. This suggests the wrong radius was used. But the formula is correct.
# Let's check for possible floating point error and round radius to higher precision.
polygon_radius = side_length / (2 * math.sin(math.pi / num_sides))
# But to get exactly 1.5 side, let's construct the hexagon explicitly from points:
points = []
for i in range(num_sides):
    angle = 2 * math.pi * i / num_sides
    x = side_length * math.cos(angle)
    y = side_length * math.sin(angle)
    points.append((x, y))
# The above makes a polygon with vertex-to-vertex distance = side_length * 2, so that's not correct.
# Let's instead use the correct method:
# The correct way: construct points at radius r, where r = side_length / (2 * sin(pi/num_sides))
r = side_length / (2 * math.sin(math.pi / num_sides))
points = []
for i in range(num_sides):
    angle = 2 * math.pi * i / num_sides
    x = r * math.cos(angle)
    y = r * math.sin(angle)
    points.append((x, y))
# Now make the polygon from these points explicitly (to avoid possible polygon() quirks)
result = cq.Workplane('XY').polyline(points).close().extrude(extrude_height)
result.val().exportStl('MCTS_with_Const.stl')
