import cadquery as cq
import math
rect_length = 0.46077
rect_width = 0.75
rect_height = 0.048077
open_angle_deg = 140
spine_y = 0
left_wp = cq.Workplane("XY").transformed(rotate=(0, 0, -open_angle_deg/2))
right_wp = cq.Workplane("XY").transformed(rotate=(0, 0, open_angle_deg/2))
# Both rectangles must share the same edge (the 'spine') at y=0, x=0
left_rect = left_wp.center(0, rect_length/2).rect(rect_width, rect_length).extrude(rect_height)
right_rect = right_wp.center(0, rect_length/2).rect(rect_width, rect_length).extrude(rect_height)
result = left_rect.union(right_rect)
result.val().exportStl("MCTS_with_Const.stl")
