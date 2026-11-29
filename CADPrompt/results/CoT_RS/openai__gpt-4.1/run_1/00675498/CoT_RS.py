import cadquery as cq

# Rectangle dimensions
rect_length = 0.75
rect_width = 0.664347

# Trapezoid dimensions
trap_height = 0.374227
trap_base1 = 0.280836  # short base
trap_base2 = 0.562673  # long base

# Start new workplane
result = cq.Workplane("XY")

# Draw rectangle centered at origin
result = result.rect(rect_length, rect_width)

# Coordinates for the trapezoid's four points
# The longer base (trap_base2) attaches to end of rectangle at x = +rect_length/2
trap_y1 = trap_base2 / 2
trap_y2 = -trap_base2 / 2
trap_x1 = rect_length / 2
trap_x2 = rect_length / 2

# The shorter base is away from the rectangle, at x = rect_length / 2 + trap_height
trap_y3 = trap_base1 / 2
trap_y4 = -trap_base1 / 2
trap_x3 = rect_length / 2 + trap_height
trap_x4 = rect_length / 2 + trap_height

# Add the trapezoid as a polyline
trapezoid_pts = [
    (trap_x1, trap_y1),  # start at long base, top
    (trap_x1, trap_y2),  # long base, bottom
    (trap_x3, trap_y4),  # short base, bottom
    (trap_x3, trap_y3),  # short base, top
    (trap_x1, trap_y1)   # close the loop
]

# Add the trapezoid to the profile
result = result.polyline(trapezoid_pts).close()

# Extrude the profile to the specified depth
solid = result.extrude(rect_width)

# Export as STL
solid.val().exportStl("CoT_RS.stl")
