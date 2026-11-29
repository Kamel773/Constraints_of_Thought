import cadquery as cq
import math
# Step 1: Create a regular octagon with each side measuring 1.00328 units
n_sides = 8
side_length = 1.00328
# Calculate the circumradius R for a regular n-gon from side length
R = side_length / (2 * math.sin(math.pi / n_sides))
octagon_pts = [
    (
        R * math.cos(2 * math.pi * i / n_sides),
        R * math.sin(2 * math.pi * i / n_sides)
    ) for i in range(n_sides)
]
wp = cq.Workplane("XY").polyline(octagon_pts).close()
# Step 2: Extrude to height 0.271665 units
solid = wp.extrude(0.271665)
# Step 3: Rotate 22.4 deg around Z, then -90 deg around X
solid = solid.rotate((0, 0, 0), (0, 0, 1), 22.4)
solid = solid.rotate((0, 0, 0), (1, 0, 0), -90)
# Step 4: Translate to (-0.176576, 0, 0.286546)
solid = solid.translate((-0.176576, 0, 0.286546))
solid.val().exportStl("MCTS_with_CoT.stl")