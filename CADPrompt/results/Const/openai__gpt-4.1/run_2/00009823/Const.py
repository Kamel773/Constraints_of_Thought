import cadquery as cq

# Step 1: Define the cross-sectional profile as a regular hexagon.
# Each side is 1.5 units, 6 sides.
num_sides = 6
side_length = 1.5

# Calculate the radius of the circumscribed circle for the polygon
# For a regular polygon, radius = side_length / (2 * sin(pi / n))
import math
circum_radius = side_length / (2 * math.sin(math.pi / num_sides))

# Step 2: Place the hexagon centered at the origin
hex_profile = (
    cq.Workplane("XY")
    .polygon(num_sides, 2 * circum_radius)
)

# Step 3: Extrude the hexagonal profile to the specified height
extrusion_height = 0.016238
hex_prism = hex_profile.extrude(extrusion_height)

# Save the result as STL
hex_prism.val().exportStl("Const.stl")