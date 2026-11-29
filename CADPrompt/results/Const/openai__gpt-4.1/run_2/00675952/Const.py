import cadquery as cq

# Parameters
base_length = 1.49593
top_length = 0.910569
height = 0.382114
shift_x = 0.026423
prism_width = 0.589754

# Calculate y positions
y_bottom = -height / 2
y_top = height / 2

# Calculate x positions for base and top (centered at origin first)
x_base_left = -base_length / 2
x_base_right = base_length / 2
x_top_left = -top_length / 2
x_top_right = top_length / 2

# Define the vertices for the trapezoid (in 2D)
vertices = [
    (x_base_left, y_bottom),   # Bottom left
    (x_base_right, y_bottom),  # Bottom right
    (x_top_right, y_top),      # Top right
    (x_top_left, y_top)        # Top left
]

# Shift all vertices along x-axis by shift_x
vertices_shifted = [ (x+shift_x, y) for (x, y) in vertices ]

# Build the 2D face
trapezoid = cq.Workplane("XY").polyline(vertices_shifted).close()

# Extrude symmetrically along Z (prism width)
prism = trapezoid.extrude(prism_width, both=True)

# Export to STL
prism.val().exportStl("Const.stl")