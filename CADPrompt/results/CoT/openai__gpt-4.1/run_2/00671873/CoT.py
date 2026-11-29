import cadquery as cq

# Dimensions
base_length = 0.75
base_width = 0.658737
base_height = 0.284211
step_length = 0.347368
step_height = 0.135789

# Create the side profile (2D)
profile = (
    cq.Workplane('XY')
    # Start at the bottom left of the base
    .moveTo(0, 0)
    .lineTo(base_length, 0)
    .lineTo(base_length, base_height)
    .lineTo(base_length - step_length, base_height)
    .lineTo(base_length - step_length, base_height + step_height)
    .lineTo(0, base_height + step_height)
    .close()
)

# Extrude the profile to form the 3D pedestal (width direction)
pedestal = profile.extrude(base_width)

# Export as STL
pedestal.val().exportStl("CoT.stl")