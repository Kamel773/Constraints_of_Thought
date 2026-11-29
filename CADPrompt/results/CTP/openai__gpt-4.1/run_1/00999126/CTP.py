import cadquery as cq

base_length = 1.48234
base_width = 0.413495
base_height = 0.039009
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_offset = 0.115044
left_cutout_length = 0.320737
left_cutout_width = 0.187173
left_cutout_offset = 0.101171
translate_x = 0.008832
translate_z = base_height / 2

# Create the base solid
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)

# Right cutout
right_cutout = (
    cq.Workplane('XY')
    .center(base_length / 2 - right_cutout_offset - right_cutout_length / 2, 0)
    .rect(right_cutout_length, right_cutout_width)
    .extrude(base_height + 1)  # ensure full cut through
)

# Left cutout
left_cutout = (
    cq.Workplane('XY')
    .center(-base_length / 2 + left_cutout_offset + left_cutout_length / 2, 0)
    .rect(left_cutout_length, left_cutout_width)
    .extrude(base_height + 1)
)

# Subtract the cutouts from the base
result = result.cut(right_cutout).cut(left_cutout)

# Translate the result
result = result.translate((translate_x, 0, translate_z))

# Export to STL
result.val().exportStl('CTP.stl')