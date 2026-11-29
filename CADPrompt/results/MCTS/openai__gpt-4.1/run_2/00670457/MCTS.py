import cadquery as cq

# Dimensions
rect_length = 0.051687   # along X
rect_width = 0.120604    # along Y
extrude_height = 0.75

# Trapezium dimensions
trap_base = rect_length         # base attached to rectangle (along X)
trap_top = 0.025                # arbitrary shorter top (must be < base for isosceles, can adjust as needed)
trap_height = rect_width / 2    # make trapezium height half the rectangle width for a reasonable proportion

# Rectangle sketch (placed at origin, base at Y=0)
rect = cq.Workplane("XY").rect(rect_length, rect_width)

# Coordinates for the trapezium (attached at the top of the rectangle, i.e., Y=rect_width/2)
# Base of trapezium: center at (0, rect_width/2)
trap_base_y = rect_width / 2
trap_top_y = trap_base_y + trap_height
trap_base_left_x = -trap_base/2
trap_base_right_x = trap_base/2
trap_top_left_x = -trap_top/2
trap_top_right_x = trap_top/2

# Trapezium vertices (start at left base and go CCW)
trapezium_pts = [
    (trap_base_left_x, trap_base_y),      # left base
    (trap_base_right_x, trap_base_y),     # right base
    (trap_top_right_x, trap_top_y),       # right top
    (trap_top_left_x, trap_top_y),        # left top
]

# Combine rectangle and trapezium profile
profile = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .polyline(trapezium_pts)
    .close()
)

# Extrude the combined profile
result = profile.extrude(extrude_height)

# Export as STL
result.val().exportStl("MCTS.stl")