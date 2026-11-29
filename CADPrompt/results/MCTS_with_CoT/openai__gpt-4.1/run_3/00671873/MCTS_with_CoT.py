import cadquery as cq

# Dimensions
base_length = 0.75
base_height = 0.284211
base_width = 0.658737
step_length = 0.347368
step_height = 0.135789

# Construct the side profile in the XZ plane (Y is width, X is length, Z is height)
# Start at (0,0)
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(base_length, 0)
    .lineTo(base_length, base_height)
    .lineTo(step_length, base_height)
    .lineTo(step_length, base_height + step_height)
    .lineTo(0, base_height + step_height)
    .close()
)

# Extrude the profile in Y direction to get the full pedestal
result = profile.extrude(base_width)

# Export as STL
result.val().exportStl("MCTS_with_CoT.stl")