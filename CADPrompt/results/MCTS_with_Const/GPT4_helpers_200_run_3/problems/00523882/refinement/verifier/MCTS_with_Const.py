import cadquery as cq
import math

def right_trapezoid_profile(base_len, top_len, height):
    dx = (base_len - top_len) / 2
    pts = [(-base_len / 2, 0), (base_len / 2, 0), (top_len / 2, height), (-top_len / 2, height)]
    return pts

base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011

base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835

# First trapezoidal prism
profile1 = right_trapezoid_profile(base1, top1, height1)
wp1 = cq.Workplane('XY').polyline(profile1).close().extrude(width1)

# Second (larger, thinner) trapezoidal prism
profile2 = right_trapezoid_profile(base2, top2, height2)
solid2 = cq.Workplane('XY').polyline(profile2).close().extrude(width2)

# Rotate solid2 90 degrees about Y so its extrusion is along X
solid2 = solid2.rotate((0,0,0), (0,1,0), 90)

# Position solid2: attach to the +X face of wp1
# Center solid2 in Y and Z relative to wp1
# wp1's X face is at +width1/2, solid2's center is at 0 after rotation
attach_x = width1/2 + width2/2
attach_y = 0
# Align bottom faces in Z (assuming both start at Z=0)
# But solid2 after rotation is centered in Z; so we need to shift it up by (height2/2 - height1/2)
# But since both are drawn from Y=0, just align bottom faces in Z
z_shift = (height1 - height2)/2
solid2 = solid2.translate((attach_x, 0, z_shift))

result = wp1.union(solid2)
result.val().exportStl('MCTS_with_Const.stl')
