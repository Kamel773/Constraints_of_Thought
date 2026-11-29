import cadquery as cq

base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011

base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835

def make_right_trapezoid(wp, base_length, top_length, height):
    shift = base_length - top_length
    pts = [
        (0, 0),
        (base_length, 0),
        (base_length, height),
        (shift, height),
        (0, 0)
    ]
    return wp.polyline(pts).close()

wp1 = cq.Workplane("XY")
wp1 = make_right_trapezoid(wp1, base1, top1, height1)
prism1 = wp1.extrude(width1)

wp2 = cq.Workplane("XY")
wp2 = make_right_trapezoid(wp2, base2, top2, height2)
prism2 = wp2.extrude(width2)

prism2_aligned = prism2.translate((base1, 0, 0))

result = prism1.union(prism2_aligned)

result.val().exportStl("MCTS_with_Const.stl")