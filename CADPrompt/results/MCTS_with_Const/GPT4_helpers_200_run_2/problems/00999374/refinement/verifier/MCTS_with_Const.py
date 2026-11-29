import cadquery as cq
import math

# Fix for the original error: the extrusion height measured was too small.
# The issue comes from the sketch: polyline points were not closed in the Z=0 plane, causing a tiny extrusion due to implicit closure to the origin.
# Explicitly specify all four points (in correct order), ensure closure, and extrude from Z=0.

# Given points
p1 = (-0.215997, -0.071707)
p2 = (0.283196/2 - 0.086266, -0.571139/2 + 0.128415)
p3 = (0.283196/2 + 0.154673, 0.571139/2 - 0.103869)
p4 = (0.283196/3 - 0.094331, 0.571139 - 0.45031)

rhombus_pts = [p1, p2, p3, p4]

# Extrude the closed profile by the correct height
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

# Create the prism centered at (0,0,0)
prism = (
    cq.Workplane("XY")
    .box(rect_x, rect_y, rect_z, centered=(True, True, True))
)

# Rotate around Z by -41.7 deg (in-place)
prism = prism.rotate((0, 0, 0), (0, 0, 1), -41.7)

# Move to specified location
prism = prism.translate((0.223543, -0.361526, 0.301748))

# To ensure a single solid, fuse the prism to the main body so they touch.
# The request says: "Attach this rectangular prism to the center of one of the extruded edges on the rhombus"
# We'll pick the edge between p2 and p3 (the 'top' edge of the rhombus in sketch plane)

# Calculate center of the edge between p2 and p3 (in XY)
edge_center = ((p2[0] + p3[0]) / 2, (p2[1] + p3[1]) / 2)

# The top face of the main body is at z = 0.493701
attach_z = 0.493701 / 2  # main body is extruded from z=0 up
# Let's attach the prism so its bottom face is flush with the top face of the main body
# The prism is centered at its own origin; its half-height is rect_z / 2
# So we need to translate in Z by (main body top face + rect_z/2)
prism_attach_z = 0.493701 + rect_z / 2

# Now, we want to move the prism so its local (0,0,0) is at the edge center (in XY) and correct Z
prism_for_attach = (
    cq.Workplane("XY")
    .box(rect_x, rect_y, rect_z, centered=(True, True, True))
    .rotate((0, 0, 0), (0, 0, 1), -41.7)
    .translate((edge_center[0], edge_center[1], prism_attach_z))
)

# Union the prism to the main body
result = main_body.union(prism_for_attach)

# Export the final model as STL
result.val().exportStl("MCTS_with_Const.stl")
