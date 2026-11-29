import cadquery as cq

# Rectangle dimensions
rect_length = 0.75          # Along X
rect_width = 0.664347       # Along Y
extrude_depth = 0.664347    # Along Z

# Trapezoid dimensions
trap_base_long = 0.562673   # Attach to rectangle
trap_base_short = 0.280836
trap_height = 0.374227      # Extension along Y

# Start a workplane at origin
result = (
    cq.Workplane("XY")
    # Draw the main rectangle at the origin, centered
    .rect(rect_length, rect_width)
    # Move to the end of the rectangle along Y (top edge)
    .moveTo(0, rect_width/2)
    # Sketch the trapezoid so its longer base aligns with rectangle's top edge
    .polyline([
        # Start at left end of rectangle's top edge
        (-trap_base_long/2, 0),
        # Go to right end of long base (aligned with rectangle's top)
        (trap_base_long/2, 0),
        # Go up to right end of short base (height above rectangle)
        (trap_base_short/2, trap_height),
        # Go to left end of short base
        (-trap_base_short/2, trap_height),
        # Close to left end of long base
        (-trap_base_long/2, 0)
    ])
    .close()
    # Extrude the combined profile
    .extrude(extrude_depth)
)

# Export as STL
result.val().exportStl("MCTS.stl")