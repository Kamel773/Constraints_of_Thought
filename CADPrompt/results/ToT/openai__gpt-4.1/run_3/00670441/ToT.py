import cadquery as cq
import math

# Parameters
octagon_side = 1.00328
extrude_height = 0.271665
z_rotation_deg = 22.4
x_rotation_deg = -90
translate_x = -0.176576
translate_y = 0
translate_z = 0.286546

# Calculate octagon radius (distance from center to a vertex)
n_sides = 8
angle = math.pi / n_sides
radius = octagon_side / (2 * math.sin(math.pi / n_sides))

# Create regular octagon, extrude it
result = (
    cq.Workplane("XY")
    .polygon(n_sides, 2*radius)
    .extrude(extrude_height)
    .rotate((0,0,0), (0,0,1), z_rotation_deg)
    .rotate((0,0,0), (1,0,0), x_rotation_deg)
    .translate((translate_x, translate_y, translate_z))
)

# Export as STL
result.val().exportStl("ToT.stl")