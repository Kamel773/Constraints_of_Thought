import cadquery as cq

# Parameters
total_length = 0.75  # X-direction
height = 0.031444    # Z-direction
width = 0.340821     # Y-direction
right_margin = 0.16366
left_margin = 0.117823
offset = 0.047166

# Compute coordinates for the outer trapezoid in the XY plane
# Points: bottom_left, bottom_right, top_right, top_left
# Y = 0 (bottom), Y = width (top)

outer_pts = [
    (left_margin, 0),                             # bottom left
    (total_length - right_margin, 0),             # bottom right
    (total_length, width),                        # top right
    (0, width)                                   # top left
]

# Compute coordinates for the inner trapezoid (the hole), offset inwards from each edge
inner_pts = [
    (left_margin + offset, 0 + offset),
    (total_length - right_margin - offset, 0 + offset),
    (total_length - offset, width - offset),
    (0 + offset, width - offset)
]

# Create base solid
result = (
    cq.Workplane("XY")
    .polyline(outer_pts).close()
    .extrude(height)
)

# Create cutout solid
hole = (
    cq.Workplane("XY")
    .polyline(inner_pts).close()
    .extrude(height + 1e-3)  # Make sure it cuts all the way through
)

# Cut the inner shape from the outer
final = result.cut(hole)

# Export
final.val().exportStl("ToT.stl")