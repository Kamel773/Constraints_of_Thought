import cadquery as cq
import math
length = 0.46077
width = 0.75
height = 0.048077
angle_deg = 140
half_angle_rad = math.radians(angle_deg / 2)
half_length = length / 2
left_origin = (-half_length * math.cos(half_angle_rad), -half_length * math.sin(half_angle_rad))
right_origin = (half_length * math.cos(half_angle_rad), -half_length * math.sin(half_angle_rad))
left = (cq.Workplane("XY")
        .moveTo(left_origin[0], left_origin[1])
        .rect(length, width, centered=(False, True))
        .extrude(height))
right = (cq.Workplane("XY")
         .moveTo(right_origin[0], right_origin[1])
         .rect(length, width, centered=(False, True))
         .rotate((0,0,0), (0,0,1), angle_deg - 180)
         .extrude(height))
sketch = left.union(right)
result = sketch
result.val().exportStl("MCTS_with_Const.stl")