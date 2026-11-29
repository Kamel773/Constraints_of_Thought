import cadquery as cq
import math

# Parameters
cyl_diam = 1.5
cyl_height = 0.375
center_hole_diam = 0.1875
small_hole_diam = 0.1125
small_hole_offset = 0.24375
num_small_holes = 3

# Create base cylinder
result = cq.Workplane("XY").circle(cyl_diam / 2).extrude(cyl_height)

# Cut central hole (removed invalid centerOption argument)
result = result.faces("<Z").workplane().hole(center_hole_diam)

# Compute positions for 3 holes in equilateral triangle
angles_deg = [0, 120, 240]
small_hole_positions = [
    (
        small_hole_offset * math.cos(math.radians(angle)),
        small_hole_offset * math.sin(math.radians(angle))
    )
    for angle in angles_deg
]

# Cut three small holes
for (x, y) in small_hole_positions:
    result = result.faces("<Z").workplane().transformed(offset=(x, y, 0)).hole(small_hole_diam)

# Export to STL
result.val().exportStl("MCTS.stl")