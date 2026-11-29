import cadquery as cq
import math

# Step 1: Define the rhombus points
# From the description, points:
# [(-0.215997, -0.071707), (0.055332, -0.1271545), (0.296271, 0.1827005), (0.000064, 0.120829)]
rhombus_pts = [
    (-0.215997, -0.071707),
    (0.055332, -0.1271545),
    (0.296271, 0.1827005),
    (0.000064, 0.120829)
]

# Step 2: Sketch and extrude the rhombus
main_body = (
    cq.Workplane("XY")
    .polyline(rhombus_pts)
    .close()
    .extrude(0.493701)
)

# Step 3: Create the rectangular prism (the shovel handle)
prism_length = 0.78659  # Y
prism_width = 0.1323    # X
prism_height = 0.203642 # Z
prism = (
    cq.Workplane("XY")
    .box(prism_width, prism_length, prism_height)
)

# Step 4: Rotate the prism by -41.7 deg around Z, then translate to (0.223543, -0.361526, 0.301748)
# The box is centered at origin by default.
prism = (
    prism
    .rotate((0,0,0), (0,0,1), -41.7)
    .translate((0.223543, -0.361526, 0.301748))
)

# Step 5: Union the prism with the main body
assembly = main_body.union(prism)

# Step 6: Export as STL
assembly.val().exportStl("MCTS.stl")