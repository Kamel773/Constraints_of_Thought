import cadquery as cq
import math
rect_length = 0.46077
rect_width = 0.75
rect_height = 0.048077
open_angle_deg = 140
half_angle_rad = math.radians(open_angle_deg / 2)
left_origin = (-rect_width / 2, 0)
right_origin = (rect_width / 2, 0)
wp_left = cq.Workplane("XY").transformed(rotate=(0, 0, -open_angle_deg / 2))
left_wire = wp_left.moveTo(left_origin[0], left_origin[1]).rect(rect_width, rect_length).wire()
left_solid = left_wire.extrude(rect_height)
wp_right = cq.Workplane("XY").transformed(rotate=(0, 0, open_angle_deg / 2))
right_wire = wp_right.moveTo(right_origin[0], right_origin[1]).rect(rect_width, rect_length).wire()
right_solid = right_wire.extrude(rect_height)
result = left_solid.union(right_solid)
result.val().exportStl("MCTS_with_Const.stl")