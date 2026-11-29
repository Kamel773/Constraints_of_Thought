import cadquery as cq

# Parameters
total_length = 0.21429  # X direction (long)
total_width = 0.75      # Y direction
height = 0.21429        # Z direction
hole_diameter = 0.05371
edge_padding = 0.048699

# Base rectangle (centered at origin)
base = (
    cq.Workplane("XY")
    .rect(total_length, total_width)
    .extrude(height)
)

# Calculate positions for holes (on top face, Z = height)
hole_offset_x = (total_length / 2) - edge_padding  # From center to first hole along X
hole_y = 0  # Centered along Y

# Add two holes close to each end (short edge = X direction)
result = (
    base.faces(">Z")
    .workplane()
    .pushPoints([
        (hole_offset_x, hole_y),    # Right end
        (-hole_offset_x, hole_y)    # Left end
    ])
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("MCTS.stl")