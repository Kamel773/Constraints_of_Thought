import cadquery as cq

# Dimensions
base_length = 0.75
base_height = 0.284211
base_width = 0.658737
step_length = 0.347368
step_height = 0.135789
step_width = base_width  # per instructions

# Construct the 2D profile of the two-step pedestal
profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(base_length, 0)
    .lineTo(base_length, base_height)
    .lineTo(base_length - step_length, base_height)
    .lineTo(base_length - step_length, base_height + step_height)
    .lineTo(0, base_height + step_height)
    .close()
)

# Extrude the profile to the specified width
pedestal = profile.extrude(base_width)

# Export as STL
pedestal.val().exportStl("CoT.stl")