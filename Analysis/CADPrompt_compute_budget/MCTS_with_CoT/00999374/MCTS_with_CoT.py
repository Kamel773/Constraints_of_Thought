import cadquery as cq
import math

# Define the 2D points of the irregular rhombus
points = [
    (-0.215997, -0.071707),
    (0.283196/2 - 0.086266, -0.571139/2 + 0.128415),
    (0.283196/2 + 0.154673, 0.571139/2 - 0.103869),
    (0.283196/3 - 0.094331, 0.571139 - 0.45031)
]

# Compute the 2D points explicitly for clarity
p1 = (-0.215997, -0.071707)
p2 = (0.283196/2 - 0.086266, -0.571139/2 + 0.128415)  # (0.141598 - 0.086266, -0.2855695 + 0.128415)
p2 = (0.055332, -0.1571545)
p3 = (0.283196/2 + 0.154673, 0.571139/2 - 0.103869)  # (0.141598 + 0.154673, 0.2855695 - 0.103869)
p3 = (0.296271, 0.1817005)
p4 = (0.283196/3 - 0.094331, 0.571139 - 0.45031)  # (0.0943986667 - 0.094331, 0.571139 - 0.45031)
p4 = (0.0000676667, 0.120829)

rhombus_pts = [p1, p2, p3, p4]

# Create the rhombus sketch and extrude
main_body = (
    cq.Workplane("XY")
    .polyline(rhombus_pts)
    .close()
    .extrude(0.493701)
)

# Create the rectangular prism
prism_length = 0.78659
prism_width = 0.1323
prism_height = 0.203642
prism = (
    cq.Workplane("XY")
    .box(prism_width, prism_length, prism_height)
)

# Rotate the prism by -41.7 degrees about Z
prism = prism.rotate((0, 0, 0), (0, 0, 1), -41.7)

# Translate to the specified position
prism = prism.translate((0.223543, -0.361526, 0.301748))

# Combine the two solids
result = main_body.union(prism)

# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")