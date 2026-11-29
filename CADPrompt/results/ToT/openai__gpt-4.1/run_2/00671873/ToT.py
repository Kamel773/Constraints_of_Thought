import cadquery as cq

# Dimensions
base_length = 0.75
base_width = 0.658737
base_height = 0.284211
step_length = 0.347368
step_width = base_width
step_height = 0.135789

# Create 2D profile for the side view
profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(base_length, 0)
    .lineTo(base_length, base_height)
    .lineTo(step_length, base_height)
    .lineTo(step_length, base_height + step_height)
    .lineTo(0, base_height + step_height)
    .close()
)

# Extrude the 2D profile to the width to get the 3D pedestal
pedestal = profile.extrude(base_width)

# Export as STL
pedestal.val().exportStl("ToT.stl")