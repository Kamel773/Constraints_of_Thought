import cadquery as cq

# Dimensions
base_length = 0.75
base_width = 0.658737
base_height = 0.284211
step_length = 0.347368
step_width = base_width  # same as base
step_height = 0.135789

# Create the 2D side profile as a polyline
profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(base_length, 0)
    .lineTo(base_length, base_height)
    .lineTo(base_length - (base_length - step_length), base_height)
    .lineTo(base_length - (base_length - step_length), base_height + step_height)
    .lineTo(0, base_height + step_height)
    .close()
)

# Extrude the profile to the width to make the 3D pedestal
pedestal = profile.extrude(base_width)

# Export to STL
pedestal.val().exportStl("CoT_RS.stl")