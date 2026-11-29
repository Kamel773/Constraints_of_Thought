import cadquery as cq

# Parameters
base_length = 1.48234
base_width = 0.413495
base_height = 0.039009

# Right cutout
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_offset = 0.115044  # from right edge

# Left cutout
left_cutout_length = 3 * right_cutout_length  # 3x longer
left_cutout_width = 0.187173
left_cutout_offset = 0.101171  # from left edge

# Start at the origin, create the base rectangle in the XY plane
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Cutout positions (along X)
# For both, cutouts are centered along Y (width)
right_cutout_x = (base_length / 2) - right_cutout_offset - (right_cutout_length / 2)
left_cutout_x = -(base_length / 2) + left_cutout_offset + (left_cutout_length / 2)

# Cut right cutout
result = (
    result.faces("<Z")
    .workplane()
    .center(right_cutout_x, 0)
    .rect(right_cutout_length, right_cutout_width)
    .cutBlind(-base_height)
)

# Cut left cutout
result = (
    result.faces("<Z")
    .workplane()
    .center(left_cutout_x, 0)
    .rect(left_cutout_length, left_cutout_width)
    .cutBlind(-base_height)
)

# Final translation: shift in X and center in Z
final = result.translate((0.008832, 0, base_height / 2))

# Export as STL
final.val().exportStl("CoT.stl")
