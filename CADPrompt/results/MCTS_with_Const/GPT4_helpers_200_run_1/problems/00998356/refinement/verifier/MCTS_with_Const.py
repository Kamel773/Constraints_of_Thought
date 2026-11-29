import cadquery as cq
import math
base = 1.19143
height = 0.85714
flat_top_height = height - 0.085714
extrude_height = 0.085714
fillet_radius = 0.094286
hole_diameter = 0.094286
fillet_outer_diameter = 0.214604
half_base = base / 2
p1 = (-half_base, 0)
p2 = (half_base, 0)
p3 = (0, height)
m = height / half_base
x_flat = flat_top_height / m
flat_left = (-x_flat, flat_top_height)
flat_right = (x_flat, flat_top_height)
triangle_pts = [p1, p2, flat_right, flat_left]
sk = (
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
)
solid = sk.extrude(extrude_height)
# Fillet only the two *edges* at base, not vertices
# Find base edges (the bottom ones on the Z=0 face)
base_edges = solid.faces("<Z").edges()

# Find the two edges closest to (p1,p2)
edges = [e for e in base_edges]
def dist_to_p1p2(edge):
    verts = list(edge.Vertices())
    midx = sum([v.X for v in verts])/2
    midy = sum([v.Y for v in verts])/2
    # Choose min distance to p1 or p2
    return min((midx - p1[0])**2 + (midy - p1[1])**2, (midx - p2[0])**2 + (midy - p2[1])**2)
# Sort base edges by proximity to p1 or p2
base_edges_sorted = sorted(edges, key=dist_to_p1p2)
# Select two closest edges
edges_to_fillet = base_edges_sorted[:2]
solid = solid.edges(lambda e: e in edges_to_fillet).fillet(fillet_radius)
corner_offset = fillet_radius + 0.02
hole1 = (p1[0] + corner_offset * math.cos(math.pi/4), p1[1] + corner_offset * math.sin(math.pi/4))
hole2 = (p2[0] - corner_offset * math.cos(math.pi/4), p2[1] + corner_offset * math.sin(math.pi/4))
hole3 = (0, flat_top_height - corner_offset)
hole_points = [hole1, hole2, hole3]
solid = solid.faces("<Z").workplane().pushPoints(hole_points).hole(hole_diameter)
rect_width = 0.25
rect_height = 0.12
rect_center_y = flat_top_height - rect_height / 2
solid = solid.cut(
    cq.Workplane("XY")
    .center(0, rect_center_y)
    .rect(rect_width, rect_height)
    .extrude(extrude_height + 0.01)
)
base_hole_offset = 0.14
base_hole_center = (0, base_hole_offset)
base_hole_diameter = 0.13
solid = solid.cut(
    cq.Workplane("XY")
    .center(*base_hole_center)
    .circle(base_hole_diameter / 2)
    .extrude(extrude_height + 0.01)
)
result = solid.rotate((0, 0, 0), (1, 0, 0), 180)
result.val().exportStl("MCTS_with_Const.stl")
