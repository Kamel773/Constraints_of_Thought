import cadquery as cq

len_base = 1.48234
wid_base = 0.413495
h_base = 0.039009

len_cutout_right = 0.147465
wid_cutout_right = 0.183609
offset_cutout_right = 0.115044

len_cutout_left = 0.320737
wid_cutout_left = 0.187173
offset_cutout_left = 0.101171

x_off = 0.008832

# Create base
base = cq.Workplane('XY').rect(len_base, wid_base).extrude(h_base)

# Right cutout center x: right edge at +len_base/2, so center x = len_base/2 - offset_cutout_right - len_cutout_right/2
right_cx = len_base/2 - offset_cutout_right - len_cutout_right/2
right_cy = 0
cutout_right = cq.Workplane('XY').center(right_cx, right_cy).rect(len_cutout_right, wid_cutout_right).extrude(h_base*2)

# Left cutout center x: left edge at -len_base/2, so center x = -len_base/2 + offset_cutout_left + len_cutout_left/2
left_cx = -len_base/2 + offset_cutout_left + len_cutout_left/2
left_cy = 0
cutout_left = cq.Workplane('XY').center(left_cx, left_cy).rect(len_cutout_left, wid_cutout_left).extrude(h_base*2)

# main object
result = base.cut(cutout_right).cut(cutout_left).translate((x_off, 0, h_base/2))

# Save the STL
cq.exporters.export(result, 'CTP.stl')