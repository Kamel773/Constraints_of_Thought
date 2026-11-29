import cadquery as cq

# Dimensions
g_length = 0.051687  # rectangle length (shorter edge)
g_width = 0.120604   # rectangle width (longer edge)
extrude_height = 0.75

# Trapezium parameters
trap_base = g_length  # base (attached to rectangle short edge)
trap_top = trap_base / 2  # arbitrary: make the top half as wide as the base (isosceles)
trap_height = g_width / 2  # arbitrary: make the trapezium height half the rectangle width

# Rectangle lower left at (0, 0), long edge along Y, short along X
# Rectangle vertices (in XY):
# (0, 0), (g_length, 0), (g_length, g_width), (0, g_width)

# Attach trapezium to top (Y = g_width) of rectangle
# Trapezium base aligns with (0, g_width) to (g_length, g_width)
# Trapezium top centered above base, at Y = g_width + trap_height
trap_top_center_x = g_length / 2
trap_top_left_x = trap_top_center_x - trap_top / 2
trap_top_right_x = trap_top_center_x + trap_top / 2
trap_top_y = g_width + trap_height

# Build profile points: rectangle CCW from (0,0), add trapezium CCW
g_pts = [
    (0, 0),
    (g_length, 0),
    (g_length, g_width),
    (trap_top_right_x, trap_top_y),
    (trap_top_left_x, trap_top_y),
    (0, g_width)
]

profile = cq.Workplane("XY").polyline(g_pts).close()
result = profile.extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")