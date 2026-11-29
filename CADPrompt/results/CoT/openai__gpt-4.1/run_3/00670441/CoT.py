import cadquery as cq
import math

# Step 1: Calculate the radius of the circumscribed circle for a regular octagon
side_length = 1.00328
n_sides = 8
angle = math.pi / n_sides
radius = side_length / (2 * math.sin(math.pi / n_sides))

# Step 2: Create a regular octagon polygon
octagon = (
    cq.Workplane("XY")
    .polygon(n_sides, 2 * radius)
    .extrude(0.271665)
)

# Step 3: Apply rotations
# Rotate 22.4 degrees around Z, then -90 degrees around X
rotated = octagon.rotate((0,0,0), (0,0,1), 22.4)
rotated = rotated.rotate((0,0,0), (1,0,0), -90)

# Step 4: Translate to the given position
final = rotated.translate((-0.176576, 0, 0.286546))

# Step 5: Export as STL
final.val().exportStl("CoT.stl")
