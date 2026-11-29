import cadquery as cq
# The checker found the top (second step) length as too long; this can happen if the side profile incorrectly includes the overhang. We fix the side profile to accurately represent the two-step pedestal as described.

# Dimensions
base_length = 0.75
base_height = 0.284211
width = 0.658737
step_length = 0.347368
step_height = 0.135789

# The top step sits exactly above the right end of the base, so its left edge is at x = base_length - step_length

profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(base_length, 0)
    .lineTo(base_length, base_height)
    .lineTo(base_length - step_length, base_height)
    .lineTo(base_length - step_length, base_height + step_height)
    .lineTo(base_length, base_height + step_height)
    .lineTo(base_length, base_height)
    .lineTo(base_length, 0)
    .lineTo(0, 0)
    .lineTo(0, base_height + step_height)
    .lineTo(base_length - step_length, base_height + step_height)
    .lineTo(base_length - step_length, base_height)
    .lineTo(0, base_height)
    .close()
)

# The above forms a side profile with the second (top) step exactly the right length.

# Extrude the profile along the width direction
solid = profile.extrude(width)

result = solid
result.val().exportStl("MCTS_with_Const.stl")
