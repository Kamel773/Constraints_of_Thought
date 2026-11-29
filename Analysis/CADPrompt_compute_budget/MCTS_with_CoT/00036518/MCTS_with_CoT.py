import cadquery as cq
import math
# Parameters
cyl_diam = 0.375
cyl_radius = cyl_diam / 2
cyl_height = 0.691189
slice_top_offset = 0.208765
# Base cylinder
cyl = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)
# Slicing prism (oversized for clean cut)
prism_length = cyl_diam * 2
prism_width = cyl_diam * 2
prism_height = cyl_height * 2
# Define points for the angled slicing prism
# - Start at one edge of the cylinder's base: (-r, -r, 0)
# - Go up to the corresponding top edge: (-r, -r, h)
# - Move along the top + offset: (-r + offset, r, h)
# - Angle down to the opposite edge at base: (r, r, 0)
# - Complete the loop
r = cyl_radius
h = cyl_height
o = slice_top_offset
# These points define a 3D quadrilateral (trapezoid) in space
poly_pts = [
    (-r - 0.1, -r - 0.1, 0),
    (-r - 0.1, -r - 0.1, h + 0.1),
    (-r + o + 0.1, r + 0.1, h + 0.1),
    (r + 0.1, r + 0.1, 0)
]
# Create a large slicing prism based on those points, extruded wide enough to cut the cylinder
slice_profile = cq.Workplane("front").polyline([
    (poly_pts[0][0], poly_pts[0][2]),
    (poly_pts[1][0], poly_pts[1][2]),
    (poly_pts[2][0], poly_pts[2][2]),
    (poly_pts[3][0], poly_pts[3][2]),
    (poly_pts[0][0], poly_pts[0][2])
]).close()
slicing_body = slice_profile.extrude(prism_width, both=True).translate((0, 0, 0))
# Position slicing_body so it fully covers the cylinder
# Subtract slicing prism from the cylinder
result = cyl.cut(slicing_body)
# (Optional) Reposition for proper orientation if needed (here, keep default)
result.val().exportStl("MCTS_with_CoT.stl")