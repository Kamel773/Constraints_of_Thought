import cadquery as cq
import math

# Parameters
side_length = 1.00328
num_sides = 8
extrude_height = 0.271665
rotate_z_deg = 22.4
rotate_x_deg = -90
translate_vec = (-0.176576, 0, 0.286546)

# Calculate apothem and circumradius
# Apothem (distance from center to side): a = s / (2 * tan(pi/n))
# Circumradius (distance from center to vertex): R = s / (2*sin(pi/n))
circumradius = side_length / (2 * math.sin(math.pi / num_sides))

# Generate the vertices of the octagon, centered at (0,0)
verts = []
for i in range(num_sides):
    angle = 2 * math.pi * i / num_sides
    x = circumradius * math.cos(angle)
    y = circumradius * math.sin(angle)
    verts.append((x, y))

# Build the octagon wire
wp = cq.Workplane("XY")
wp = wp.polyline(verts + [verts[0]]).close()

# Extrude
solid = wp.extrude(extrude_height)

# Assign to result for further transforms
result = solid

# Apply rotations: Z first, then X
result = result.rotate((0,0,0), (0,0,1), rotate_z_deg)
result = result.rotate((0,0,0), (1,0,0), rotate_x_deg)

# Translate
result = result.translate(translate_vec)

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
