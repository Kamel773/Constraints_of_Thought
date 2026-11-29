import cadquery as cq
import math

# 1. Sketch the irregular rhombus shape
rhombus_points = [
    (-0.215997, -0.071707),
    (0.283196/2 - 0.086266, -0.571139/2 + 0.128415),
    (0.283196/2 + 0.154673, 0.571139/2 - 0.103869),
    (0.283196/3 - 0.094331, 0.571139 - 0.45031)
]

# Extrude the rhombus to form the main body
main_body = (
    cq.Workplane("XY")
    .polyline(rhombus_points)
    .close()
    .extrude(0.493701)
)

# 2. Create the rectangular prism for the shovel arm
prism = (
    cq.Workplane("XY")
    .box(0.1323, 0.78659, 0.203642)
)

# 3. Rotate the prism by -41.7 degrees around the Z axis
prism_rotated = prism.rotate((0,0,0), (0,0,1), -41.7)

# 4. Move the prism to the specified position
prism_translated = prism_rotated.translate((0.223543, -0.361526, 0.301748))

# 5. Combine the main body and the prism (union)
excavator = main_body.union(prism_translated)

# 6. Export the model as STL
excavator.val().exportStl("CoT_RS.stl")
