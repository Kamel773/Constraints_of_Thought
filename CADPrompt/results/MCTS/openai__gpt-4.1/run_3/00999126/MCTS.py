import cadquery as cq

# Dimensions
base_length = 1.48234
base_width = 0.413495
base_height = 0.039009

# Left cutout dimensions and position
left_cutout_length = 0.320737
left_cutout_width = 0.187173
left_cutout_offset = 0.101171  # Distance from left edge

# Right cutout dimensions and position
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_offset = 0.115044  # Distance from right edge

# Final translation values
x_shift = 0.008832
z_shift = base_height / 2.0  # To center vertically

# Start with the base rectangle on the XY plane
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Left cutout: position is relative to left edge
# The base is centered at (0,0), so left edge x = -base_length/2
# Cutout center x = left edge + left_cutout_offset + left_cutout_length/2
left_cutout_center_x = -base_length/2 + left_cutout_offset + left_cutout_length/2
left_cutout_center_y = 0  # Centered along width

result = (
    result.faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .center(left_cutout_center_x, left_cutout_center_y)
    .rect(left_cutout_length, left_cutout_width)
    .cutBlind(-base_height)
)

# Right cutout: position is relative to right edge
# Right edge x = +base_length/2
# Cutout center x = right edge - right_cutout_offset - right_cutout_length/2
right_cutout_center_x = base_length/2 - right_cutout_offset - right_cutout_length/2
right_cutout_center_y = 0

result = (
    result.faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .center(right_cutout_center_x, right_cutout_center_y)
    .rect(right_cutout_length, right_cutout_width)
    .cutBlind(-base_height)
)

# Translate object in X and Z as specified
result = result.translate((x_shift, 0, z_shift))

# Export as STL
result.val().exportStl("MCTS.stl")