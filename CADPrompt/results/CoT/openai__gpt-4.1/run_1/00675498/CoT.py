import cadquery as cq

# Rectangle dimensions
rect_length = 0.75
rect_width = 0.664347

# Trapezoid dimensions
trap_height = 0.374227
trap_base_short = 0.280836
trap_base_long = 0.562673

# Start a 2D sketch on the XY plane
result = (
    cq.Workplane("XY")
    # Draw the rectangle (centered at origin)
    .rect(rect_length, rect_width)
    # Move to the right edge of the rectangle to attach the trapezoid
    .moveTo(rect_length / 2, -trap_base_long / 2)
    # Draw the trapezoid manually - longer base attached to rectangle
    .polyline([
        (0, 0),  # Start at the left bottom of the trapezoid (attached to rectangle's right edge)
        (0, trap_base_long),  # Up to the left top
        (trap_height, trap_base_long - (trap_base_long - trap_base_short) / 2),  # Up and right to top right
        (trap_height, (trap_base_long - trap_base_short) / 2),  # Down to bottom right
        (0, 0)  # Back to start to close
    ])
    .close()
    # Extrude the combined profile to the specified depth
    .extrude(rect_width)
)

# Export as STL
result.val().exportStl("CoT.stl")
