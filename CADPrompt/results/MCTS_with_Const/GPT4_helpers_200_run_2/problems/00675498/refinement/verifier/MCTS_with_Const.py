import cadquery as cq
# This code fixes the extrusion direction and ensures the X (length) dimension is 0.75 units as requested.
# Rectangle dimensions
rect_length = 0.75           # X-axis (should be the longest side)
rect_height = 0.664347       # Y-axis
# Trapezoid dimensions
trap_height = 0.374227       # X-axis offset (extends in +X from rectangle's right edge)
trap_base_short = 0.280836   # Y-axis, short base
trap_base_long = 0.562673    # Y-axis, long base (attaches to rectangle)
# Extrusion depth (Z-axis)
extrude_depth = 0.664347

# Rectangle's lower left at (0,0)
# Trapezoid attaches to right edge (x = rect_length), centered vertically on rectangle
trap_long_base_center_y = rect_height / 2
trap_long_base_y0 = trap_long_base_center_y - trap_base_long / 2
trap_long_base_y1 = trap_long_base_center_y + trap_base_long / 2
trap_short_base_center_y = rect_height / 2
trap_short_base_y0 = trap_short_base_center_y - trap_base_short / 2
trap_short_base_y1 = trap_short_base_center_y + trap_base_short / 2

# Build outline: start at (0,0), bottom edge of rectangle, right edge, up to rectangle top, left edge, then trapezoid in CCW order
outline = [
    (0, 0),  # lower left
    (rect_length, 0),  # lower right of rectangle
    (rect_length, trap_long_base_y0),  # start of long base of trapezoid (bottom)
    (rect_length + trap_height, trap_short_base_y0),  # end of short base (bottom)
    (rect_length + trap_height, trap_short_base_y1),  # end of short base (top)
    (rect_length, trap_long_base_y1),  # end of long base (top)
    (rect_length, rect_height),  # upper right of rectangle
    (0, rect_height),  # upper left of rectangle
]

sketch = cq.Workplane("XY").polyline(outline).close()

# Extrude in +Z to requested depth
result = sketch.extrude(extrude_depth)

result.val().exportStl("MCTS_with_Const.stl")
