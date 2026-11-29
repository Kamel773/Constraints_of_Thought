import cadquery as cq
import math

# Parameters
num_sides = 8
side_length = 1.00328
extrude_height = 0.271665
rotate_z_deg = 22.4
rotate_x_deg = -90
translate_vec = (-0.176576, 0, 0.286546)

# Calculate the radius of the circumscribed circle for a regular octagon
theta = math.pi / num_sides  # central angle
radius = side_length / (2 * math.sin(math.pi / num_sides))

# 1. Sketch regular octagon on the XY plane
result = (
    cq.Workplane("XY")
    .polygon(num_sides, 2 * radius)
    # 2. Extrude to given height
    .extrude(extrude_height)
    # 3. Rotate: First Z, then X
    .rotate((0,0,0), (0,0,1), rotate_z_deg)
    .rotate((0,0,0), (1,0,0), rotate_x_deg)
    # 4. Translate to target position
    .translate(translate_vec)
)

# Export as STL
result.val().exportStl("MCTS.stl")