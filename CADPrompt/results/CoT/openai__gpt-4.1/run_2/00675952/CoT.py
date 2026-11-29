import cadquery as cq

# Trapezoid dimensions
base_length = 1.49593
top_length = 0.910569
height = 0.382114
x_shift = 0.026423
extrude_width = 0.589754

# Calculate x coordinates for base and top, centering the shape
x_base_left = -base_length / 2
x_base_right = base_length / 2
x_top_left = -top_length / 2
x_top_right = top_length / 2
y_base = -height / 2
y_top = height / 2

# Define the four vertices of the trapezoid (starting from bottom left, CCW)
pts = [
    (x_base_left, y_base),
    (x_base_right, y_base),
    (x_top_right, y_top),
    (x_top_left, y_top)
]

# Shift all points along x-axis by x_shift
pts_shifted = [(x + x_shift, y) for (x, y) in pts]

# Create the 2D trapezoid and extrude
result = (
    cq.Workplane("XY")
    .polyline(pts_shifted)
    .close()
    .extrude(extrude_width)
)

# Export as STL
result.val().exportStl("CoT.stl")