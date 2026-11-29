import cadquery as cq
# Rectangle dimensions
rect_length = 0.051687  # shorter edge
rect_width = 0.120604  # longer edge
extrude_height = 0.75
# Trapezium dimensions
trap_base = rect_length
trap_top = rect_length * 0.5  # top length, less than base for isosceles
trap_height = rect_width * 0.5  # arbitrary, less than width
# Rectangle points (bottom left at (0,0), going ccw)
p0 = (0, 0)
p1 = (rect_length, 0)
p2 = (rect_length, rect_width)
p3 = (0, rect_width)
# Trapezium base aligns to top edge of rectangle (from p3 to p2)
trap_base_left = p3
trap_base_right = p2
trap_top_y = rect_width + trap_height
trap_top_left = (rect_length / 2 - trap_top / 2, trap_top_y)
trap_top_right = (rect_length / 2 + trap_top / 2, trap_top_y)
# Sequence for polyline: rectangle bottom left -> bottom right -> top right -> trapezium top right -> trapezium top left -> top left of rectangle -> close to bottom left
combined_pts = [p0, p1, p2, trap_top_right, trap_top_left, p3]
result = (
    cq.Workplane("XY")
    .polyline(combined_pts)
    .close()
    .extrude(extrude_height)
)
result.val().exportStl("MCTS_with_Const.stl")
