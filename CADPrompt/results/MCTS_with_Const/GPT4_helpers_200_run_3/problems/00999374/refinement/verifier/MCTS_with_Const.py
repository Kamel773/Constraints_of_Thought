import cadquery as cq
import math
# Define rhombus points
rhombus_pts = [
    (-0.215997, -0.071707),
    (0.283196/2 - 0.086266, -0.571139/2 + 0.128415),
    (0.283196/2 + 0.154673, 0.571139/2 - 0.103869),
    (0.283196/3 - 0.094331, 0.571139 - 0.45031)
]
# Extrude rhombus
main_body = (
    cq.Workplane("XY")
    .polyline(rhombus_pts)
    .close()
    .extrude(0.493701)
)
# Create rectangular prism
prism = (
    cq.Workplane("XY")
    .box(0.1323, 0.78659, 0.203642, centered=(True, True, True))
    .rotate((0,0,0), (0,0,1), -41.7)
    .translate((0.223543, -0.361526, 0.301748))
)
# Union prism to main body
result = main_body.union(prism)
result.val().exportStl("MCTS_with_Const.stl")
