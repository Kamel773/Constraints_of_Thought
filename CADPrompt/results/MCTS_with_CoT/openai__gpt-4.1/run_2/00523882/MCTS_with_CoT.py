import cadquery as cq
import math

def right_trapezoid(base, top, height):
    dx = (base - top) / 2
    pts = [
        (0, 0),
        (base, 0),
        (base - dx, height),
        (dx, height)
    ]
    return pts

base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011

base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835

pts1 = right_trapezoid(base1, top1, height1)
solid1 = cq.Workplane("XY").polyline(pts1).close().extrude(width1)

pts2 = right_trapezoid(base2, top2, height2)
solid2_profile = cq.Workplane("YZ").polyline(pts2).close()
solid2 = solid2_profile.extrude(width2)

attach_x = base1
attach_y = (width1 - width2) / 2
attach_z = (height1 - height2) / 2

solid2 = solid2.translate((0, 0, 0))
solid2 = solid2.rotate((0, 0, 0), (0, 1, 0), -90)
solid2 = solid2.translate((attach_x, attach_y, attach_z))

result = solid1.union(solid2)

result.val().exportStl("MCTS_with_CoT.stl")