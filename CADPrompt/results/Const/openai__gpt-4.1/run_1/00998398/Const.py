import cadquery as cq
from math import hypot

# Parameters
extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088  # Not directly used, but included for completeness
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349

# Calculate key x positions for the pentagon vertices
# Vertex order: top, middle_left, bottom_left, bottom_right, middle_right

top = (0, top_height)
middle_left = (-mid_length/2 + mid_shift, 0)
bottom_left = (-bottom_length/2 + bottom_shift, -bottom_height)
bottom_right = (bottom_length/2 + bottom_shift, -bottom_height)
middle_right = (mid_length/2 + mid_shift, 0)

vertices = [top, middle_left, bottom_left, bottom_right, middle_right]

# Optional: Check that the bottom edge is the shortest
def edge_length(p1, p2):
    return hypot(p2[0] - p1[0], p2[1] - p1[1])

bottom_edge = edge_length(bottom_left, bottom_right)
other_edges = [
    edge_length(vertices[i], vertices[(i+1)%5])
    for i in range(5) if not (i==2)
]
assert all(bottom_edge < l for l in other_edges), "Bottom edge is not the shortest!"

# Correct pentagon face creation: use .polyline(), .close(), THEN .extrude().
pent_wire = cq.Workplane("XY").polyline(vertices).close()
pent_face = pent_wire  # No need to call consolidateWires or faces().val()

# Extrude the face
result = pent_face.extrude(extrude_length)

# Export
result.val().exportStl("Const.stl")