import cadquery as cq

# Rectangle parameters
rect_length = 0.75         # X direction (long side)
rect_width = 0.664347      # Y direction (short side)

# Trapezoid parameters
trap_base_long = 0.562673  # Attach this base to rectangle
trap_base_short = 0.280836
trap_height = 0.374227     # In Y direction (height from base to top)

# Extrude depth (as per instructions, same as rectangle width)
extrude_depth = rect_width

# Start with the rectangle at the origin
base = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .consolidateWires()  # combineWires() does not exist. consolidateWires() is fine here
)

# Calculate the rectangle's top Y coordinate (so we can attach trapezoid)
rect_top_y = rect_width / 2

# Compute the X coordinates for the longer base of the trapezoid so it aligns with the rectangle
trap_long_base_left_x = -trap_base_long / 2
trap_long_base_right_x = trap_base_long / 2

# The four points of the trapezoid, starting from the left side of the long base and moving CCW:
# Attach at top of rectangle (Y = rect_top_y)
trap_pts = [
    (trap_long_base_left_x, rect_top_y),                                # Left end of longer base
    (trap_long_base_right_x, rect_top_y),                               # Right end of longer base
    (trap_base_short / 2, rect_top_y + trap_height),                    # Right end of short base (top of trapezoid)
    (-trap_base_short / 2, rect_top_y + trap_height)                    # Left end of short base (top of trapezoid)
]

# Add the trapezoid to the existing rectangle (just consolidate wires, do not combineWires)
result = (
    base
    .workplane(offset=0)
    .polyline(trap_pts)
    .close()
    .consolidateWires()
)

# Extrude the combined 2D profile
solid = result.extrude(extrude_depth)

# Export to STL as required
solid.val().exportStl("MCTS.stl")