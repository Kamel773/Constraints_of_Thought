import cadquery as cq

# Parameters
length = 1.48234
width = 0.413495
height = 0.039009

# Right cutout
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_offset_x = 0.115044  # distance from right edge

# Left cutout
left_cutout_length = 3 * right_cutout_length  # 0.442395
left_cutout_width = 0.187173
left_cutout_offset_x = 0.101171  # distance from left edge

# Translate parameters
translate_x = 0.008832
translate_z = height / 2

# Center Y coordinate for cutouts
center_y = 0  # Sketch origin is at (0,0)

# Right cutout center position
right_cutout_center_x = (length / 2) - right_cutout_offset_x - (right_cutout_length / 2)
right_cutout_center_y = center_y

# Left cutout center position
left_cutout_center_x = -(length / 2) + left_cutout_offset_x + (left_cutout_length / 2)
left_cutout_center_y = center_y

# Create the base solid
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    # right cutout
    .faces('>Z').workplane()
    .center(right_cutout_center_x, right_cutout_center_y)
    .rect(right_cutout_length, right_cutout_width)
    .cutBlind(-height)
    # left cutout
    .faces('>Z').workplane()
    .center(left_cutout_center_x, left_cutout_center_y)
    .rect(left_cutout_length, left_cutout_width)
    .cutBlind(-height)
)

# Translate as specified
result = result.translate((translate_x, 0, translate_z))

# Export
result.val().exportStl("Const.stl")