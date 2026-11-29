import cadquery as cq

# Dimensions
length = 0.058594  # X (short edge)
width = 0.75      # Y (long edge)
height = 0.216797 # Z
fillet_radius = height - 0.1875

# Start a 2D rectangle (centered)
rect = cq.Workplane("XY").rect(length, width)

# Get the vertices on one long (Y) edge (let's use the top edge, Y = +width/2)
# We'll fillet the two corners on this edge
# First, extrude a tiny bit to access corner vertices
# But instead, we can select by coordinates:

def on_upper_long_edge(v):
    p = v.toTuple()
    return abs(p[1] - width/2) < 1e-6

# Fillet the two corners on the upper long edge
rect = rect.vertices(on_upper_long_edge).fillet(fillet_radius)

# Extrude to the required height
obj = rect.extrude(height)

# Export STL
obj.val().exportStl("ToT.stl")