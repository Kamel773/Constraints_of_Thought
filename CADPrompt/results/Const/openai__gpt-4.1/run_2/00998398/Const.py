import cadquery as cq
import math

# Parameters
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088  # Not directly used, but kept for completeness
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349
extrude_length = 0.75

# Vertex coordinates (A, B, C, D, E)
A = (0, top_height)
B = (-mid_length / 2 + mid_shift, 0)
C = (-bottom_length / 2 + bottom_shift, -bottom_height)
D = (bottom_length / 2 + bottom_shift, -bottom_height)
E = (mid_length / 2 + mid_shift, 0)

# For validation: ensure C-D is the shortest edge

def dist(p1, p2):
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])

edges = [
    (A, B),
    (B, C),
    (C, D),
    (D, E),
    (E, A)
]
edge_lengths = [dist(*pair) for pair in edges]

# C-D is edge 2
shortest = min(edge_lengths)
assert edge_lengths[2] == shortest, "C-D edge is not the shortest!"

# Sketch the pentagon
pent_points = [A, B, C, D, E]

result = (
    cq.Workplane("XY")
      .polyline(pent_points + [A]) # Close the polygon
      .close()
      .extrude(extrude_length)
)

# Export STL
result.val().exportStl("Const.stl")