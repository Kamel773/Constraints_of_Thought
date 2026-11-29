import cadquery as cq
import math

# Parameters
num_sides = 8
side_length = 1.00328
extrude_height = 0.271665
rot_z_deg = 22.4
rot_x_deg = -90
translate_vec = (-0.176576, 0, 0.286546)

# Correct: For a regular octagon, the distance across flats (top_face_dims) is side_length / math.sin(math.pi / num_sides)
# But to ensure each SIDE is exactly side_length, build the polygon vertices manually.
def regular_polygon_vertices(n, s):
    # Calculate the radius to each vertex: R = s / (2*sin(pi/n))
    R = s / (2 * math.sin(math.pi / n))
    verts = []
    for i in range(n):
        angle = 2 * math.pi * i / n
        x = R * math.cos(angle)
        y = R * math.sin(angle)
        verts.append((x, y))
    return verts

# Create the octagon profile with exact side length
verts = regular_polygon_vertices(num_sides, side_length)
wp = cq.Workplane("XY").polyline(verts).close()
solid = wp.extrude(extrude_height)

# Rotate: Z (22.4 deg), then X (-90 deg)
solid = solid.rotate((0,0,0), (0,0,1), rot_z_deg)
solid = solid.rotate((0,0,0), (1,0,0), rot_x_deg)

# Translate
result = solid.translate(translate_vec)

result.val().exportStl("MCTS_with_Const.stl")
