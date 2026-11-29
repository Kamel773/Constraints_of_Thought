import cadquery as cq
import math

# Step 1: Define the four 2D points for the irregular rhombus
pts = [
    (-0.215997, -0.071707),
    (0.055332, -0.127154),
    (0.295271, 0.182701),
    (0.000731, 0.120829)
]

# Step 2: Create a closed polyline (wire) from the points
rhombus_wire = cq.Workplane("XY").polyline(pts).close()

# Step 3: Extrude the closed rhombus sketch perpendicular to the XY plane
extrude_height = 0.493701
main_body = rhombus_wire.extrude(extrude_height)

# Step 4: Create a rectangular prism (the shovel arm or attachment)
prism_width = 0.1323
prism_depth = 0.78659
prism_height = 0.203642
# Centered box
prism = (
    cq.Workplane("XY")
    .box(prism_width, prism_depth, prism_height, centered=(True, True, True))
)

# Step 5: Rotate the prism by -41.7 degrees about the Z-axis
prism = prism.rotate((0, 0, 0), (0, 0, 1), -41.7)

# Step 6: Translate the prism to the specified attachment position
prism = prism.translate((0.223543, -0.361526, 0.301748))

# Step 7: Fuse the prism to the extruded rhombus main body
# To attach the prism to the center of one edge of the rhombus extrusion, 
# we'll choose the first edge (from pts[0] to pts[1]) as the target edge.
# Find the center of that edge at mid-height of the extrusion.
edge_start = pts[0]
edge_end = pts[1]
edge_center_2d = (
    (edge_start[0] + edge_end[0]) / 2,
    (edge_start[1] + edge_end[1]) / 2
)
edge_center_3d = (edge_center_2d[0], edge_center_2d[1], extrude_height / 2)

# Get the current center of the bottom face of the prism
prism_center = (0, 0, -prism_height / 2)

# Calculate the translation vector needed to align the bottom center of the prism with the edge center
# (But we've already positioned the prism as per the provided position, so just fuse)

# Union (fuse) the two solids
total = main_body.union(prism)

# Export to STL
result = total.val()
result.exportStl("Const.stl")