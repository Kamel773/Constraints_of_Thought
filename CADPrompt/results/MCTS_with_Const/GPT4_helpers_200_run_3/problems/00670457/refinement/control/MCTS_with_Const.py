import cadquery as cq
# Rectangle dimensions
rect_length = 0.051687  # short edge (attach trapezium here)
rect_width = 0.120604   # long edge
extrude_height = 0.75
# Trapezium dimensions
trap_base = rect_length
trap_top = rect_length * 0.5  # arbitrary, must be < base
trap_height = rect_width * 0.5  # arbitrary, must be >0
# Rectangle points (starting at (0,0), counter-clockwise)
p0 = (0, 0)
p1 = (rect_length, 0)
p2 = (rect_length, rect_width)
p3 = (0, rect_width)
# Trapezium top edge, centered above rectangle's top (y=rect_width)
trap_top_left = ((rect_length - trap_top) / 2, rect_width + trap_height)
trap_top_right = ((rect_length + trap_top) / 2, rect_width + trap_height)
# Sequence: rectangle bottom-left, bottom-right, top-right, top-right trapezium, top-left trapezium, top-left rectangle, and close
profile_pts = [
    p0,       # rectangle bottom-left
    p1,       # rectangle bottom-right
    p2,       # rectangle top-right
    trap_top_right, # trapezium top-right
    trap_top_left,  # trapezium top-left
    p3,       # rectangle top-left
]
result = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(extrude_height)
)
result.val().exportStl("MCTS_with_Const.stl")
