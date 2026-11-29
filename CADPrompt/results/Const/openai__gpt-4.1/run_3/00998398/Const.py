import cadquery as cq
import math

# Step 1: Define all input parameters
extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088  # Not directly used, but kept for completeness
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349

# Step 2: Compute the 2D coordinates of the pentagon vertices
# Vertex order: top, middle left, bottom left, bottom right, middle right
pentagon_vertices = [
    (0, top_height),  # Top vertex
    (-mid_length/2 + mid_shift, 0),  # Middle left
    (-bottom_length/2 + bottom_shift, -bottom_height),  # Bottom left
    (bottom_length/2 + bottom_shift, -bottom_height),  # Bottom right
    (mid_length/2 + mid_shift, 0)  # Middle right
]

# Step 3: Sketch the irregular pentagon in the XY plane
pentagon_wire = (
    cq.Workplane("XY")
    .polyline(pentagon_vertices)
    .close()
)

# Step 4: Verify the bottom edge is the shortest edge
# Edge indices: [0:top, 1:mid_left, 2:bottom_left, 3:bottom_right, 4:mid_right]
def distance(pt1, pt2):
    return math.hypot(pt2[0] - pt1[0], pt2[1] - pt1[1])
edges = [
    (pentagon_vertices[i], pentagon_vertices[(i+1)%5]) for i in range(5)
]
edge_lengths = [distance(a, b) for (a, b) in edges]
bottom_edge_idx = 2  # from bottom left (2) to bottom right (3)
bottom_edge_length = edge_lengths[bottom_edge_idx]
other_edge_lengths = [l for i, l in enumerate(edge_lengths) if i != bottom_edge_idx]
assert all(bottom_edge_length < l for l in other_edge_lengths), "Bottom edge is not the shortest!"

# Step 5: Extrude the pentagon along the Z axis
dir = (0, 0, 1)
result = pentagon_wire.extrude(extrude_length)

# Export the result
result.val().exportStl("Const.stl")