import cadquery as cq

# Dimensions
base_length = 0.75
base_height = 0.284211
profile_width = 0.658737
step_length = 0.347368
step_height = 0.135789

# Start a 2D sketch for the side profile
wp = cq.Workplane("XY")

# Draw the base rectangle (at origin)
# Base rectangle: bottom left at (0, 0), top right at (base_length, base_height)
# Draw profile as a polyline: bottom left, bottom right, top right, top left, then step, then close

profile = (
    wp.moveTo(0, 0)
      .lineTo(base_length, 0)
      .lineTo(base_length, base_height)
      .lineTo(base_length - step_length, base_height)
      .lineTo(base_length - step_length, base_height + step_height)
      .lineTo(base_length, base_height + step_height)
      .lineTo(base_length, base_height)
      .lineTo(0, base_height)
      .close()
)

# Extrude the 2D profile to the specified width
two_step_pedestal = profile.extrude(profile_width)

two_step_pedestal.val().exportStl("MCTS_with_CoT.stl")