import cadquery as cq

# Step 1: Define base rectangle dimensions
length = 1.48234
width = 0.413495
height = 0.039009

# Step 3 & 5: Define right and left cutout dimensions
cutout_right_length = 0.147465
cutout_right_width = 0.183609
cutout_left_length = 3 * cutout_right_length  # 0.442395
cutout_left_width = 0.187173

# Step 4 & 6: Define cutout positions from respective edges
cutout_right_offset = 0.115044    # from right edge
cutout_left_offset = 0.101171     # from left edge

# Step 1 & 2: Create base rectangle on XY, lower face at Z=0
base = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 3/4: Right cutout position
# Its right face is cutout_right_offset from base's right edge
# So its center X = (base right) - cutout_right_offset - (cutout_right_length/2)
right_cutout_center_x = (length / 2) - cutout_right_offset - (cutout_right_length / 2)
right_cutout_center_y = 0  # Centered vertically

# Step 5/6: Left cutout position
# Its left face is cutout_left_offset from base's left edge
# So its center X = (base left) + cutout_left_offset + (cutout_left_length/2)
left_cutout_center_x = -(length / 2) + cutout_left_offset + (cutout_left_length / 2)
left_cutout_center_y = 0  # Centered vertically

# Step 7: Subtract cutouts from base
result = base
# Right cutout
result = result.cut(
    cq.Workplane("XY")
      .center(right_cutout_center_x, right_cutout_center_y)
      .rect(cutout_right_length, cutout_right_width)
      .extrude(height + 0.01)  # ensure it cuts through
)
# Left cutout
result = result.cut(
    cq.Workplane("XY")
      .center(left_cutout_center_x, left_cutout_center_y)
      .rect(cutout_left_length, cutout_left_width)
      .extrude(height + 0.01)
)

# Step 8: Translate X by 0.008832 units
result = result.translate((0.008832, 0, 0))

# Step 9: Raise object by height/2 along Z to center vertically
result = result.translate((0, 0, height / 2))

# Export STL
result.val().exportStl("Const.stl")