import cadquery as cq
import math

# Step 1: Draw a regular hexagon as the base shape with side length 1.50001
hex_side = 1.50001
hex_sides = 6
hex_radius = hex_side / (2 * math.sin(math.pi / hex_sides))

# Create the hexagon at the origin
hexagon = (
    cq.Workplane("XY")
    .polygon(hex_sides, 2 * hex_radius)
)

# Step 2: Extrude the hexagon to height 0.409382
hex_height = 0.409382
hex_base = hexagon.extrude(hex_height)

# Step 3: Draw a square with side length 0.867904, centered at the origin
square_side = 0.867904
square_sides = 4
square_radius = square_side / (2 * math.sin(math.pi / square_sides))

# Step 4: Rotate square by 45 degrees
square_rot_angle = 45
# Move to the top face of the hexagon
square_profile = (
    hex_base.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .polygon(square_sides, 2 * square_radius)
    .rotate((0, 0, 0), (0, 0, 1), square_rot_angle)
)

# Step 5: Extrude the rotated square upward by 0.272921 units
square_height = 0.272921
square_extrude = square_profile.extrude(square_height)

# Combine the two solids
result = hex_base.union(square_extrude)

# Export as STL
result.val().exportStl("Const.stl")