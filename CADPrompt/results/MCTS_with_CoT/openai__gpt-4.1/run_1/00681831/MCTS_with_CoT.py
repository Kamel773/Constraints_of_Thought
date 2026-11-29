import cadquery as cq
import math
circle_diameter = 0.955953
width = 0.295686
trapezium_base = 0.163062
trapezium_top = 0.163062
trapezium_height = circle_diameter - 0.698688
center_x = 0
center_y = 0
trapezium_center_y = circle_diameter / 2 - trapezium_height / 2
half_base = trapezium_base / 2
half_top = trapezium_top / 2
bl = (center_x - half_base, trapezium_center_y - trapezium_height / 2)
br = (center_x + half_base, trapezium_center_y - trapezium_height / 2)
tr = (center_x + half_top, trapezium_center_y + trapezium_height / 2)
tl = (center_x - half_top, trapezium_center_y + trapezium_height / 2)
circle = cq.Workplane('XY').circle(circle_diameter / 2).extrude(width)
trapezium_wire = cq.Workplane('XY').polyline([bl, br, tr, tl, bl]).close().workplane(offset=0).extrude(width)
result = circle.cut(trapezium_wire)
result = result.translate((0, width / 2, -0.272116))
result.val().exportStl("MCTS_with_CoT.stl")