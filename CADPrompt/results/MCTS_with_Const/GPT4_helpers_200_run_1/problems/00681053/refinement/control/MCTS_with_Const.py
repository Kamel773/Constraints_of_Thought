import cadquery as cq
import math

length = 0.46077
width = 0.75
height = 0.048077
open_angle_deg = 140
open_angle_rad = math.radians(open_angle_deg)
half_angle = open_angle_deg / 2

half_width = width / 2

# Left page: hinge at (0,0,0), centered at (0, half_width, height/2), rotate -half_angle about X
left = (
    cq.Workplane("XY")
    .center(0, half_width)
    .rect(length, width)
    .extrude(height)
    .translate((0, 0, height/2))
    .rotate((0,0,0), (1,0,0), -half_angle)
    .translate((0,0,-height/2))
)

# Right page: hinge at (0,0,0), centered at (0, -half_width, height/2), rotate +half_angle about X
right = (
    cq.Workplane("XY")
    .center(0, -half_width)
    .rect(length, width)
    .extrude(height)
    .translate((0, 0, height/2))
    .rotate((0,0,0), (1,0,0), half_angle)
    .translate((0,0,-height/2))
)

result = left.union(right)

result.val().exportStl("MCTS_with_Const.stl")
