import cadquery as cq

# Dimensions
total_length = 0.75           # Length of base level (X direction)
base_height = 0.284211        # Height of base level (Y direction)
step_length = 0.347368        # Length of step (X direction)
step_height = 0.135789        # Height of step (Y direction)
width = 0.658737              # Width (Z direction, extrusion)

# Construct the side profile (XY plane, Z up for extrusion)
profile = (
    cq.Workplane("XY")
    # Draw base rectangle (bottom left at (0,0))
    .rect(total_length, base_height)
    # Draw step rectangle on top of base, aligned along width
    .workplane(offset=0)
    .moveTo((total_length - step_length)/2, base_height)
    .rect(step_length, step_height)
    # Combine both rectangles into a single profile
    .consolidateWires()
)

# Extrude the profile to the pedestal's width
two_step_pedestal = profile.extrude(width)

# Export as STL
two_step_pedestal.val().exportStl("MCTS.stl")