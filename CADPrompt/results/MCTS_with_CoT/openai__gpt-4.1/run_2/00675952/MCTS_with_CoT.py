import cadquery as cq
base_length = 1.49593
top_length = 0.910569
trapezoid_height = 0.382114
prism_width = 0.589754
x_shift = 0.026423
half_base = base_length / 2
half_top = top_length / 2
half_height = trapezoid_height / 2
# Trapezoid vertices, centered at origin, then shifted along x-axis
pt1 = (-(half_base) + x_shift, -half_height)
pt2 = ((half_base) + x_shift, -half_height)
pt3 = ((half_top) + x_shift, half_height)
pt4 = (-(half_top) + x_shift, half_height)
trapezoid = cq.Workplane("XY").polyline([pt1, pt2, pt3, pt4, pt1]).close()
prism = trapezoid.extrude(prism_width)
prism.val().exportStl("MCTS_with_CoT.stl")