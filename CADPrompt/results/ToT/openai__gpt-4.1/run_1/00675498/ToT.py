import cadquery as cq

# Rectangle dimensions
rect_length = 0.75
rect_width = 0.664347

# Trapezoid dimensions
trap_height = 0.374227
trap_base_short = 0.280836
trap_base_long = 0.562673

# Start a new workplane
wp = cq.Workplane("XY")

# Draw rectangle, bottom left at (0,0)
rect = wp.moveTo(0, 0).rect(rect_length, rect_width, centered=False)

# Trapezoid position: attach longer base to right end of rectangle
# Rectangle ends at (rect_length, 0) to (rect_length, rect_width)
# The longer base of the trapezoid will align with this edge
# Place the lower left of the trapezoid at (rect_length, (rect_width-trap_base_long)/2)
trap_x0 = rect_length
trap_y0 = (rect_width - trap_base_long) / 2

# Trapezoid points (clockwise):
# P0: (trap_x0, trap_y0)
# P1: (trap_x0, trap_y0 + trap_base_long)
# P2: (trap_x0 + trap_height, trap_y0 + (trap_base_long + trap_base_short)/2)
# P3: (trap_x0 + trap_height, trap_y0 + (trap_base_long - trap_base_short)/2)

trap_p0 = (trap_x0, trap_y0)
trap_p1 = (trap_x0, trap_y0 + trap_base_long)
trap_p2 = (trap_x0 + trap_height, trap_y0 + (trap_base_long + trap_base_short)/2)
trap_p3 = (trap_x0 + trap_height, trap_y0 + (trap_base_long - trap_base_short)/2)

# Make the sketch with both rectangle and trapezoid
result = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(rect_length, 0)
    .lineTo(rect_length, rect_width)
    .lineTo(0, rect_width)
    .close()
    .moveTo(*trap_p0)
    .lineTo(*trap_p1)
    .lineTo(*trap_p2)
    .lineTo(*trap_p3)
    .close()
    .extrude(rect_width)
)

# Export as STL
result.val().exportStl("ToT.stl")