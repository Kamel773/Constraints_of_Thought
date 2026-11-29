import cadquery as cq

# Dimensions
base_length = 0.75
base_height = 0.284211
base_width = 0.658737
step_length = 0.347368
step_height = 0.135789
# Both base and step share the same width

# Create a CadQuery workplane for the side profile (XZ plane, origin at bottom-left of the base)
side_profile = (
    cq.Workplane("XZ")
    # Start at (0,0)
    .moveTo(0, 0)
    # Draw bottom edge of base
    .lineTo(base_length, 0)
    # Draw right edge of base
    .lineTo(base_length, base_height)
    # Draw bottom edge of step (on top of base, aligned to right)
    .lineTo(base_length - step_length, base_height)
    # Draw top edge of step
    .lineTo(base_length - step_length, base_height + step_height)
    # Draw left edge of step
    .lineTo(0, base_height + step_height)
    # Draw leftmost edge back to base
    .lineTo(0, 0)
    .close()  # This closes the wire, forming a single face
)

# Extrude the profile along the width to make the 3D pedestal
pedestal = side_profile.extrude(base_width)

# Apply fillet to all vertical edges (optional, step 4)
# Find vertical edges: those parallel to Z, i.e., direction (0,0,1)
vertical_edges = pedestal.edges('|Z')
# Apply small fillet radius for smoother transitions, e.g., 0.01 units (adjust as needed)
pedestal = pedestal.edges('|Z').fillet(0.01)

# Export the result as STL
pedestal.val().exportStl("MCTS.stl")