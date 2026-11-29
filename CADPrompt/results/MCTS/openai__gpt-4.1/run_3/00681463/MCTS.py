import cadquery as cq

# Dimensions
total_length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.077855

# Step 1 & 2: Sketch rectangle and extrude to create the block
block = (
    cq.Workplane("XY")
    .rect(total_length, width, centered=True)
    .extrude(height)
)

# Step 3: Fillet the two longer vertical edges (along height at the long sides)
# These are the edges running along the height at x = +/-(length/2), y = 0
# We'll select vertical edges whose length equals the block height and which are farthest from the center in X

def is_long_vertical_edge(edge):
    v = list(edge.Vertices())
    # Both vertices must have the same x and y (since it's a vertical edge), only z differs
    p1 = v[0].toTuple()
    p2 = v[1].toTuple()
    # x should be either +/-(length/2), y should be close to 0 (since width is very small)
    x_close = abs(abs(p1[0]) - total_length/2) < 1e-5 and abs(abs(p2[0]) - total_length/2) < 1e-5
    y_close = abs(p1[1]) < 1e-5 and abs(p2[1]) < 1e-5
    z_diff = abs(p1[2] - p2[2])
    # Edge should span the full height
    z_close = abs(z_diff - height) < 1e-5
    return x_close and y_close and z_close

# Correct usage: Use .edges() with no arguments, filter, then pass the list to .fillet()
long_edges = [e for e in block.edges().vals() if is_long_vertical_edge(e)]

result = block.fillet(fillet_radius, long_edges)

# Export STL
result.val().exportStl("MCTS.stl")