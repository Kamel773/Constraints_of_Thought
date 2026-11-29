import cadquery as cq

# Parameters
diag1 = 0.375      # Length (major diagonal)
diag2 = 0.11438    # Width (minor diagonal)
height = 0.75      # Extrude height

# Compute rhombus vertices (centered at origin)
# Diagonals cross at origin, aligned along X and Y axes
v1 = ( diag1/2,     0, 0)
v2 = (    0,    diag2/2, 0)
v3 = (-diag1/2,     0, 0)
v4 = (    0,   -diag2/2, 0)
vertices = [v1, v2, v3, v4]

# Create rhombus sketch on XY plane
result = (
    cq.Workplane("XY")
      .polyline([v1[:2], v2[:2], v3[:2], v4[:2], v1[:2]])
      .close()
      .extrude(height)
)

# Since the sketch is on XY and extruded upward, base is flush on XY; center is at origin by construction
# Export to STL
result.val().exportStl("MCTS.stl")