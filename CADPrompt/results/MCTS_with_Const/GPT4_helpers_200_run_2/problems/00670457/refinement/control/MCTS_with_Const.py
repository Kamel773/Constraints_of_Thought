import cadquery as cq

rect_length = 0.051687
rect_width = 0.120604
extrude_height = 0.75
trap_base = rect_length
trap_top = 0.025
trap_height = 0.030

# Points for the combined profile (rectangle + trapezium attached to top)
# Start at (0, 0) (bottom-left of rectangle), go counter-clockwise
pts = [
    (0, 0),  # bottom-left
    (rect_length, 0),  # bottom-right
    (rect_length, rect_width),  # top-right of rectangle (also base right of trapezium)
    # Trapezium top-right
    ((trap_base - trap_top)/2 + trap_top, rect_width + trap_height),
    # Trapezium top-left
    ((trap_base - trap_top)/2, rect_width + trap_height),
    (0, rect_width),  # top-left of rectangle (also base left of trapezium)
]

profile = cq.Workplane("XY").polyline(pts).close()
result = profile.extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")
