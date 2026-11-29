import cadquery as cq
import math

# Parameters
d1 = 0.375     # Length of rhombus (diagonal 1)
d2 = 0.11438   # Width of rhombus (diagonal 2)
height = 0.75  # Extrusion height

# Calculate the four vertices of the rhombus centered at the origin
# Vertices are along the diagonals
a = d1 / 2
b = d2 / 2
points = [
    ( a, 0),      # Right vertex
    (0,  b),      # Top vertex
    (-a, 0),      # Left vertex
    (0, -b)       # Bottom vertex
]

# Create the rhombus as a wire and then a face
result = (
    cq.Workplane('XY')
      .polyline(points + [points[0]])
      .close()
      .extrude(height)
)

# Export as STL
result.val().exportStl("CoT.stl")
