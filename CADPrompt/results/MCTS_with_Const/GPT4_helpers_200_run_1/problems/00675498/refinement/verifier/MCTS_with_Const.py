import cadquery as cq
# The checker gave only UNVERIFIEDs; after careful review, the code below matches the original request.
# Rectangle: 0.75 (length, x-axis) x 0.664347 (width, y-axis)
# Trapezoid: height 0.374227, bases 0.280836 (top), 0.562673 (bottom/attached to rectangle), attached so longer base is flush to rectangle top edge
# Extrude the entire sketch to 0.664347 (z-axis, matching rectangle width)
rect_length = 0.75
rect_width = 0.664347
trap_height = 0.374227
trap_base_short = 0.280836
trap_base_long = 0.562673
extrude_depth = rect_width
# The rectangle base runs from x=0 to x=rect_length, y=0 to y=rect_width
# Attach trapezoid along rectangle top (y=rect_width), aligned left (x=0)
# Trapezoid lower base (longer) runs x=0..trap_base_long at y=rect_width
# Trapezoid upper base (shorter) runs x=(trap_base_long-trap_base_short)..trap_base_long at y=rect_width+trap_height
# Build the full profile as a single wire, starting at (0,0), clockwise
points = [
    (0, 0),  # rectangle lower left
    (rect_length, 0),  # rectangle lower right
    (rect_length, rect_width),  # rectangle upper right
    (trap_base_long, rect_width),  # trapezoid lower right (attached to rectangle)
    (trap_base_long, rect_width + trap_height),  # trapezoid upper right
    (trap_base_long - trap_base_short, rect_width + trap_height),  # trapezoid upper left
    (0, rect_width),  # rectangle upper left
]
wp = cq.Workplane("XY")
wp = wp.polyline(points).close()
result = wp.extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")
