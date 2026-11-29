import cadquery as cq
import math

# Points for irregular rhombus
pts = [
    (-0.215997, -0.071707),
    (0.283196/2 - 0.086266, -0.571139/2 + 0.128415),
    (0.283196/2 + 0.154673, 0.571139/2 - 0.103869),
    (0.283196/3 - 0.094331, 0.571139 - 0.45031)
]

# Start a 2D sketch on the XY plane
sketch = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
)

# Extrude the sketch to form the main body
body_height = 0.493701
main_body = sketch.extrude(body_height)

# Create the rectangular prism (the 'arm')
arm_size = (0.1323, 0.78659, 0.203642)
arm = (
    cq.Workplane("XY")
    .box(*arm_size)
)

# Rotate arm by -41.7 degrees about Z
arm_rotated = arm.rotate((0,0,0), (0,0,1), -41.7)

# Move arm to target position
arm_position = (0.223543, -0.361526, 0.301748)
arm_moved = arm_rotated.translate(arm_position)

# Combine the two bodies
result = main_body.union(arm_moved)

# Export to STL
result.val().exportStl("ToT.stl")