import cadquery as cq
import math
# Define rhombus points
pts = [
    (-0.215997, -0.071707),
    (0.283196/2 - 0.086266, -0.571139/2 + 0.128415),
    (0.283196/2 + 0.154673, 0.571139/2 - 0.103869),
    (0.283196/3 - 0.094331, 0.571139 - 0.45031)
]
# Main body: sketch and extrude rhombus
main_body = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(0.493701)
)
# Prism dimensions
prism_x = 0.1323
prism_y = 0.78659
prism_z = 0.203642
# Create the rectangular prism
prism = (
    cq.Workplane("XY")
    .box(prism_x, prism_y, prism_z, centered=(True, True, True))
    .rotate((0, 0, 0), (0, 0, 1), -41.7)
    .translate((0.223543, -0.361526, 0.301748))
)
# Attach the prism to the center of the second edge (from pt0 to pt1)
pt0 = pts[0]
pt1 = pts[1]
edge_center = (
    (pt0[0] + pt1[0]) / 2,
    (pt0[1] + pt1[1]) / 2,
    0.493701 / 2
)
prism_center = (0.223543, -0.361526, 0.301748)
translation = (
    edge_center[0] - prism_center[0],
    edge_center[1] - prism_center[1],
    edge_center[2] - prism_center[2]
)
prism = prism.translate(translation)
# Union both parts
result = main_body.union(prism)
result.val().exportStl("MCTS_with_Const.stl")