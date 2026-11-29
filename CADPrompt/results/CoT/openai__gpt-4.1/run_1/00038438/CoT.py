import cadquery as cq

# Rhombus parameters
length = 0.375      # major diagonal
width = 0.11438     # minor diagonal
height = 0.75       # extrusion height

# Calculate the four vertices of the rhombus centered at (0, 0)
half_length = length / 2
half_width = width / 2
vertices = [
    (0, half_width),            # Top
    (half_length, 0),           # Right
    (0, -half_width),           # Bottom
    (-half_length, 0)           # Left
]

# Create the rhombus and extrude
result = (
    cq.Workplane("XY")
      .polyline(vertices + [vertices[0]])
      .close()
      .extrude(height)
)

# Export as STL
result.val().exportStl("CoT.stl")