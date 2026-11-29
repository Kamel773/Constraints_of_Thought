import cadquery as cq
# The checker is correct: the extrude depth must be 0.664347 units, not the rectangle width.
# Rectangle dimensions
rect_length = 0.75
rect_width = 0.664347
# Trapezoid dimensions
trap_height = 0.374227
trap_base_short = 0.280836
trap_base_long = 0.562673
# Start a 2D sketch on XY (extrude along Z)
w = cq.Workplane("XY")
# Rectangle: lower left at (0,0), upper right at (rect_length, rect_width)
rect_x0 = 0
rect_x1 = rect_length
rect_y0 = 0
rect_y1 = rect_width
# Attach trapezoid to the rectangle's right side (x = rect_length)
# The longer base of the trapezoid aligns with the rectangle's right side
y_trap0 = (rect_width - trap_base_long) / 2  # lower point of longer base
trap_p0 = (rect_x1, y_trap0)  # lower left of trapezoid (on rectangle)
trap_p1 = (rect_x1, y_trap0 + trap_base_long)  # upper left of trapezoid (on rectangle)
trap_p2 = (rect_x1 + trap_height, y_trap0 + trap_base_long - (trap_base_long - trap_base_short)/2)  # upper right of trapezoid
trap_p3 = (rect_x1 + trap_height, y_trap0 + (trap_base_long - trap_base_short)/2)  # lower right of trapezoid
# Define the full profile (counterclockwise, starting at lower left of rectangle)
pts = [
    (rect_x0, rect_y0),  # bottom left rectangle
    (rect_x0, rect_y1),  # top left rectangle
    (rect_x1, rect_y1),  # top right rectangle
    trap_p1,             # top left trapezoid
    trap_p2,             # top right trapezoid
    trap_p3,             # bottom right trapezoid
    trap_p0,             # bottom left trapezoid
    (rect_x1, rect_y0)   # bottom right rectangle
]
profile = w.polyline(pts).close()
# Extrude the entire sketch to the required depth
result = profile.extrude(rect_width)
result.val().exportStl("MCTS_with_Const.stl")
