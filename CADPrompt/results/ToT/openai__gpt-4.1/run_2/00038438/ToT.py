import cadquery as cq

# Dimensions
length = 0.375      # Length of long diagonal
width = 0.11438     # Length of short diagonal
height = 0.75       # Extrusion height

# Calculate half-diagonals
L2 = length / 2
W2 = width / 2

# Vertices for rhombus centered at origin
points = [
    (0,  L2),
    (W2, 0),
    (0, -L2),
    (-W2, 0)
]

# Create the 2D rhombus and extrude
result = (
    cq.Workplane("XY")
      .polyline(points)
      .close()
      .extrude(height)
)

# Export as STL
result.val().exportStl("ToT.stl")