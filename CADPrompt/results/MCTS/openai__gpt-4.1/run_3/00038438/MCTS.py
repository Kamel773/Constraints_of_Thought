import cadquery as cq

# Parameters
length = 0.375      # Distance between opposite acute vertices
width = 0.11438     # Distance between opposite obtuse vertices
height = 0.75       # Extrusion height

# Calculate half-diagonals
half_length = length / 2
half_width = width / 2

# Rhombus vertices (centered at origin on XY plane)
# The diagonals are perpendicular and intersect at the center
# Acute vertices along X, obtuse vertices along Y
vertices = [
    ( half_length, 0),
    (0, half_width),
    (-half_length, 0),
    (0, -half_width)
]

# Create sketch and extrude
result = (
    cq.Workplane("XY")
      .polyline(vertices + [vertices[0]])  # Close the rhombus
      .close()
      .extrude(height)
)

# The base is already centered at origin due to vertex calculation

# Export as STL
result.val().exportStl("MCTS.stl")