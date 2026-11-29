import cadquery as cq

# Rhombus parameters
length = 0.375  # distance between opposite vertices (major axis)
width = 0.11438  # distance between other pair of opposite vertices (minor axis)
height = 0.75  # extrusion height

# Calculate rhombus vertices centered at origin
l2 = length / 2
w2 = width / 2
vertices = [
    (0, l2),      # Top vertex
    (w2, 0),      # Right vertex
    (0, -l2),     # Bottom vertex
    (-w2, 0)      # Left vertex
]

result = (
    cq.Workplane("XY")
    .polyline(vertices + [vertices[0]])
    .close()
    .extrude(height)
)

result.val().exportStl("MCTS_with_CoT.stl")