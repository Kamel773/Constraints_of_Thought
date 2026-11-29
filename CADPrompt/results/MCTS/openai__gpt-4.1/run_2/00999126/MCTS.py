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
left_cutout_length = 0.320737
left_cutout_width = 0.187173
left_cutout_offset = 0.101171  # from left edge

# X-axis adjustment and vertical centering
x_shift = 0.008832
z_shift = base_height / 2

# Start with base rectangle in XY plane, centered on (0,0)
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
)

# Right cutout: position is from right edge
right_cutout_center_x = (base_length / 2) - right_cutout_offset - (right_cutout_length / 2)
right_cutout_center_y = 0  # Centered vertically

base = (
    base
    .rect(
        right_cutout_length,
        right_cutout_width,
        centered=(False, True)
    ).translate((right_cutout_center_x, right_cutout_center_y, 0))
)

# Left cutout: position is from left edge
left_cutout_center_x = (-base_length / 2) + left_cutout_offset + (left_cutout_length / 2)
left_cutout_center_y = 0  # Centered vertically

base = (
    base
    .rect(
        left_cutout_length,
        left_cutout_width,
        centered=(False, True)
    ).translate((left_cutout_center_x, left_cutout_center_y, 0))
)

# Extrude the profile
solid = base.extrude(base_height)

# Adjust the whole object in X and Z
solid = solid.translate((x_shift, 0, z_shift))

# Export to STL
solid.val().exportStl("MCTS.stl")