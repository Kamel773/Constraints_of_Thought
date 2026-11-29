import cadquery as cq

# Dimensions
length = 1.48234
width = 0.413495
height = 0.039009

# Right cutout
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_offset = 0.115044

# Left cutout
left_cutout_length = 0.320737
left_cutout_width = 0.187173
left_cutout_offset = 0.101171

# X-shift and vertical centering
x_shift = 0.008832
z_shift = height / 2

# Start with solid base
result = cq.Workplane("XY").box(length, width, height)

# Cut right rectangular pocket (from top face)
# Position: right edge is at +length/2, so center of cutout is:
# x = +length/2 - right_cutout_offset - right_cutout_length/2
right_cutout_center_x = (length / 2) - right_cutout_offset - (right_cutout_length / 2)
right_cutout_center_y = 0
result = result.faces(">Z").workplane(origin=(0,0,0))\
    .center(right_cutout_center_x, right_cutout_center_y)\
    .rect(right_cutout_length, right_cutout_width, centered=True)\
    .cutBlind(-height)

# Cut left rectangular pocket (from top face)
# Position: left edge is at -length/2, so center of cutout is:
# x = -length/2 + left_cutout_offset + left_cutout_length/2
left_cutout_center_x = -(length / 2) + left_cutout_offset + (left_cutout_length / 2)
left_cutout_center_y = 0
result = result.faces(">Z").workplane(origin=(0,0,0))\
    .center(left_cutout_center_x, left_cutout_center_y)\
    .rect(left_cutout_length, left_cutout_width, centered=True)\
    .cutBlind(-height)

# Apply translation: X-axis by x_shift, Z-axis by z_shift (vertical centering)
result = result.translate((x_shift, 0, z_shift))

result.val().exportStl("MCTS_with_Const.stl")
