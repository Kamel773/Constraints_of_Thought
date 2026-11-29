# Import the necessary module
from cadquery import cq

# There is no need to reset units in CadQuery as it uses mm by default
# Step 1: Create a large cylindrical object
large_cylinder = (
    cq.Workplane('XY').cylinder(0.375,0.75)
)

# Step 2: Create a central hole through the cylinder
central_hole = (
    cq.Workplane('XY').circle(0.09375).extrude(0.375)
)
result = large_cylinder - central_hole

# Step 3: Calculate the position of the smaller holes
import math
number_of_holes = 3
distance_to_center = 0.24375
arrangement = 'triangular'
positions_smaller_holes = []
for i in range(number_of_holes):
    angle =2 * math.pi * i / number_of_holes
    x = distance_to_center * math.cos(angle)
    y = distance_to_center * math.sin(angle)
    positions_smaller_holes.append((x, y))

# Step 4: Create three smaller holes around the central hole
diameter_smaller_holes =0.1125
smaller_holes = (
    cq.Workplane('XY')
    .moveTo(positions_smaller_holes[0][0], positions_smaller_holes[0][1])  # Move to the first hole position
    .circle(diameter_smaller_holes / 2)
    .extrude(0.375)
    + cq.Workplane('XY')
      .moveTo(positions_smaller_holes[1][0], positions_smaller_holes[1][1])
      .circle(diameter_smaller_holes / 2)
      .extrude(0.375)
    + cq.Workplane('XY')
      .moveTo(positions_smaller_holes[2][0], positions_smaller_holes[2][1])
      .circle(diameter_smaller_holes / 2)
      .extrude(0.375)
)
result = result - smaller_holes
result.val().exportStl('Const.stl')