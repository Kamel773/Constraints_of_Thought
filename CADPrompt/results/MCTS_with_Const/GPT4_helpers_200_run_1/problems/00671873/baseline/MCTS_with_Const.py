import cadquery as cq
# Dimensions
base_length = 0.75
base_height = 0.284211
width = 0.658737
step_length = 0.347368
step_height = 0.135789

# Create the 2D side profile of the two-step pedestal
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(base_length, 0)
    .lineTo(base_length, base_height)
    .lineTo(base_length - step_length, base_height)
    .lineTo(base_length - step_length, base_height + step_height)
    .lineTo(0, base_height + step_height)
    .close()
)

# Extrude the profile along the width direction
two_step_pedestal = profile.extrude(width)

result = two_step_pedestal
result.val().exportStl("MCTS_with_Const.stl")