import cadquery as cq
import math

# Parameters
hex_sides = 6
hex_side_length = 1.47802
hex_height = 0.5
cyl_diameter = 1.2
cyl_height = 0.25

# Calculate radius of circumscribed circle for the hexagon
# For a regular hexagon, R = side_length / (2 * sin(pi / 6)) = side_length / 1
hex_radius = hex_side_length / (2 * math.sin(math.pi / hex_sides))

# Step 1: Create hexagon base
hex_base = (
    cq.Workplane("XY")
    .polygon(hex_sides, 2 * hex_radius)
)

# Step 2: Extrude hexagon to a prism
hex_prism = hex_base.extrude(hex_height)

# Step 3: Create cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# Step 4: Place cylinder on top of hexagonal prism (centered)
# Move cylinder up so its bottom touches the top of the hex prism
cylinder_on_hex = cylinder.translate((0, 0, hex_height))

# Combine the solids
result = hex_prism.union(cylinder_on_hex)

# Export as STL
result.val().exportStl("Const.stl")