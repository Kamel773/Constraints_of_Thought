import cadquery as cq

# Dimensions
y_height = 0.382114           # Height of trapezoid (along y)
x_base = 1.49593              # Length of bottom (base) (along x)
x_top = 0.910569              # Length of top (along x)
prism_width = 0.589754        # Extrusion width (along z)
x_shift = 0.026423            # Center shift along x

# Calculate the y-positions (centered on y=0)
y_bot = -y_height / 2

y_top_pos = y_height / 2

# X positions for bottom and top vertices (centered on x=0)
x_bot_left = -x_base / 2
x_bot_right = x_base / 2
x_top_left = -x_top / 2
x_top_right = x_top / 2

# Vertices of the trapezoid (clockwise, starting from bottom left)
points = [
    (x_bot_left, y_bot),    # Bottom left
    (x_bot_right, y_bot),   # Bottom right
    (x_top_right, y_top_pos),   # Top right
    (x_top_left, y_top_pos)     # Top left
]

# Shift all points along x by x_shift
points_shifted = [ (x + x_shift, y) for (x, y) in points ]

# Create the 2D trapezoidal face and extrude
result = (
    cq.Workplane("XY")
      .polyline(points_shifted)
      .close()
      .extrude(prism_width)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
