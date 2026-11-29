import cadquery as cq
import math
# Corrected per feedback: The extrude height must be 0.493701. Double-check polyline closure and extrusion direction.
# Define rhombus points as XY (Z=0)
rhombus_pts = [
    (-0.215997, -0.071707),
    (0.283196/2 - 0.086266, -0.571139/2 + 0.128415),
    (0.283196/2 + 0.154673, 0.571139/2 - 0.103869),
    (0.283196/3 - 0.094331, 0.571139 - 0.45031)
]
# Main body: sketch and extrude rhombus upward by 0.493701
main_body = (
    cq.Workplane("XY")
    .polyline(rhombus_pts)
    .close()
    .extrude(0.493701)
)
# Prism dimensions
prism_x = 0.1323
prism_y = 0.78659
prism_z = 0.203642
# Create the rectangular prism centered at origin
prism = (
    cq.Workplane("XY")
    .box(prism_x, prism_y, prism_z, centered=(True, True, True))
)
# Rotate the prism by -41.7 degrees around Z
prism = prism.rotate((0, 0, 0), (0, 0, 1), -41.7)
# Translate the prism to center (0.223543, -0.361526, 0.301748)
prism = prism.translate((0.223543, -0.361526, 0.301748))
# Attach the prism so its center aligns to the center of the edge from pt0 to pt1 on the extruded rhombus, at half the extrusion height
pt0 = rhombus_pts[0]
pt1 = rhombus_pts[1]
edge_center = (
    (pt0[0] + pt1[0]) / 2,
    (pt0[1] + pt1[1]) / 2,
    0.493701/2
)
prism_center = (0.223543, -0.361526, 0.301748)
attachment_translation = (
    edge_center[0] - prism_center[0],
    edge_center[1] - prism_center[1],
    edge_center[2] - prism_center[2]
)
prism = prism.translate(attachment_translation)
# Union the prism to the main body
result = main_body.union(prism)
result.val().exportStl("MCTS_with_Const.stl")
