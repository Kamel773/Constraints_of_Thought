import cadquery as cq

# Tag parameters
length = 1.08869      # X direction
width = 0.870954      # Y direction
height = 0.108869     # Z direction
fillet_radius = 0.217746
hole_diameter = 0.195965
hole_radius = hole_diameter / 2
hole_offset_from_left = 0.228625

# Base rectangle, centered on the origin
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Apply fillet to the top left and top right vertical edges
# We'll select edges at X = +/-length/2, Y = width/2 (top face), vertical edges (parallel to Z)
def top_corner_vertical_edges(edge):
    verts = [v.toTuple() for v in edge.Vertices()]
    # Look for vertical edges that connect the top face (max Z)
    z_vals = [z for (_, _, z) in verts]
    x_vals = [x for (x, _, _) in verts]
    y_vals = [y for (_, y, _) in verts]
    # Edge must go from z=0 to z=height
    if (abs(min(z_vals) - 0) < 1e-5 and abs(max(z_vals) - height) < 1e-5):
        # And both vertices at y = width/2 (top face)
        if all(abs(y - width/2) < 1e-5 for y in y_vals):
            # And one at leftmost, one at rightmost
            if (abs(x_vals[0] + length/2) < 1e-5 or abs(x_vals[0] - length/2) < 1e-5) and \
               (abs(x_vals[1] + length/2) < 1e-5 or abs(x_vals[1] - length/2) < 1e-5):
                return True
    return False

# Apply fillet to the detected edges
result = result.edges().filter(top_corner_vertical_edges).fillet(fillet_radius)

# Now, cut the circular hole near the top edge
hole_center_x = -length/2 + hole_offset_from_left

result = (
    result.faces('>Z')  # top face is +Z after extrusion
    .workplane(centerOption="CenterOfMass")
    .center(hole_center_x, 0)
    .hole(hole_diameter)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")