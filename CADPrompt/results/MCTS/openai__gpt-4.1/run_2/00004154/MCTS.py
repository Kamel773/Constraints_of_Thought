import cadquery as cq

# Create the box with specified dimensions
length = 0.70588
width = 0.40809
height = 0.22059
box = cq.Workplane("XY").box(length, width, height)

# Function to identify vertical edges: those with tangent vector parallel to Z
def is_vertical_edge(edge):
    v = edge.tangentAt(0.5)
    return abs(v.x) < 1e-6 and abs(v.y) < 1e-6 and abs(abs(v.z) - 1.0) < 1e-6

# Select vertical edges for filleting
vertical_edges = [e for e in box.edges().vals() if is_vertical_edge(e)]

# Apply fillet to the vertical edges (using each() to select them)
box = box.edges().filter(is_vertical_edge).fillet(0.08)

# Translate the box so that its base is centered at the origin
box = box.translate((0, 0, height / 2))

# Export as STL
box.val().exportStl("MCTS.stl")