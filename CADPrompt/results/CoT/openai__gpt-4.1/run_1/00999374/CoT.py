import cadquery as cq
import math

# Step 1: Define the irregular rhombus points
rhombus_points = [
    (-0.215997, -0.071707),
    (0.283196/2 - 0.086266, -0.571139/2 + 0.128415),
    (0.283196/2 + 0.154673, 0.571139/2 - 0.103869),
    (0.283196/3 - 0.094331, 0.571139 - 0.45031)
]

# Step 2: Create the 2D sketch and extrude to form the main body
main_body = (
    cq.Workplane("XY")
    .polyline(rhombus_points)
    .close()
    .extrude(0.493701)
)

# Step 3: Create the rectangular prism (the 'handle' or arm)
prism_length = 0.78659
prism_width = 0.1323
prism_height = 0.203642

prism = (
    cq.Workplane("XY")
    .box(prism_width, prism_length, prism_height)
)

# Step 4: Rotate the prism by -41.7 degrees around Z
prism = prism.rotate((0,0,0), (0,0,1), -41.7)

# Step 5: Translate the prism to the target position
prism = prism.translate((0.223543, -0.361526, 0.301748))

# Step 6: Combine both shapes
assembly = main_body.union(prism)

# Export as STL
assembly.val().exportStl("CoT.stl")
