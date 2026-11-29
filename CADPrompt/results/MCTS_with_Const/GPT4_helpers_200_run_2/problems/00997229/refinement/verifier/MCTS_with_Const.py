import cadquery as cq
import math

rect_length = 0.848067
rect_width = 0.197368
dia_small = 0.157782
dia_large = 0.196626
hole_dia = 0.094737
thickness = 0.04

rect_x0 = -rect_length / 2
rect_x1 = rect_length / 2

circle1_center = (rect_x0, 0)
circle2_center = (rect_x1, 0)

r1 = dia_small / 2
r2 = dia_large / 2
dy = rect_width / 2

def arc_points(center, r, dy_sign):
    if abs(dy) >= r:
        return (center[0], center[1] + dy_sign * r)
    dx = math.sqrt(r * r - dy * dy)
    x = center[0] + dx
    y = center[1] + dy_sign * dy
    return (x, y)

# Top edge points
x1_left_pt = arc_points(circle1_center, r1, 1)
x2_right_pt = arc_points(circle2_center, r2, 1)

# Bottom edge points
x1_left_bot_pt = arc_points(circle1_center, r1, -1)
x2_right_bot_pt = arc_points(circle2_center, r2, -1)

sk = (
    cq.Workplane("XY")
    .moveTo(x1_left_pt[0], x1_left_pt[1])
    .lineTo(x2_right_pt[0], x2_right_pt[1])
    .threePointArc(x2_right_bot_pt, x1_left_bot_pt)
    .threePointArc(x1_left_bot_pt, x1_left_pt)
)

result = sk.extrude(thickness)
result = result.faces('<Z').workplane(centerOption="CenterOfMass").pushPoints([circle1_center, circle2_center]).hole(hole_dia)
result.val().exportStl("MCTS_with_Const.stl")