import cadquery as cq
from math import atan2, sin, cos, sqrt, pi

base_length = 1.19143
triangle_height = 0.85714
corner_inner_radius = 0.094286
corner_outer_diameter = 0.214604
corner_outer_radius = corner_outer_diameter / 2
corner_hole_diameter = 0.094286
corner_hole_radius = corner_hole_diameter / 2
extrude_thickness = 0.085714
top_flat_height = 0.85714
top_cut_rect_width = 0.35
top_cut_rect_height = 0.13
base_center_hole_diameter = 0.15
base_center_hole_offset = 0.15

# Triangle vertices
v1 = (-base_length / 2, 0)
v2 = (base_length / 2, 0)
v3 = (0, top_flat_height)
top_flat_y = top_flat_height
triangle_pts = [v1, v2, v3]

# bisector offset for holes
hole_offset = corner_outer_radius + corner_hole_radius + 0.01

def bisector_offset(pt, adj1, adj2, offset):
    v1x, v1y = adj1[0] - pt[0], adj1[1] - pt[1]
    v2x, v2y = adj2[0] - pt[0], adj2[1] - pt[1]
    mag1 = sqrt(v1x ** 2 + v1y ** 2)
    mag2 = sqrt(v2x ** 2 + v2y ** 2)
    u1x, u1y = v1x / mag1, v1y / mag1
    u2x, u2y = v2x / mag2, v2y / mag2
    bx = (u1x + u2x)
    by = (u1y + u2y)
    bm = sqrt(bx * bx + by * by)
    bx, by = bx / bm, by / bm
    return (pt[0] + bx * offset, pt[1] + by * offset)

# Calculate hole positions
hole1 = bisector_offset(v1, v2, v3, hole_offset)
hole2 = bisector_offset(v2, v1, v3, hole_offset)
hole3 = bisector_offset(v3, v1, v2, hole_offset)

# ---- Build the profile and extrude first! ----
result = (
    cq.Workplane('XY')
    .polyline([v1, v2, v3, v1])  # Ensure closed wire for face
    .close()
    .fillet(corner_inner_radius)
    .extrude(extrude_thickness)
)
# Fillet the proper triangle corners
result = result.edges('|Y and (<X or >X)').fillet(corner_outer_radius - corner_inner_radius)

# Add holes (must be done after extrusion for through-holes)
result = result.faces('>Z').workplane(centerOption='projected', offset=-extrude_thickness/2).pushPoints([hole1, hole2, hole3]).hole(corner_hole_diameter)

# Top cut
result = result.faces('>Z').workplane(centerOption='projected').center(0, top_flat_height - top_cut_rect_height / 2).rect(top_cut_rect_width, top_cut_rect_height).cutThruAll()

# Center base hole
result = result.faces('>Z').workplane(centerOption='projected', offset=-extrude_thickness / 2).center(0, base_center_hole_offset).hole(base_center_hole_diameter)

# Export STL (CadQuery 2.1+, use .val().exportStl)
result.val().exportStl('CTP.stl')