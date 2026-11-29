import cadquery as cq
import math

# Define rhombus points
p0 = (-0.215997, -0.071707)
p1 = (0.283196/2 - 0.086266, -0.571139/2 + 0.128415)
p2 = (0.283196/2 + 0.154673, 0.571139/2 - 0.103869)
p3 = (0.283196/3 - 0.094331, 0.571139 - 0.45031)

# Evaluate the actual points numerically
_283196 = 0.283196
_571139 = 0.571139

pt0 = (-0.215997, -0.071707)
pt1 = (_283196/2 - 0.086266, -_571139/2 + 0.128415)
pt2 = (_283196/2 + 0.154673, _571139/2 - 0.103869)
pt3 = (_283196/3 - 0.094331, _571139 - 0.45031)
rhombus_pts = [pt0, pt1, pt2, pt3]

# Create 2D rhombus sketch
main_body = (
    cq.Workplane("XY")
    .polyline(rhombus_pts)
    .close()
    .extrude(0.493701)
)

# Create rectangular prism (excavator arm)
arm_length = 0.78659
arm_width = 0.1323
arm_height = 0.203642

arm = (
    cq.Workplane("XY")
    .box(arm_width, arm_length, arm_height, centered=(True, True, True))
)

# Rotate the prism by -41.7 deg around Z
arm = arm.rotate((0, 0, 0), (0, 0, 1), -41.7)

# Translate prism to specified location
arm = arm.translate((0.223543, -0.361526, 0.301748))

# Combine arm with main body
result = main_body.union(arm)

result.val().exportStl("MCTS_with_CoT.stl")