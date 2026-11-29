import cadquery as cq
import math

# Parameters
length = 0.46077
width = 0.75
height = 0.048077
open_angle_deg = 140  # obtuse angle between 'pages'
open_angle_rad = math.radians(open_angle_deg)

# The "spine" will be at y = 0, each page will rotate about the x axis at y = 0
# Compute the offset for each rectangle's center from the spine (along y)
half_width = width / 2

# Create left "page" rectangle
left = (
    cq.Workplane("XY")
    .center(0, half_width)
    .rect(length, width)
    .extrude(height)
    .translate((0, -half_width, 0))
    .rotate((0,0,0), (1,0,0), -(open_angle_deg/2))
)

# Create right "page" rectangle
right = (
    cq.Workplane("XY")
    .center(0, -half_width)
    .rect(length, width)
    .extrude(height)
    .translate((0, half_width, 0))
    .rotate((0,0,0), (1,0,0), (open_angle_deg/2))
)

# Combine the two pages at the spine
result = left.union(right)

result.val().exportStl("MCTS_with_Const.stl")