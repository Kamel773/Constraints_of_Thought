import cadquery as cq
import math
# Parameters
d_rect = 0.157782  # rectangle width, set to not exceed dia_small
tl_rect = 0.848067  # rectangle length
dia_small = 0.157782  # diameter of left end circle
dia_large = 0.196626  # diameter of right end circle
hole_dia = 0.094737  # diameter of both holes
thickness = 0.04
# Centers of end circles
x0 = -tl_rect/2
x1 = tl_rect/2
small_center = (x0, 0)
large_center = (x1, 0)
# Calculate tangent points for left (small) circle and rectangle
if d_rect > dia_small:
    raise ValueError("Rectangle width cannot be larger than small circle diameter")
left_arg = min(1.0, max(-1.0, (d_rect/2)/(dia_small/2)))
left_angle = math.acos(left_arg)
left_dx = math.cos(left_angle) * (dia_small/2)
left_dy = math.sin(left_angle) * (dia_small/2)
p1 = (x0 + left_dx, left_dy)
p8 = (x0 + left_dx, -left_dy)
# Tangent points for right (large) circle and rectangle
if d_rect > dia_large:
    raise ValueError("Rectangle width cannot be larger than large circle diameter")
right_arg = min(1.0, max(-1.0, (d_rect/2)/(dia_large/2)))
right_angle = math.acos(right_arg)
right_dx = math.cos(right_angle) * (dia_large/2)
right_dy = math.sin(right_angle) * (dia_large/2)
p4 = (x1 - right_dx, right_dy)
p5 = (x1 - right_dx, -right_dy)
t = cq.Workplane("XY")
t = t.moveTo(*p1)
t = t.lineTo(*p4)
t = t.radiusArc((x1, 0), dia_large/2)
t = t.lineTo(*p5)
t = t.lineTo(*p8)
t = t.radiusArc((x0, 0), dia_small/2)
t = t.close()
t = t.extrude(thickness)
t = t.faces("<Z").workplane(centerOption="CenterOfMass").pushPoints([small_center, large_center]).hole(hole_dia)
result = t
result.val().exportStl("MCTS_with_Const.stl")