import cadquery as cq
base = 0.037173
height = 0.759401
thickness = 0.015931
rack_width = 0.008
outer_points = [
    (0, 0),
    (base, 0),
    (0, height)
]
# Calculate inner triangle points by offsetting inward
from cadquery import Vector
import math
def offset_point(p, edge_vec, normal_vec, d):
    # Move point p inward by distance d along the normal to edge_vec
    n = Vector(normal_vec).normalized()
    return (p[0] + n.x * d, p[1] + n.y * d)
# Edge 1: (0,0) to (base,0)
edge1 = (base, 0 - 0)
edgelen1 = math.hypot(*edge1)
normal1 = (0, 1)  # Upwards
# Edge 2: (base,0) to (0,height)
edge2 = (0 - base, height - 0)
edgelen2 = math.hypot(*edge2)
normal2 = (-height/edgelen2, base/edgelen2)
# Edge 3: (0,height) to (0,0)
edge3 = (0 - 0, 0 - height)
edgelen3 = math.hypot(*edge3)
normal3 = (-1, 0)  # Left
# Offset each point along the angle bisector at each vertex
# For right-angled triangle at (0,0), angle between edge1 and edge3 = 90 deg
# Bisector at (0,0): direction = normalized(sum of normals1 and normals3)
bisector0 = Vector(normal1).add(Vector(normal3)).normalized()
# At (base,0): between -edge1 and edge2
normal1b = (0, -1)
normal2b = (height/edgelen2, -base/edgelen2)
bisector1 = Vector(normal1b).add(Vector(normal2b)).normalized()
# At (0,height): between -edge2 and -edge3
normal2c = (-height/edgelen2, base/edgelen2)
normal3c = (1, 0)
bisector2 = Vector(normal2c).add(Vector(normal3c)).normalized()
# Move each vertex inward along its bisector by rack_width / sin(angle/2)
# Angles at vertices:
# (0,0): right angle, angle = pi/2
# (base,0): angle = atan(base/height)
# (0,height): angle = atan(height/base)
angle0 = math.pi/2
angle1 = math.atan(base/height)
angle2 = math.atan(height/base)
d0 = rack_width / math.sin(angle0/2)
d1 = rack_width / math.sin(angle1/2)
d2 = rack_width / math.sin(angle2/2)
inner0 = (0 + bisector0.x * d0, 0 + bisector0.y * d0)
inner1 = (base + bisector1.x * d1, 0 + bisector1.y * d1)
inner2 = (0 + bisector2.x * d2, height + bisector2.y * d2)
outer = [outer_points[0], outer_points[1], outer_points[2], outer_points[0]]
inner = [inner0, inner1, inner2, inner0]
result = (
    cq.Workplane("XY")
    .polyline(outer)
    .close()
    .polyline(inner[::-1])
    .close()
    .extrude(thickness)
)
result.val().exportStl("MCTS_with_Const.stl")
