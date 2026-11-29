import cadquery as cq
import math

# Step 1: Define the points for the irregular rhombus
points = [
    (-0.215997, -0.071707),
    (0.283196/2 - 0.086266, -0.571139/2 + 0.128415),
    (0.283196/2 + 0.154673, 0.571139/2 - 0.103869),
    (0.283196/3 - 0.094331, 0.571139 - 0.45031)
]

# Step 2: Create the rhombus face and extrude it
main_body = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(0.493701)
)

# Step 3: Create the rectangular prism (the 'arm')
prism_length = 0.78659  # Along Y
prism_width = 0.1323    # Along X
prism_height = 0.203642 # Along Z

prism = (
    cq.Workplane("XY")
    .box(prism_width, prism_length, prism_height)
)

# Step 4: Rotate and translate the prism
# Rotate -41.7 deg about Z
prism = prism.rotate((0,0,0), (0,0,1), -41.7)

# Move to (0.223543, -0.361526, 0.301748)
prism = prism.translate((0.223543, -0.361526, 0.301748))

# Step 5: Combine the main body and the prism
result = main_body.union(prism)

# Export as STL
result.val().exportStl("CoT_RS.stl")