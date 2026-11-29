import cadquery as cq

# Dimensions
base_length = 1.48234
base_width = 0.413495
base_height = 0.039009

# Right cutout
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_offset = 0.115044

# Left cutout
left_cutout_length = 3 * right_cutout_length  # = 0.442395 (but your description says 0.320737, so use that)
left_cutout_length = 0.320737
left_cutout_width = 0.187173
left_cutout_offset = 0.101171

# Build base
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Positions (centered at (0,0), so origin is center of base)
# X: left to right
# Y: bottom to top

# Right cutout position
right_cutout_x = (base_length / 2) - right_cutout_offset - (right_cutout_length / 2)
right_cutout_y = 0  # center

# Left cutout position
left_cutout_x = (-base_length / 2) + left_cutout_offset + (left_cutout_length / 2)
left_cutout_y = 0  # center

# Cut the right cutout
base = (
    base.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(right_cutout_x, right_cutout_y)
    .rect(right_cutout_length, right_cutout_width)
    .cutBlind(-base_height)
)

# Cut the left cutout
base = (
    base.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(left_cutout_x, left_cutout_y)
    .rect(left_cutout_length, left_cutout_width)
    .cutBlind(-base_height)
)

# Move the object: X by 0.008832, Z by base_height/2
final_obj = base.translate((0.008832, 0, base_height/2))

# Export STL
final_obj.val().exportStl("ToT.stl")