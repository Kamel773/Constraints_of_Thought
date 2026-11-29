import cadquery as cq

# Parameters
diag1 = 0.375      # Length of the rhombus (major diagonal)
diag2 = 0.11438    # Width of the rhombus (minor diagonal)
height = 0.75      # Extrusion height

# Compute the 4 vertices of the rhombus centered at the origin on the XY plane
p1 = ( diag1/2,      0)
p2 = (     0,   diag2/2)
p3 = (-diag1/2,      0)
p4 = (     0, -diag2/2)
points = [p1, p2, p3, p4]

# Sketch rhombus, extrude upward
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(height)
)

# Ensure base is flush with XY plane (extrude is upwards by default in CadQuery)
# Center is already at origin because sketch is centered

# Export as STL
result.val().exportStl("MCTS.stl")