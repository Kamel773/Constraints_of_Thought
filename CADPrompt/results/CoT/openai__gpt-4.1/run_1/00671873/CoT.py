import cadquery as cq

# Dimensions
base_length = 0.75
base_height = 0.284211
base_width = 0.658737
step_length = 0.347368
step_height = 0.135789
step_width = base_width  # same as base

# Create side profile using a polyline combining the two rectangles (as a single profile)
profile = (
    cq.Workplane('XY')
    .moveTo(0, 0)
    .lineTo(base_length, 0)
    .lineTo(base_length, base_height)
    .lineTo(base_length - step_length, base_height)
    .lineTo(base_length - step_length, base_height + step_height)
    .lineTo(0, base_height + step_height)
    .close()
)

# Extrude the profile to the width of the pedestal
pedestal = profile.extrude(base_width)

# Export as STL
pedestal.val().exportStl("CoT.stl")