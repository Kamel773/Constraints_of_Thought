import cadquery as cq

# Dimensions
length = 1.48234
width = 0.413495
height = 0.039009

# Right cutout dimensions and position
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_offset = 0.115044  # from right edge

# Left cutout dimensions and position
left_cutout_length = 0.320737
left_cutout_width = 0.187173
left_cutout_offset = 0.101171  # from left edge

# Begin with the base rectangle
result = cq.Workplane("XY").rect(length, width).extrude(height)

# Calculate Y positions (centered on width)
right_cutout_y = 0  # centered
left_cutout_y = 0  # centered

# Calculate X positions for cutouts (centered on length)
# CadQuery's origin is at the center of the rectangle
half_length = length / 2

# Right cutout: from right edge, moved inwards by right_cutout_offset + half cutout length
right_cutout_x = half_length - right_cutout_offset - right_cutout_length / 2

# Left cutout: from left edge, moved inwards by left_cutout_offset + half cutout length
left_cutout_x = -half_length + left_cutout_offset + left_cutout_length / 2

# Make the two rectangular cutouts sequentially from the top face's workplane
result = (
    result
    .faces('>Z')
    .workplane()
    .transformed(offset=(right_cutout_x, right_cutout_y))
    .rect(right_cutout_length, right_cutout_width, centered=True)
    .cutBlind(-height)
    .faces('>Z')  # Reset to top face after first cut
    .workplane()
    .transformed(offset=(left_cutout_x, left_cutout_y))
    .rect(left_cutout_length, left_cutout_width, centered=True)
    .cutBlind(-height)
)

# Adjust the whole object in X by 0.008832 units and center vertically (Z) by half the height upwards
result = result.translate((0.008832, 0, height/2))

# Export to STL
result.val().exportStl("CoT.stl")
