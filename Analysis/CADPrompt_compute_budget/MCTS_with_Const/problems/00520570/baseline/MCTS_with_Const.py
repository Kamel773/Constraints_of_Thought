import cadquery as cq
# Dimensions in meters
top_width = 1.04978
base_width = 0.767871
height = 0.576632
length = 0.012814
# Y-coordinates for top and base edges (centered vertically)
y_top = height / 2.0
y_base = -height / 2.0
# X-coordinates for top and base edges (centered horizontally)
x_top_left = -top_width / 2.0
x_top_right = top_width / 2.0
x_base_left = -base_width / 2.0
x_base_right = base_width / 2.0
# 2D trapezoid profile points (start at top left, go clockwise)
points = [
    (x_top_left, y_top),
    (x_top_right, y_top),
    (x_base_right, y_base),
    (x_base_left, y_base)
]
# Create the 2D trapezoid profile and extrude along the Z axis
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(length, both=True)
)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")