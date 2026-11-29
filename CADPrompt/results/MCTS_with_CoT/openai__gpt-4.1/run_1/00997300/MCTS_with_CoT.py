import cadquery as cq
import math
# Step 1: Create the main cylinder
result = cq.Workplane("XY").circle(1.5/2).extrude(0.375)
# Step 2: Cut central hole
result = result.faces("<Z").workplane().hole(0.1875)
# Step 3: Cut three smaller holes in a triangular pattern
num_holes = 3
radius = 0.24375
angle_step = 360 / num_holes
for i in range(num_holes):
    angle_rad = math.radians(i * angle_step)
    x = radius * math.cos(angle_rad)
    y = radius * math.sin(angle_rad)
    result = result.faces("<Z").workplane().transformed(offset=(x, y, 0)).hole(0.1125)
result.val().exportStl("MCTS_with_CoT.stl")