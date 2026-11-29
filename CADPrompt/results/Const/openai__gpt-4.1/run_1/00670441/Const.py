import cadquery as cq
import math

# Step 1: Define the regular octagon profile
side_length = 1.00328
n_sides = 8
# Calculate the radius of the circumscribed circle for a regular polygon given side length
radius = side_length / (2 * math.sin(math.pi / n_sides))

octagon_profile = (
    cq.Workplane("XY")
    .polygon(n_sides, 2 * radius)
)

# Step 2: Extrude the octagonal profile to the specified height
height = 0.271665
octagon_solid = octagon_profile.extrude(height)

# Step 3: Rotate by 22.4 degrees around Z
solid_rot1 = octagon_solid.rotate((0, 0, 0), (0, 0, 1), 22.4)

# Step 4: Rotate by -90 degrees around X
solid_rot2 = solid_rot1.rotate((0, 0, 0), (1, 0, 0), -90)

# Step 5: Translate to (-0.176576, 0, 0.286546)
final_solid = solid_rot2.translate((-0.176576, 0, 0.286546))

# Export as STL
final_solid.val().exportStl("Const.stl")