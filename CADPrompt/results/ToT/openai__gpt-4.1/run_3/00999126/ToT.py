import cadquery as cq

# Base dimensions
length = 1.48234
width = 0.413495
height = 0.039009

# Right cutout dimensions and placement
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_offset = 0.115044  # from right edge

# Left cutout dimensions and placement
left_cutout_length = 3 * right_cutout_length  # 0.442395, but natural language says 0.320737; using provided value
left_cutout_length = 0.320737
left_cutout_width = 0.187173
left_cutout_offset = 0.101171  # from left edge

# Start the base at the origin (XY), extrude to height
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate positions for cutout centers (Y is centered)
right_cutout_center_x = (length / 2) - right_cutout_offset - (right_cutout_length / 2)
right_cutout_center_y = 0

left_cutout_center_x = (-length / 2) + left_cutout_offset + (left_cutout_length / 2)
left_cutout_center_y = 0

# Cut right rectangle
result = (
    result.faces(">Z").workplane()
    .center(right_cutout_center_x, right_cutout_center_y)
    .rect(right_cutout_length, right_cutout_width)
    .cutBlind(-height)
)

# Cut left rectangle
result = (
    result.faces(">Z").workplane()
    .center(left_cutout_center_x, left_cutout_center_y)
    .rect(left_cutout_length, left_cutout_width)
    .cutBlind(-height)
)

# Translate in X by 0.008832 units, and in Z by height/2 (center vertically)
result = result.translate((0.008832, 0, height / 2))

# Export as STL
result.val().exportStl("ToT.stl")