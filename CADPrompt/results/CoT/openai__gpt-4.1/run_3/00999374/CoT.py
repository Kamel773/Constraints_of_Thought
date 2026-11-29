import cadquery as cq
import math

# Step 1: Define rhombus points (irregular)
rhombus_pts = [
    (-0.215997, -0.071707),
    (0.283196/2 - 0.086266, -0.571139/2 + 0.128415),
    (0.283196/2 + 0.154673, 0.571139/2 - 0.103869),
    (0.283196/3 - 0.094331, 0.571139 - 0.45031)
]

# Step 2: Create the sketch and extrude
main_body = (
    cq.Workplane("XY")
    .polyline(rhombus_pts)
    .close()
    .extrude(0.493701)
)

# Step 3: Create the rectangular prism (prism for the 'arm')
prism_length = 0.78659
prism_width = 0.1323
prism_height = 0.203642

prism = (
    cq.Workplane("XY")
    .box(prism_width, prism_length, prism_height)
)

# Step 4: Rotate the prism -41.7 deg around Z-axis
prism = prism.rotate((0,0,0), (0,0,1), -41.7)

# Step 5: Translate the prism to the given position
prism = prism.translate((0.223543, -0.361526, 0.301748))

# Step 6: Combine (union) the prism with the main body
excavator = main_body.union(prism)

# Step 7: Export as STL
excavator.val().exportStl("CoT.stl")
