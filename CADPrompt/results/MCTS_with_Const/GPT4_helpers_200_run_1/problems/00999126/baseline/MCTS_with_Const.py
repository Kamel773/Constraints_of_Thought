import cadquery as cq

# Dimensions
base_length = 1.48234
base_width = 0.413495
base_height = 0.039009

# Right cutout
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_offset = 0.115044  # from right edge

# Left cutout
left_cutout_length = 3 * right_cutout_length  # 0.442395, but spec says 0.320737, so use provided value
left_cutout_length = 0.320737
left_cutout_width = 0.187173
left_cutout_offset = 0.101171  # from left edge

# Start with the base rectangle
base = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

# Positions: calculate cutout centers
# Y is centered, so cutouts are at Y = 0
# X positions:
# For right cutout: right edge X = +base_length/2
right_cutout_x = (base_length / 2) - right_cutout_offset - (right_cutout_length / 2)
# For left cutout: left edge X = -base_length/2
left_cutout_x = (-base_length / 2) + left_cutout_offset + (left_cutout_length / 2)

# Cut right cutout
base = base.faces(">Z").workplane()
base = base.center(right_cutout_x, 0).rect(right_cutout_length, right_cutout_width, centered=True).cutBlind(-base_height)

# Cut left cutout
base = base.faces(">Z").workplane()
base = base.center(left_cutout_x, 0).rect(left_cutout_length, left_cutout_width, centered=True).cutBlind(-base_height)

# Translate: shift in X by 0.008832 units, and in Z by base_height/2 upwards
result = base.translate((0.008832, 0, base_height / 2))

result.val().exportStl("MCTS_with_Const.stl")