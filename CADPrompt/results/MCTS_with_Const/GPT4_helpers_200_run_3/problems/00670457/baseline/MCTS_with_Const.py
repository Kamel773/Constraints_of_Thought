import cadquery as cq
# Rectangle dimensions
rect_length = 0.051687  # shorter edge
rect_width = 0.120604  # longer edge
extrude_height = 0.75
# Trapezium dimensions
trap_base = rect_length
trap_top = rect_length * 0.5  # Choose an arbitrary top shorter than base for isosceles
trap_height = rect_width * 0.5  # Arbitrary height, can be adjusted
# Start sketch at (0,0) bottom left of rectangle
# Rectangle points (counter-clockwise)
p0 = (0, 0)
p1 = (rect_length, 0)
p2 = (rect_length, rect_width)
p3 = (0, rect_width)
# Attach trapezium to top edge (wider edge) of rectangle (which is at y = rect_width)
trap_base_left = p3
trap_base_right = p2
trap_top_left = (rect_length/2 - trap_top/2, rect_width + trap_height)
trap_top_right = (rect_length/2 + trap_top/2, rect_width + trap_height)
# Sequence of points for the combined profile
pts = [
    p0, p1, p2, trap_base_right, trap_top_right, trap_top_left, trap_base_left, p3, p0
]
# Remove duplicate points for polyline
combined_pts = [p0, p1, p2, trap_top_right, trap_top_left, p3]
result = (
    cq.Workplane("XY")
    .polyline(combined_pts)
    .close()
    .extrude(extrude_height)
)
result.val().exportStl("MCTS_with_Const.stl")