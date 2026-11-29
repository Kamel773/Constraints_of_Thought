import cadquery as cq

# Dimensions
base_length = 0.75
base_width = 0.658737
base_height = 0.284211
step_length = 0.347368
step_height = 0.135789

# Create the 2D profile for the side view
profile = (
    cq.Workplane("XY")
    # Draw base rectangle bottom left at (0, 0)
    .moveTo(0, 0)
    .lineTo(base_length, 0)
    .lineTo(base_length, base_height)
    # Draw step rectangle on top, aligned to the right
    .lineTo(base_length - step_length, base_height)
    .lineTo(base_length - step_length, base_height + step_height)
    .lineTo(0, base_height + step_height)
    .lineTo(0, 0)
    .close()
)

# Extrude the profile along the width
pedestal = profile.extrude(base_width)

# Export as STL
pedestal.val().exportStl("CoT_RS.stl")