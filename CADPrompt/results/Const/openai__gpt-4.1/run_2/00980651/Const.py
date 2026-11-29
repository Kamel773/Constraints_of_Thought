import cadquery as cq
import math

# Parameters
polygon_sides = 6
side_length = 1.47802
extrude_height = 0.5
cylinder_diameter = 1.2
cylinder_height = 0.25

# Calculate the circumscribed radius of the hexagon
hex_radius = side_length / (2 * math.sin(math.pi / polygon_sides))

# Step 1: Create the hexagon base
hexagon = (
    cq.Workplane("XY")
    .polygon(polygon_sides, 2 * hex_radius)
)

# Step 2: Extrude the hexagon to form a prism
hex_prism = hexagon.extrude(extrude_height)

# Step 3: Create the cylinder
# The cylinder should be placed on top of the hexagon, so its base is at z = extrude_height
cylinder = (
    cq.Workplane("XY")
    .workplane(offset=extrude_height)
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
)

# Step 4: Combine the solids
result = hex_prism.union(cylinder)

# Export as STL
result.val().exportStl("Const.stl")