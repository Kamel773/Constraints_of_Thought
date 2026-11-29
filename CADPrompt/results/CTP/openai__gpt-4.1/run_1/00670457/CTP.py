import cadquery as cq

# Rectangle and trapezoid base parameters
rect_length = 0.120604
rect_width = 0.051687
trap_base = rect_length      # The trapezoid attaches to the right side of the rectangle
trap_top = 0.025
trap_height = 0.02
extrude_height = 0.75

# Rectangle points
r_pts = [
    (0, 0),
    (rect_length, 0),
    (rect_length, rect_width),
    (0, rect_width)
]

# Trapezoid base starting from the right side of the rectangle
trap_start_x = rect_length
trap_start_y = rect_width  # Top-right corner of rectangle
trap_half_delta = (trap_base - trap_top) / 2

# Trapezoid points: attach at rectangle's top-right, extend to the right
# We want the trapezoid to be centered vertically on the rectangle's right edge
trap_base_y1 = rect_width/2 - trap_base/2    # where the left base of the trapezoid starts
trap_base_y2 = rect_width/2 + trap_base/2    # where the left base of the trapezoid ends
trap_top_y1 = rect_width/2 - trap_top/2
trap_top_y2 = rect_width/2 + trap_top/2

trap_x0 = rect_length
trap_x1 = rect_length + trap_height

# For a 'right-pointing' trapezoid attached to the rectangle right edge
trap_pts = [
    (trap_x0, trap_base_y1),              # bottom-left of trap (attach to rectangle)
    (trap_x1, trap_top_y1),               # bottom-right of trap
    (trap_x1, trap_top_y2),               # top-right of trap
    (trap_x0, trap_base_y2)               # top-left of trap (attach to rectangle)
]

# The full closed profile goes: bottom-left rectangle -> bottom-right rectangle -> top-right rect ->
# top-right trap -> top-left trap -> bottom-left trap -> bottom-left rectangle
profile_pts = [
    r_pts[0],           # (0, 0)
    r_pts[1],           # (rect_length, 0)
    (trap_x0, trap_base_y1),  # bottom-left trap
    (trap_x1, trap_top_y1),   # bottom-right trap
    (trap_x1, trap_top_y2),   # top-right trap
    (trap_x0, trap_base_y2),  # top-left trap
    r_pts[2],           # (rect_length, rect_width)
    r_pts[3]            # (0, rect_width)
]

# Create wire and extrude
wire = cq.Workplane('XY').polyline(profile_pts).close()
result = wire.extrude(extrude_height)
result.val().exportStl('CTP.stl')