import cadquery as cq

# Parameters
hex_side_length = 1.47802
hex_sides = 6
hex_height = 0.5
cyl_diameter = 1.2
cyl_height = 0.25

# Step 1: Create a regular hexagon sketch
# CadQuery's polygon() takes the radius of the circumscribed circle, not side length
# For a regular polygon, side_length = 2 * r * sin(pi/n)
# So, r = side_length / (2 * sin(pi/n))
import math
hex_radius = hex_side_length / (2 * math.sin(math.pi / hex_sides))

hexagon = (
    cq.Workplane("XY")
    .polygon(hex_sides, 2 * hex_radius)
)

# Step 2: Extrude the hexagon to a solid base
hex_base = hexagon.extrude(hex_height)

# Step 3: Create the cylinder to sit on top of the hexagon
cylinder = (
    cq.Workplane("XY")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# Step 4: Move the cylinder on top of the hexagon, aligned concentrically
# The top face of the hexagon is at z = hex_height
cylinder_on_hex = cylinder.translate((0, 0, hex_height))

# Combine the two solids
result = hex_base.union(cylinder_on_hex)

# Export the result
result.val().exportStl("Const.stl")