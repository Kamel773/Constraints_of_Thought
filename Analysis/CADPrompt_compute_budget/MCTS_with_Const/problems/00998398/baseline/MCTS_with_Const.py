import cadquery as cq
import math

top_height = 0.204477
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349
extrude_length = 0.75

def dist(p1, p2):
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])

pt1 = (0, top_height)
pt2 = (-mid_length/2 + mid_shift, 0)
pt3 = (-bottom_length/2 + bottom_shift, -bottom_height)
pt4 = (bottom_length/2 + bottom_shift, -bottom_height)
pt5 = (mid_length/2 + mid_shift, 0)

actual_bottom_edge = dist(pt3, pt4)
if not math.isclose(actual_bottom_edge, bottom_length, rel_tol=1e-7, abs_tol=1e-9):
    raise ValueError(f"Bottom edge length is {actual_bottom_edge} but should be {bottom_length}")

pentagon_pts = [pt1, pt2, pt3, pt4, pt5]
result = (
    cq.Workplane("XY")
    .polyline(pentagon_pts)
    .close()
    .extrude(extrude_length)
)

if not result.val().isValid():
    raise ValueError("Resulting solid is not valid.")
if not result.val().Solid().isSolid():
    raise ValueError("Resulting object is not a solid.")

result.val().exportStl("MCTS_with_Const.stl")