import cadquery as cq

# Dimensions
ground_length = 0.75
step_length = 0.347368
width = 0.658737
base_height = 0.284211
step_height = 0.135789

# Create the 2D profile (side view)
profile = (
    cq.Workplane("XY")
    # Draw the base rectangle
    .moveTo(0, 0)
    .lineTo(ground_length, 0)
    .lineTo(ground_length, base_height)
    # Move in to the start of the upper step
    .lineTo(step_length, base_height)
    .lineTo(step_length, base_height + step_height)
    .lineTo(0, base_height + step_height)
    .close()
)

# Extrude the profile along the width
two_step_pedestal = profile.extrude(width)

# Export as STL
two_step_pedestal.val().exportStl("ToT.stl")