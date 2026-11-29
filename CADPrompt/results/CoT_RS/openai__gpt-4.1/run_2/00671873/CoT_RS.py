import cadquery as cq

# Dimensions
total_length = 0.75
base_height = 0.284211
step_length = 0.347368
step_height = 0.135789
width = 0.658737

# Create the 2D profile of the side (XZ plane)
# Start at the bottom-left of the base rectangle (0, 0)
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(total_length, 0)  # base length
    .lineTo(total_length, base_height)  # base height
    .lineTo(step_length, base_height)  # step length
    .lineTo(step_length, base_height + step_height)  # step height
    .lineTo(0, base_height + step_height)
    .close()
)

# Extrude the profile along the width (Y axis)
pedestal = profile.extrude(width)

# Export as STL
pedestal.val().exportStl("CoT_RS.stl")