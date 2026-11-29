import cadquery as cq
import math
base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011
base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835
def right_trapezoid(w_base, w_top, h):
    dx = (w_base - w_top)
    return [
        (0, 0),
        (w_base, 0),
        (w_top, h),
        (0, h)
    ]
trapezoid1 = (
    cq.Workplane("XY")
    .polyline(right_trapezoid(base1, top1, height1))
    .close()
    .extrude(width1)
)
trapezoid2_profile = cq.Workplane("XY").polyline(right_trapezoid(base2, top2, height2)).close()
trapezoid2 = trapezoid2_profile.extrude(width2)
x_offset = (base1 - base2) / 2
z_offset = width1 - width2
trapezoid2 = trapezoid2.translate((x_offset, height1, z_offset))
result = trapezoid1.union(trapezoid2)
result.val().exportStl("MCTS_with_CoT.stl")