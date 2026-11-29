import cadquery as cq

# Rectangle dimensions
rect_length = 0.75
rect_width = 0.664347

# Trapezoid dimensions
trap_height = 0.374227
trap_base_short = 0.280836
trap_base_long = 0.562673

# Create the base rectangle, centered at origin
result = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
)

# Calculate the position of the rectangle's 'top' edge (we'll attach the trapezoid here)
rect_top_y = rect_width / 2

# The trapezoid's longer base is attached to the rectangle's top edge.
# Let's define the four vertices of the trapezoid relative to the rectangle's top edge, centered horizontally
trap_center_x = 0.0
trap_base_long_half = trap_base_long / 2
trap_base_short_half = trap_base_short / 2

# Trapezoid points (attached to the rectangle's top edge):
# Start at leftmost point of the long base, go around counterclockwise
trap_pts = [
    (trap_center_x - trap_base_long_half, rect_top_y),                                 # Left base (attached)
    (trap_center_x + trap_base_long_half, rect_top_y),                                # Right base (attached)
    (trap_center_x + trap_base_short_half, rect_top_y + trap_height),                 # Right top
    (trap_center_x - trap_base_short_half, rect_top_y + trap_height)                  # Left top
]

# Add the trapezoid as a wire to the sketch
result = (
    result.moveTo(trap_pts[0][0], trap_pts[0][1])
    .polyline(trap_pts[1:] + [trap_pts[0]])
)

# Extrude the combined profile
solid = result.extrude(rect_width)

# Export as STL
solid.val().exportStl("MCTS.stl")