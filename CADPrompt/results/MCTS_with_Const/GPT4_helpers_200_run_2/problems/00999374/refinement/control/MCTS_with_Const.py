import cadquery as cq
import math

# Define the rhombus points (XY only)
p1 = (-0.215997, -0.071707)
p2 = (0.283196/2 - 0.086266, -0.571139/2 + 0.128415)
p3 = (0.283196/2 + 0.154673, 0.571139/2 - 0.103869)
p4 = (0.283196/3 - 0.094331, 0.571139 - 0.45031)
rhombus_pts = [p1, p2, p3, p4]

# Create the closed rhombus sketch and extrude
main_body = (
    cq.Workplane("XY")
    .polyline(rhombus_pts)
    .close()
    .extrude(0.493701)
)

# Rectangular prism dimensions
rect_x = 0.1323
rect_y = 0.78659
rect_z = 0.203642

# Create the rectangular prism centered on (0,0,0)
prism = (
    cq.Workplane("XY")
    .box(rect_x, rect_y, rect_z, centered=(True, True, True))
)

# Rotate the prism by -41.7 degrees around Z axis (about origin)
prism = prism.rotate((0, 0, 0), (0, 0, 1), -41.7)

# Move the prism to the specified location
prism = prism.translate((0.223543, -0.361526, 0.301748))

# Combine the main body and the prism
result = main_body.union(prism)

# Export the final model as STL
result.val().exportStl("MCTS_with_Const.stl")
