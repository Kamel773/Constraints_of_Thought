import cadquery as cq

# Step 1: Define main dimensions
length = 1.48234
width = 0.413495
height = 0.039009

# Step 2: Right edge cutout dimensions and offset
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_offset = 0.115044  # Distance from right edge

# Step 3: Left edge cutout dimensions and offset
left_cutout_length = 0.320737  # 3x right_cutout_length
left_cutout_width = 0.187173
left_cutout_offset = 0.101171   # Distance from left edge

# Step 1: Create the base rectangle on the XY plane, centered at (0, 0)
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Cutout positions are relative to the base's center (0, 0)
# The base spans from x = -length/2 to +length/2, and y = -width/2 to +width/2

# Right cutout position (subtract from right edge, offset by right_cutout_offset)
right_cutout_x = (length / 2) - right_cutout_offset - (right_cutout_length / 2)
right_cutout_y = 0  # Centered vertically

# Left cutout position (subtract from left edge, offset by left_cutout_offset)
left_cutout_x = (-length / 2) + left_cutout_offset + (left_cutout_length / 2)
left_cutout_y = 0  # Centered vertically

# Step 4: Subtract the cutouts
result = (
    base
    .faces('>Z').workplane()
    .center(right_cutout_x, right_cutout_y)
    .rect(right_cutout_length, right_cutout_width)
    .cutBlind(-height)
    .center(left_cutout_x - right_cutout_x, left_cutout_y - right_cutout_y)
    .rect(left_cutout_length, left_cutout_width)
    .cutBlind(-height)
)

# Step 5: Translate the object by 0.008832 units along X-axis
result = result.translate((0.008832, 0, 0))

# Step 6: Center vertically by translating up by half the height
result = result.translate((0, 0, height / 2))

# Export as STL
result.val().exportStl("Const.stl")