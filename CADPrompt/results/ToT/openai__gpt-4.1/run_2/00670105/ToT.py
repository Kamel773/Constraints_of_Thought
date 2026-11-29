import cadquery as cq

# Parameters
total_width = 0.477273  # width of bottom rectangle
rect_height = 0.2727275
tri_base = 0.204545
extrude_depth = 0.75

# Calculate x-coordinates
x_left = -total_width / 2
x_right = total_width / 2
x_tri_left = -tri_base / 2
x_tri_right = tri_base / 2
y_bottom = 0
y_rect_top = rect_height

# Pentagon points (counter-clockwise, starting from bottom left)
pts = [
    (x_left, y_bottom),              # Bottom left
    (x_right, y_bottom),             # Bottom right
    (x_right, y_rect_top),           # Top right of rectangle
    (x_tri_right, y_rect_top),       # Right of triangle base
    (0, y_rect_top + (tri_base / 2)),# Top of pentagon (triangle apex)
    (x_tri_left, y_rect_top),        # Left of triangle base
    (x_left, y_rect_top),            # Top left of rectangle
]

# Build the pentagon wire (make sure to close shape)
pentagon = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_depth)
)

# Export as STL
pentagon.val().exportStl("ToT.stl")