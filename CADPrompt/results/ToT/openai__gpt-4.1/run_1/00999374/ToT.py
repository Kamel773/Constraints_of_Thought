import cadquery as cq
import math

# Define points for the irregular rhombus
points = [
    (-0.215997, -0.071707),
    (0.283196/2 - 0.086266, -0.571139/2 + 0.128415),
    (0.283196/2 + 0.154673, 0.571139/2 - 0.103869),
    (0.283196/3 - 0.094331, 0.571139 - 0.45031)
]

# Extrude the rhombus sketch
main_body = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(0.493701)
)

# Create the rectangular prism (the 'arm')
arm = (
    cq.Workplane("XY")
    .box(0.1323, 0.78659, 0.203642, centered=(True, True, True))
)

# Rotate the arm by -41.7 degrees around Z
arm = arm.rotate((0, 0, 0), (0, 0, 1), -41.7)

# Translate the arm to the required position
arm = arm.translate((0.223543, -0.361526, 0.301748))

# Combine main body and arm
result = main_body.union(arm)

# Export to STL
result.val().exportStl("ToT.stl")