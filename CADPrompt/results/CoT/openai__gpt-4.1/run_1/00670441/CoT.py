import cadquery as cq
import math

# Parameters
side = 1.00328
height = 0.271665
num_sides = 8
rotation_z = 22.4  # degrees
rotation_x = -90  # degrees
translate_vec = (-0.176576, 0, 0.286546)

# Calculate radius of circumscribed circle for regular octagon
theta = math.pi / num_sides
radius = side / (2 * math.sin(math.pi / num_sides))

# Create the octagon in the XY plane, centered at origin
result = (
    cq.Workplane("XY")
    .polygon(num_sides, 2 * radius)  # diameter = 2*radius
    .extrude(height)
    .rotate((0, 0, 0), (0, 0, 1), rotation_z)  # Rotate around Z by 22.4 deg
    .rotate((0, 0, 0), (1, 0, 0), rotation_x)  # Rotate around X by -90 deg
    .translate(translate_vec)
)

# Export to STL
result.val().exportStl("CoT.stl")