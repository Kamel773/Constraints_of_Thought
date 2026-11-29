import cadquery as cq

# Rectangle dimensions
rect_length = 0.75
rect_width = 0.664347

# Trapezoid dimensions
trap_height = 0.374227
trap_base1 = 0.280836  # shorter base
trap_base2 = 0.562673  # longer base

# Start a 2D sketch for the rectangle
sketch = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
)

# Calculate coordinates for the trapezoid attachment
# Attach the longer base to the right side of the rectangle (positive X)
# Rectangle is centered at (0,0), so right edge is at x = rect_length/2
rect_right_x = rect_length / 2
rect_top_y = rect_width / 2
rect_bot_y = -rect_width / 2

# The longer base of the trapezoid (trap_base2) attaches to the rectangle's right edge.
# We'll center the trapezoid vertically with the rectangle.
trap_left_x = rect_right_x
trap_left_y1 = -trap_base2 / 2
trap_left_y2 = trap_base2 / 2

# The right (shorter) base is offset by trap_height in +X
tap_right_x = rect_right_x + trap_height
trap_right_y1 = -trap_base1 / 2
trap_right_y2 = trap_base1 / 2

# But the trapezoid should be attached such that its longer base aligns with the rectangle's right edge,
# and its center aligns with the rectangle's center (in Y)

# The points for the trapezoid (starting from lower left, counter-clockwise):
trap_pts = [
    (rect_right_x, trap_left_y1),   # lower left (rectangle right edge, bottom)
    (rect_right_x, trap_left_y2),   # upper left (rectangle right edge, top)
    (rect_right_x + trap_height, trap_right_y2),  # upper right (trapezoid tip, top)
    (rect_right_x + trap_height, trap_right_y1)   # lower right (trapezoid tip, bottom)
]

# Add the rectangle and then the trapezoid
sketch = (
    sketch.moveTo(rect_right_x, 0)
    .polyline([
        (0, -(trap_base2 / 2)),
        (0, (trap_base2 / 2)),
        (trap_height, (trap_base1 / 2)),
        (trap_height, -(trap_base1 / 2)),
        (0, -(trap_base2 / 2))
    ]).close()
)

# Combine the rectangle and the trapezoid into one closed wire/profile
profile = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .workplane(offset=0)
    .moveTo(rect_right_x, 0)
    .polyline([
        (0, -(trap_base2 / 2)),
        (0, (trap_base2 / 2)),
        (trap_height, (trap_base1 / 2)),
        (trap_height, -(trap_base1 / 2)),
        (0, -(trap_base2 / 2))
    ]).close()
)

# Extrude the 2D profile to form the solid
solid = profile.extrude(rect_width)

# Export to STL
solid.val().exportStl("CoT.stl")
