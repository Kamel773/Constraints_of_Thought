import cadquery as cq

# Trapezoid parameters
base_length = 1.49593  # bottom length
top_length = 0.910569  # top length
height = 0.382114
x_shift = 0.026423
extrude_width = 0.589754

# Calculate half-widths
base_half = base_length / 2
top_half = top_length / 2

# Define the points of the trapezoid (centered, before shift)
# Start from bottom left, go CCW
top_y = height / 2
bottom_y = -height / 2
pts = [
    (-base_half, bottom_y),
    (base_half, bottom_y),
    (top_half, top_y),
    (-top_half, top_y)
]

# Apply x-axis shift to all points
pts_shifted = [ (x + x_shift, y) for (x, y) in pts ]

# Build the trapezoidal face and extrude
result = (
    cq.Workplane("XY")
      .polyline(pts_shifted)
      .close()
      .extrude(extrude_width)
)

# Export as STL
result.val().exportStl("CoT.stl")