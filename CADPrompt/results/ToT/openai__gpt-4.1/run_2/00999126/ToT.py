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
left_cutout_length = 3 * right_cutout_length  # 0.442395, but user says 0.320737; using provided value
left_cutout_length = 0.320737
left_cutout_width = 0.187173
left_cutout_offset = 0.101171  # from left edge

# Create base rectangle (centered at origin)
result = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_height, centered=(True, True, False))
)

# Calculate Y positions (centered)
right_cutout_y = 0  # Centered vertically
left_cutout_y = 0

# Calculate X positions (all positions refer to center of cutout)
right_cutout_x = (base_length/2) - right_cutout_offset - (right_cutout_length/2)
left_cutout_x = -(base_length/2) + left_cutout_offset + (left_cutout_length/2)

# Make right cutout
result = (
    result.faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .center(right_cutout_x, right_cutout_y)
    .rect(right_cutout_length, right_cutout_width, forConstruction=False)
    .cutBlind(-base_height)
)

# Make left cutout
result = (
    result.faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .center(left_cutout_x, left_cutout_y)
    .rect(left_cutout_length, left_cutout_width, forConstruction=False)
    .cutBlind(-base_height)
)

# Translate in X by 0.008832 units and in Z by half the height to center vertically
result = result.translate((0.008832, 0, base_height/2))

# Export as STL
result.val().exportStl("ToT.stl")