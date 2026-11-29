import cadquery as cq

# Step 1: Define dimensions
base_length = 0.3
top_length = 0.225
trapezium_height = 0.1875
extrusion_length = 0.75

# Step 2 & 3: Calculate vertex positions for a centered, oriented isosceles trapezium
# The centroid must be at (0, 0), base parallel to X at bottom
y_base = -trapezium_height / 2
y_top = trapezium_height / 2
x_base_left = -base_length / 2
x_base_right = base_length / 2
x_top_left = -top_length / 2
x_top_right = top_length / 2

# Vertices: bottom left, bottom right, top right, top left (CCW)
trapezium_pts = [
    (x_base_left, y_base),
    (x_base_right, y_base),
    (x_top_right, y_top),
    (x_top_left, y_top)
]

# Step 4: Sketch and extrude
result = (
    cq.Workplane("XY")
    .polyline(trapezium_pts)
    .close()
    .extrude(extrusion_length)
)

# Export to STL
result.val().exportStl("Const.stl")