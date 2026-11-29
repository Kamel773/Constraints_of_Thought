import cadquery as cq
import math

# Points for the irregular rhombus
points = [
    (-0.215997, -0.071707),
    (0.283196/2 - 0.086266, -0.571139/2 + 0.128415),
    (0.283196/2 + 0.154673, 0.571139/2 - 0.103869),
    (0.283196/3 - 0.094331, 0.571139 - 0.45031)
]

# Extrude the rhombus sketch
height = 0.493701
sketch = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(height)
)

# Dimensions of the rectangular prism
rect_x = 0.1323
rect_y = 0.78659
rect_z = 0.203642

# Create the rectangular prism (centered at origin for now)
prism = (
    cq.Workplane("XY")
    .box(rect_x, rect_y, rect_z, centered=[True, True, True])
)

# Rotate the prism by -41.7 deg around Z
prism = prism.rotate((0,0,0), (0,0,1), -41.7)

# Translate the prism to the specified position
prism = prism.translate((0.223543, -0.361526, 0.301748))

# Fuse the prism to the main body
result = sketch.union(prism)

# Export
result.val().exportStl("ToT.stl")