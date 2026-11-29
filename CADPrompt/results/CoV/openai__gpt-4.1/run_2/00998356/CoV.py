import cadquery as cq
from math import degrees, atan2, pi

base_len = 1.19143
height = 0.85714
fillet_r = 0.094286
outer_d = 0.214604
hole_d = 0.094286
thickness = 0.085714
flat_top_y = height - 0.08

# Compute bottom arc centers: left and right
arc_center_dx = (base_len / 2) - (outer_d / 2)
arc_center_y = outer_d / 2

# Left arc center
c1 = (-arc_center_dx, arc_center_y)
# Right arc center
c2 = (arc_center_dx, arc_center_y)

base_y = 0

# Top left and right points (post-cut)
side_len = ((flat_top_y - arc_center_y) ** 2 + (c1[0]) ** 2) ** 0.5
top_left = (c1[0] + (flat_top_y - arc_center_y) * (-c1[0]) / side_len, flat_top_y)
top_right = (c2[0] + (flat_top_y - arc_center_y) * (c2[0]) / side_len, flat_top_y)

# Sketch profile
s = cq.Workplane('XY')\
    .moveTo(c1[0], base_y + outer_d / 2)\
    .threePointArc(
        (c1[0] - fillet_r, arc_center_y + fillet_r),
        (c1[0], arc_center_y + outer_d / 2)
    )\
    .lineTo(top_left[0], flat_top_y)\
    .lineTo(top_right[0], flat_top_y)\
    .lineTo(c2[0], arc_center_y + outer_d / 2)\
    .threePointArc(
        (c2[0] + fillet_r, arc_center_y + fillet_r),
        (c2[0], base_y + outer_d / 2)
    )\
    .close()

solid = s.extrude(thickness)

# Hole positions: at left arc center, right arc center, and top flat edge center
hole_offset = 0.15
holes = [
    (c1[0], arc_center_y + outer_d / 2),
    (c2[0], arc_center_y + outer_d / 2),
    (0, flat_top_y - hole_offset)
]
solid = solid.faces('>Z').workplane().pushPoints(holes).hole(hole_d)

# Cut rectangle from top flat
rect_w = 0.35  # Corrected variable name from 'ect_w' to 'rect_w'
rect_h = 0.11
solid = solid.faces('>Z').workplane().center(0, flat_top_y - rect_h / 2).rect(rect_w, rect_h).cutBlind(-thickness)

# Cut cylindrical hole near base center
base_hole_y = arc_center_y + 0.03
base_hole_r = 0.07
solid = solid.faces('>Z').workplane().center(0, base_hole_y).hole(base_hole_r * 2)

# Export STL using .val().exportStl
solid.val().exportStl('CoV.stl')