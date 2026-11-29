import cadquery as cq
import math

side = 0.929516
height = 0.3
diam = 0.619677
radius = diam / 2.0
tri_h = (math.sqrt(3) / 2) * side
# Triangle vertices (equilateral, pointing down)
v0 = (0, -tri_h / 3)  # bottom vertex
v1 = (-side / 2, tri_h * 2 / 3)  # left top
v2 = (side / 2, tri_h * 2 / 3)   # right top
# Sketch triangle outline
triangle = cq.Workplane("XY").polyline([v0, v1, v2, v0]).close()
# Cut semicircle from bottom vertex (v0), opening downward
# Place full circle at v0
circle = (
    cq.Workplane("XY")
    .center(v0[0], v0[1])
    .circle(radius)
    .extrude(height)
)
# Use a box (above v0) to cut top half, leaving only lower semicircle
bbox = side * 2
box = (
    cq.Workplane("XY")
    .center(v0[0], v0[1] + radius / 2)
    .rect(bbox, radius)
    .extrude(height)
)
semi_cyl = circle.cut(box)
# Extrude triangle
main_solid = triangle.extrude(height)
# Subtract semicircular cutout
result = main_solid.cut(semi_cyl)
result.val().exportStl("MCTS_with_Const.stl")
