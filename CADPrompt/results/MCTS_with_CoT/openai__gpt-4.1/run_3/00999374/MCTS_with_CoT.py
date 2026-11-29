import cadquery as cq
import math

# Define the rhombus points
pt1 = (-0.215997, -0.071707)
pt2 = (0.283196/2 - 0.086266, -0.571139/2 + 0.128415)
pt3 = (0.283196/2 + 0.154673, 0.571139/2 - 0.103869)
pt4 = (0.283196/3 - 0.094331, 0.571139 - 0.45031)
rhombus_pts = [pt1, pt2, pt3, pt4]

# Create the 2D sketch of the irregular rhombus
main_body_sketch = cq.Workplane("XY").polyline(rhombus_pts).close()

# Extrude the sketch to form the main body
main_body = main_body_sketch.extrude(0.493701)

# Create the rectangular prism (shovel arm)
arm_length = 0.78659
arm_width = 0.1323
arm_height = 0.203642
arm = cq.Workplane("XY").box(arm_width, arm_length, arm_height, centered=(True, True, True))

# Rotate the prism by -41.7 degrees around Z
arm = arm.rotate((0,0,0), (0,0,1), -41.7)

# Move the prism to the specified position
arm = arm.translate((0.223543, -0.361526, 0.301748))

# Combine the main body and the arm
result = main_body.union(arm)

# Export the result to STL
result.val().exportStl("MCTS_with_CoT.stl")