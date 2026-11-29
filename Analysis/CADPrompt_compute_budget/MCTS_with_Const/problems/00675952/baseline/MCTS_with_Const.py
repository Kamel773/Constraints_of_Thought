import cadquery as cq

# Dimensions
base_length = 1.49593
# Base (bottom) edge length

top_length = 0.910569
# Top (shorter) edge length

height = 0.382114
# Vertical distance between base and top

x_shift = 0.026423
# Shift along x-axis

width = 0.589754
# Extrusion width (prism thickness along Y)

# Calculate the X coordinates for the base and top, centering the shape before shifting
# We want the center of the trapezoid at (0,0) before x_shift
base_x1 = -base_length/2
base_x2 = base_length/2
base_y = -height/2

top_x1 = -top_length/2
top_x2 = top_length/2
top_y = height/2

# Apply x_shift to all X coordinates
base_x1 += x_shift
base_x2 += x_shift
top_x1 += x_shift
top_x2 += x_shift

# Define the 4 points of the trapezoidal profile, starting from base left, base right, top right, top left
pts = [
    (base_x1, base_y),
    (base_x2, base_y),
    (top_x2, top_y),
    (top_x1, top_y)
]

# Create the trapezoidal face and extrude
result = (
    cq.Workplane("XY")
    .polyline(pts).close()
    .extrude(width)
)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")