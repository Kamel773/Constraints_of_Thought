import cadquery as cq

# Dimensions
rect_length = 0.75
rect_width = 0.664347
trap_height = 0.374227
trap_base_small = 0.280836
trap_base_large = 0.562673
extrude_depth = rect_width

# Start at (0, 0) for rectangle lower left
# Rectangle corners
rect_pts = [
    (0, 0),
    (rect_length, 0),
    (rect_length, rect_width),
    (0, rect_width)
]

# Trapezoid attached to the right side of rectangle
# Attach larger base of trapezoid to rectangle's right side (at x=rect_length)
trap_base_large_start = rect_width/2 - trap_base_large/2
trap_base_large_end = rect_width/2 + trap_base_large/2
trap_base_small_start = rect_width/2 - trap_base_small/2
trap_base_small_end = rect_width/2 + trap_base_small/2

trap_pts = [
    (rect_length, trap_base_large_start),  # Attach to rectangle's right side (bottom of large base)
    (rect_length, trap_base_large_end),    # top of large base
    (rect_length + trap_height, trap_base_small_end),  # top of small base (further out)
    (rect_length + trap_height, trap_base_small_start) # bottom of small base
]

# Build the wire for the entire profile (rectangle + trapezoid)
profile_pts = [
    rect_pts[0],
    rect_pts[1],
    trap_pts[0],
    trap_pts[1],
    trap_pts[2],
    trap_pts[3],
    trap_pts[0],
    rect_pts[2],
    rect_pts[3],
    rect_pts[0]
]

# Remove repeated points and ensure order
profile_pts = [rect_pts[0], rect_pts[1], trap_pts[0], trap_pts[1], trap_pts[2], trap_pts[3], trap_pts[0], rect_pts[2], rect_pts[3]]

# Create the wire and extrude
result = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(extrude_depth)
)

# Export as STL
result.val().exportStl("ToT.stl")