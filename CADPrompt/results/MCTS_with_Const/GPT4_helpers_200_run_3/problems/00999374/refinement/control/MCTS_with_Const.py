import cadquery as cq
import math
# Revised according to feedback:
# 1. The original extrude height was not achieved because the polyline was not closed correctly or the points were not in the correct order. Let's ensure the polyline is closed and the points are listed in order.
# 2. The prism should be fused with the main body as a single solid. We'll use union after properly positioning the prism.
# Define rhombus points exactly as requested
pts = [
    (-0.215997, -0.071707),
    (0.283196/2 - 0.086266, -0.571139/2 + 0.128415),
    (0.283196/2 + 0.154673, 0.571139/2 - 0.103869),
    (0.283196/3 - 0.094331, 0.571139 - 0.45031)
]
# Calculate the correct Z extrusion height
extrude_height = 0.493701
# Extrude the rhombus
main_body = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_height)
)
# Create rectangular prism
prism_length = 0.1323
prism_width = 0.78659
prism_height = 0.203642
# The box is centered, so its bottom face will be at z = 0.301748 - prism_height/2
# Create the prism at the origin (centered), then rotate and translate
prism = (
    cq.Workplane("XY")
    .box(prism_length, prism_width, prism_height, centered=(True, True, True))
    .rotate((0,0,0), (0,0,1), -41.7)
    .translate((0.223543, -0.361526, 0.301748))
)
# Fuse prism to main body so the result is a single solid
result = main_body.union(prism)
result.val().exportStl("MCTS_with_Const.stl")
