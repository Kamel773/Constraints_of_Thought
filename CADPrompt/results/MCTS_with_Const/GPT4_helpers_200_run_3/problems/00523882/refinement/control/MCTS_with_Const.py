import cadquery as cq
import math

def right_trapezoid_profile(base_len, top_len, height):
    dx = (base_len - top_len) / 2
    pts = [(-base_len / 2, 0), (base_len / 2, 0), (top_len / 2, height), (-top_len / 2, height)]
    return pts

# First trapezoidal prism parameters
base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011

# Second trapezoidal prism parameters
base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835

# First trapezoid profile and solid (extrude along Z)
profile1 = right_trapezoid_profile(base1, top1, height1)
wp1 = cq.Workplane('XY').polyline(profile1).close().extrude(width1)

# Second trapezoid profile and solid (extrude along X, so rotate profile)
# Draw on YZ, so extrusion is along X
profile2 = right_trapezoid_profile(base2, top2, height2)
wp2 = cq.Workplane('YZ').polyline(profile2).close().extrude(width2)

# Position the second trapezoid so its side aligns to the +X face of the first
# The first prism extends from Z=0 to Z=width1
# The second prism is extruded along X from 0 to width2, profile centered at X=0
# We want the second prism's -X face flush with first prism's +X face, and centered in Y
# Place the base of the second prism flush with the side of the first prism, centered vertically
# Position: move to (X = base1/2, Y = 0, Z = width1/2 - width2/2) and rotate so extrusion is along X
# Since we used 'YZ' as base plane for the second, its local origin is at X=0
# So: translate along X to base1/2 + width2/2 to attach to +X face of first
attach_x = base1 / 2 + width2 / 2
attach_y = 0
# The YZ profile is centered at Y=0, Z=0; but first prism profile is at Z=0 (bottom), so align bottoms
# The first prism's bottom is at Y=0, Z=0, and the second's at Y=0, Z=0
# To align bottom faces: no Z translation needed
solid2 = wp2.translate((attach_x, 0, 0))

# Union the two solids
result = wp1.union(solid2)

result.val().exportStl('MCTS_with_Const.stl')
