import cadquery as cq

# Base dimensions
base_length = 1.48234
base_width = 0.413495
base_height = 0.039009

# Right cutout dimensions and offset
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_offset = 0.115044  # from right edge

# Left cutout dimensions and offset
left_cutout_length = 0.320737
left_cutout_width = 0.187173
left_cutout_offset = 0.101171  # from left edge

# X-axis adjustment and Z centering
x_shift = 0.008832
z_shift = base_height / 2.0

# Calculate cutout centers
right_cutout_center_x = (base_length / 2) - right_cutout_offset - (right_cutout_length / 2)
right_cutout_center_y = 0  # centered in Y

left_cutout_center_x = -(base_length / 2) + left_cutout_offset + (left_cutout_length / 2)
left_cutout_center_y = 0

# Start with base rectangle, extrude to solid
main = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

# Cut the right cutout
main = main.cut(
    cq.Workplane("XY")
    .center(right_cutout_center_x, right_cutout_center_y)
    .rect(right_cutout_length, right_cutout_width)
    .extrude(base_height)
)

# Cut the left cutout
main = main.cut(
    cq.Workplane("XY")
    .center(left_cutout_center_x, left_cutout_center_y)
    .rect(left_cutout_length, left_cutout_width)
    .extrude(base_height)
)

# Translate the object in X and Z
main = main.translate((x_shift, 0, z_shift))

# Export as STL
main.val().exportStl("MCTS.stl")