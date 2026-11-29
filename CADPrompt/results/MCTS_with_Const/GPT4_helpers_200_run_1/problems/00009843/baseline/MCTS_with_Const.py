import cadquery as cq
import math
# Base rectangle
length1 = 1.40217
width1 = 0.062517
height1 = 0.75
base = cq.Workplane('XY').box(length1, width1, height1)
# Second rectangle on top, centered in width, slightly smaller
length2 = 1.27174
width2 = 0.103421
height2 = 0.75
offset_z2 = height1 / 2 + height2 / 2
base = base.union(
    cq.Workplane('XY').transformed(offset=(0,0,offset_z2))
    .box(length2, width2, height2)
)
# Trapezoidal prism on top of second rectangle
trap_base = 1.33696
trap_top = 1.28  # slightly smaller than base
trap_height = 0.75
trap_width = 0.12  # slightly longer than width2
trap_angle_deg = 72
trap_angle_rad = math.radians(trap_angle_deg)
# Trapezoid points (centered at origin)
# y is width direction, x is length direction
b = trap_base / 2
t = trap_top / 2
w = trap_width / 2
points = [
    (-b, -w),
    (b, -w),
    (t, w),
    (-t, w)
]
# Place on top of second rectangle
offset_z3 = height1 + height2 + trap_height / 2
trap = cq.Workplane('XY').transformed(offset=(0,0,offset_z3))\
    .polyline(points).close().extrude(trap_height, both=False, combine=False, clean=True, taper=0)
# The extrude will extrude in +Z, but we want the prism thickness along Z, so rotate to extrude along Z
# Actually, as polyline is in XY, extrude along Z is correct
# Union all parts
result = base.union(trap)
result.val().exportStl("MCTS_with_Const.stl")