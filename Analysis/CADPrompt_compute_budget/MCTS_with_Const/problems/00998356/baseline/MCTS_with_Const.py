import cadquery as cq
import math
base_length = 1.19143
height = 0.85714
fillet_radius = 0.094286
fillet_outer_diam = 0.214604
hole_diameter = 0.094286
extrude_height = 0.085714
flat_top_height = 0.85714
half_base = base_length / 2
pt_left = (-half_base, 0)
pt_right = (half_base, 0)
pt_top = (0, height)
flat_offset = 0.02
flat_y = flat_top_height - flat_offset
def side_intersect(y, x0, y0, x1, y1):
    if y1 == y0:
        return x0
    t = (y - y0) / (y1 - y0)
    return x0 + t * (x1 - x0)
x_flat_left = side_intersect(flat_y, pt_left[0], pt_left[1], pt_top[0], pt_top[1])
x_flat_right = side_intersect(flat_y, pt_right[0], pt_right[1], pt_top[0], pt_top[1])
poly_pts = [pt_left, pt_right, (x_flat_right, flat_y), (x_flat_left, flat_y)]
wp = cq.Workplane("XY")
profile_sketch = wp.polyline(poly_pts).close()
extruded = profile_sketch.extrude(extrude_height)
def edge_selector(e):
    try:
        sp = e.startPoint()
        ep = e.endPoint()
        return ((abs(sp.x + half_base) < 1e-6 or abs(sp.x - half_base) < 1e-6) and abs(sp.y - ep.y) > 1e-6)
    except Exception:
        return False
edges_to_fillet = extruded.edges(edge_selector)
if len(edges_to_fillet.vals()) > 0:
    fillet_edges = edges_to_fillet.fillet(fillet_radius)
else:
    fillet_edges = extruded
solid = fillet_edges
hole_offset = 0.13
hole_left = (pt_left[0] + hole_offset, pt_left[1] + hole_offset)
hole_right = (pt_right[0] - hole_offset, pt_right[1] + hole_offset)
hole_top_x = (x_flat_left + x_flat_right) / 2
hole_top = (hole_top_x, flat_y - hole_offset)
for pos in [hole_left, hole_right, hole_top]:
    solid = solid.faces("<Z").workplane().center(pos[0], pos[1]).hole(hole_diameter)
notch_width = 0.25
notch_height = 0.08
notch_depth = extrude_height + 0.01
notch_center_x = (x_flat_left + x_flat_right) / 2
notch_y = flat_y - notch_height / 2
solid = solid.faces(">Z").workplane().center(notch_center_x, notch_y).rect(notch_width, notch_height).cutBlind(-notch_depth)
base_hole_offset_y = 0.12
base_hole_diam = 0.12
solid = solid.faces("<Z").workplane().center(0, base_hole_offset_y).hole(base_hole_diam)
result = solid.rotate((0, 0, 0), (1, 0, 0), 180)
result.val().exportStl("MCTS_with_Const.stl")