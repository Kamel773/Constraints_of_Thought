import cadquery as cq

# Dimensions
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.077855

# Step 1: Create a 2D rectangle sketch
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Select vertical edges along the length (the longer edges) for filleting
# For a box extruded from XY, vertical edges are parallel to Z, and those along the length have their X coordinate at +/-length/2
# We select vertical edges whose X coordinate is close to +/-length/2
def is_long_edge(edge):
    verts = edge.Vertexes()  # Correct: CadQuery OCC objects use Vertexes, not Vertices
    pts = [verts[0].toTuple(), verts[1].toTuple()]
    xs = [pt[0] for pt in pts]
    ys = [pt[1] for pt in pts]
    zs = [pt[2] for pt in pts]
    # Check if edge is vertical (Z changes, X and Y are constant)
    if abs(xs[0] - xs[1]) < 1e-6 and abs(ys[0] - ys[1]) < 1e-6 and abs(zs[0] - zs[1]) > 1e-6:
        # Check if X is near +length/2 or -length/2
        if abs(xs[0] - length/2) < 1e-6 or abs(xs[0] + length/2) < 1e-6:
            return True
    return False

# Instead of passing a function directly to .edges(), use the .filter() method after .edges() to supply the custom function
result = result.edges().filter(is_long_edge).fillet(fillet_radius)

# Export as STL
result.val().exportStl("MCTS.stl")