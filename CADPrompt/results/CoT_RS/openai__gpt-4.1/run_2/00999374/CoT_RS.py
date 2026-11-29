import cadquery as cq
import math

# Step 1: Define the rhombus points
points = [
    (-0.215997, -0.071707),
    (0.283196/2 - 0.086266, -0.571139/2 + 0.128415),
    (0.283196/2 + 0.154673, 0.571139/2 - 0.103869),
    (0.283196/3 - 0.094331, 0.571139 - 0.45031)
]

# Step 2: Create the 2D rhombus sketch and extrude
rhombus = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(0.493701)
)

# Step 3: Create the rectangular prism (the 'arm')
arm_length = 0.78659
arm_width = 0.1323
arm_height = 0.203642

arm = (
    cq.Workplane("XY")
    .box(arm_width, arm_length, arm_height, centered=(True, True, False))
    .rotate((0,0,0), (0,0,1), -41.7)
    .translate((0.223543, -0.361526, 0.301748))
)

# Step 4: Combine the two parts
excavator = rhombus.union(arm)

# Step 5: Export as STL
excavator.val().exportStl("CoT_RS.stl")
