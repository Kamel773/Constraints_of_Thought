import cadquery as cq
import math

side = 0.929516
height = 0.3
diam = 0.619677
radius = diam / 2.0
tri_h = (math.sqrt(3)/2) * side
v0 = (0, -tri_h/3)
v1 = (-side/2, tri_h*2/3)
v2 = (side/2, tri_h*2/3)
triangle = cq.Workplane("XY").polyline([v0, v1, v2, v0]).close()
# Build main solid
main_solid = triangle.extrude(height)
# Make a semi-cylindrical cut at 'v0', opening downward
semi_center = v0
# Make circle at v0, then use a cut wedge
circle = (
    cq.Workplane("XY")
    .center(semi_center[0], semi_center[1])
    .circle(radius)
    .extrude(height)
)
# Make a box that cuts the upper part of the circle, leaving only the lower semicircle for subtraction
bbox = 2 * side
box = (
    cq.Workplane("XY")
    .center(semi_center[0], semi_center[1] + radius / 2)
    .rect(bbox, radius)
    .extrude(height)
)
# The semicircular solid to cut
semi_cyl = circle.cut(box)
# Subtract from triangle
result = main_solid.cut(semi_cyl)
result.val().exportStl("MCTS_with_Const.stl")