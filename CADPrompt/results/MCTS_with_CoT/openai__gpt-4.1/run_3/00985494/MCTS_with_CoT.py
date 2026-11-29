import cadquery as cq

# Trapezium dimensions
base_length = 0.495408
_top_length = 0.148743
height = 0.233091
extrude_width = 0.744939

# Calculate x positions for vertices (centered on X)
x_base_left = -base_length / 2
x_base_right = base_length / 2
x_top_left = -_top_length / 2
x_top_right = _top_length / 2

y_base = -height / 2
y_top = height / 2

# Define the four points of the trapezium (counter-clockwise)
points = [
    (x_base_left, y_base),   # bottom left
    (x_base_right, y_base),  # bottom right
    (x_top_right, y_top),    # top right
    (x_top_left, y_top)      # top left
]

# Sketch the trapezium centered on XY and extrude along Z
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrude_width, both=True)
)

# Export the solid to STL
result.val().exportStl("MCTS_with_CoT.stl")