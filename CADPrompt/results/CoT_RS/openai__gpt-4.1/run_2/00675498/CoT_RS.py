import cadquery as cq

# Rectangle dimensions
rect_length = 0.75
rect_width = 0.664347

# Trapezoid dimensions
trap_height = 0.374227
trap_base1 = 0.280836   # short base
trap_base2 = 0.562673   # long base

# Start a 2D workplane (fixed: remove .constrain(), fix extrusion distance)
result = (
    cq.Workplane("XY")
    # Draw the rectangle
    .rect(rect_length, rect_width)
    .moveTo(rect_length / 2, 0)
    # Draw the trapezoid attached at the end
    .polyline([
        (0, rect_width / 2),  # Start at rectangle's top right corner
        (trap_base2 / 2, rect_width / 2),  # Move right by half the long base
        (trap_base1 / 2, rect_width / 2 + trap_height),  # Up by height, right by half short base
        (-trap_base1 / 2, rect_width / 2 + trap_height), # Up by height, left by half short base
        (-trap_base2 / 2, rect_width / 2),  # Back to rectangle top
        (0, rect_width / 2),  # Close
    ])
    .close()
    # Extrude the combined profile (use a reasonable thickness, not rect_width)
    .extrude(0.1)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
