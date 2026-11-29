import cadquery as cq

# Parameters
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.077855

# 1. Sketch rectangle on XY plane
rect = cq.Workplane("XY").rect(length, width)

# 2. Extrude to height
solid = rect.extrude(height)

# 3. Fillet the two lengthwise edges
# These are the four vertical edges, but only those along the length (X axis)
# We select them by their direction: those parallel to the Z axis, whose X coordinates are at +/- length/2
# Because the rectangle is centered at (0,0), X = +/-length/2
def is_length_edge(edge):
    # Get the bounding box of the edge
    bb = edge.BoundingBox()
    # Check if X is at +/-length/2 (allow small tolerance) and if the edge is parallel to Z (deltaZ equal to height)
    tol = 1e-6
    x_center = (bb.xmax + bb.xmin) / 2.0
    z_length = abs(bb.zmax - bb.zmin)
    return (abs(abs(x_center) - length/2) < tol) and (abs(z_length - height) < tol)

# Fix: Use .edges(...).fillet(), not .edges(list_of_edges)
solid = solid.edges(is_length_edge).fillet(fillet_radius)

# Export to STL
solid.val().exportStl("MCTS.stl")