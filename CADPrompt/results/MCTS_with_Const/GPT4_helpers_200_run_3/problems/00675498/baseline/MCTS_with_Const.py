import cadquery as cq
# Rectangle dimensions
rect_length = 0.75
rect_width = 0.664347
# Trapezoid dimensions
trap_height = 0.374227
trap_base_short = 0.280836
trap_base_long = 0.562673
# Start sketching from origin, rectangle centered at (0,0)
w = cq.Workplane("XY")
# Rectangle corners
rect_x0 = -rect_length/2
rect_x1 = rect_length/2
rect_y0 = -rect_width/2
rect_y1 = rect_width/2
# Attach trapezoid to the right side (at x=+rect_length/2)
trap_attach_x = rect_x1
trap_attach_y0 = rect_y0 + (rect_width - trap_base_long)/2
trap_attach_y1 = trap_attach_y0 + trap_base_long
# Trapezoid points: longer base at rectangle, shorter base outwards
trap_p0 = (trap_attach_x, trap_attach_y0)
trap_p1 = (trap_attach_x, trap_attach_y1)
trap_p2 = (trap_attach_x + trap_height, trap_attach_y1 - (trap_base_long - trap_base_short))
trap_p3 = (trap_attach_x + trap_height, trap_attach_y0)
# Sequence of points for polyline: bottom-left, top-left, top-right, trapezoid points, bottom-right, back to start
pts = [
    (rect_x0, rect_y0),
    (rect_x0, rect_y1),
    (rect_x1, rect_y1),
    trap_p1,
    trap_p2,
    trap_p3,
    trap_p0,
    (rect_x1, rect_y0)
]
result = w.polyline(pts).close().extrude(rect_width)
result.val().exportStl("MCTS_with_Const.stl")