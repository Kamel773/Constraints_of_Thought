import cadquery as cq

# Base dimensions
base_length = 1.48234
base_width = 0.413495
base_height = 0.039009

# Right cutout dimensions and position
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_offset_x = base_length / 2 - 0.115044 - right_cutout_length / 2
right_cutout_center_y = 0

# Left cutout dimensions and position
left_cutout_length = 0.320737
left_cutout_width = 0.187173
left_cutout_offset_x = -base_length / 2 + 0.101171 + left_cutout_length / 2
left_cutout_center_y = 0

# Create the base solid
result = (
    cq.Workplane("XY")
      .box(base_length, base_width, base_height, combine=True)
)

# Cut right edge cutout
result = (
    result.faces(">Z")
          .workplane(centerOption="CenterOfMass")
          .center(right_cutout_offset_x, right_cutout_center_y)
          .rect(right_cutout_length, right_cutout_width)
          .cutBlind(-base_height)
)

# Cut left edge cutout
result = (
    result.faces(">Z")
          .workplane(centerOption="CenterOfMass")
          .center(left_cutout_offset_x, left_cutout_center_y)
          .rect(left_cutout_length, left_cutout_width)
          .cutBlind(-base_height)
)

# Translate the final solid in X and Z as specified
result = result.translate((0.008832, 0, base_height/2))

result.val().exportStl("MCTS_with_Const.stl")