import cadquery as cq
import math
cyl_dia = 0.955953
cyl_width = 0.295686
trapezium_base = 0.163062
trapezium_top = 0.163062
trapezium_height = cyl_dia - 0.698688
circle_r = cyl_dia / 2
trapezium_base_y = circle_r
trapezium_top_y = circle_r - trapezium_height
left_base = (-trapezium_base/2, trapezium_base_y)
right_base = (trapezium_base/2, trapezium_base_y)
left_top = (-trapezium_top/2, trapezium_top_y)
right_top = (trapezium_top/2, trapezium_top_y)
profile = (
    cq.Workplane("XY")
    .circle(circle_r)
    .polyline([left_base, left_top, right_top, right_base, left_base])
    .close()
)
result = profile.extrude(cyl_width)
result = result.translate((0, cyl_width/2, -0.272116))
result.val().exportStl("MCTS_with_CoT.stl")