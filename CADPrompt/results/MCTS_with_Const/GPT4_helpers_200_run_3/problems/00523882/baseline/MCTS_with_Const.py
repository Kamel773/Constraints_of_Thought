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
profile1 = right_trapezoid_profile(base1, top1, height1)
wp1 = cq.Workplane('XY').polyline(profile1).close().extrude(width1)
profile2 = right_trapezoid_profile(base2, top2, height2)
solid2 = cq.Workplane('XY').polyline(profile2).close().extrude(width2)
solid2 = solid2.rotate((0, 0, 0), (0, 1, 0), 90)
attach_x = base1 / 2 + width2 / 2
attach_y = 0
attach_z = width1 / 2
wp1_center_z = width1 / 2
solid2_center_z = width2 / 2
center_shift_z = wp1_center_z - solid2_center_z
translate_vec = (attach_x, 0, 0)
solid2 = solid2.translate(translate_vec)
result = wp1.union(solid2)
pass
result.val().exportStl('MCTS_with_Const.stl')
