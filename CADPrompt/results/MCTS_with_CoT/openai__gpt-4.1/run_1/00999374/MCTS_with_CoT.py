import cadquery as cq
import math

# Define rhombus points
points = [
    (-0.215997, -0.071707),
    (0.283196/2 - 0.086266, -0.571139/2 + 0.128415),
    (0.283196/2 + 0.154673, 0.571139/2 - 0.103869),
    (0.283196/3 - 0.094331, 0.571139 - 0.45031)
]

# Evaluate points numerically for clarity
p0 = (-0.215997, -0.071707)
p1 = (0.283196/2 - 0.086266, -0.571139/2 + 0.128415)
p2 = (0.283196/2 + 0.154673, 0.571139/2 - 0.103869)
p3 = (0.283196/3 - 0.094331, 0.571139 - 0.45031)

pts = [p0, p1, p2, p3]

# Create the rhombus sketch
wp = cq.Workplane("XY")
sketch = wp.polyline(pts).close()

# Extrude to create main body
main_body = sketch.extrude(0.493701)

# Define prism dimensions
prism_length = 0.78659
prism_width = 0.1323
prism_height = 0.203642

# Create the rectangular prism oriented along Y
prism = cq.Workplane("XY").box(prism_width, prism_length, prism_height, centered=(True, True, True))

# Rotate the prism by -41.7 degrees about Z
prism = prism.rotate((0,0,0), (0,0,1), -41.7)

# Translate the prism to the specified position
prism = prism.translate((0.223543, -0.361526, 0.301748))

# Combine the main body and the arm
result = main_body.union(prism)

result.val().exportStl("MCTS_with_CoT.stl")