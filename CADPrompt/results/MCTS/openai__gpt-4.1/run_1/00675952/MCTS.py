import cadquery as cq

# Trapezoid parameters
base = 1.49593
top = 0.910569
height = 0.382114
x_shift = 0.026423
prism_width = 0.589754

# Calculate the corner points of the centered trapezoid
# The center of the trapezoid is at (0, 0)
h2 = height / 2
base2 = base / 2
top2 = top / 2

# Points in order: lower left, lower right, upper right, upper left
points = [
    (-base2, -h2),   # lower left
    ( base2, -h2),   # lower right
    ( top2,  h2),    # upper right
    (-top2,  h2)     # upper left
]

# Apply x-axis shift to all points
shifted_points = [ (x + x_shift, y) for (x, y) in points ]

# Build trapezoidal face and extrude
result = (
    cq.Workplane("XY")
      .polyline(shifted_points)
      .close()
      .extrude(prism_width)
)

# Export as STL
result.val().exportStl("MCTS.stl")