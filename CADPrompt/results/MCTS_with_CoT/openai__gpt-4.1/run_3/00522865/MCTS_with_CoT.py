import cadquery as cq

base_length = 1.5
base_width = 1.2
base_height = 0.147638
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811
cap_length = 1.25274
cap_width = 0.982742
cap_height = 0.041339
feat_length = 0.059055
feat_width = 0.11811
feat_height = 0.088583
feat_from_end = 0.390573
feat_from_side = 0.314204

result = cq.Workplane("XY").box(base_length, base_width, base_height)

hollow_z_offset = (base_height/2) - (hollow_depth/2)
result = result.workplane(offset=hollow_z_offset).rect(hollow_length, hollow_width).cutBlind(-hollow_depth)

cap_z = (base_height/2) + (cap_height/2)
result = result.workplane(offset=cap_z).box(cap_length, cap_width, cap_height)

feat_x = (cap_length/2) - feat_from_end - (feat_length/2)
feat_y = (cap_width/2) - feat_from_side - (feat_width/2)
feat_z = (cap_height/2) + (feat_height/2)

cap_top_z = base_height + cap_height/2
feature1_z = base_height + (cap_height/2) + (feat_height/2)
result = result.workplane(offset=feature1_z).center(feat_x, feat_y).box(feat_length, feat_width, feat_height)
result = result.workplane(offset=feature1_z).center(feat_x, -feat_y).box(feat_length, feat_width, feat_height)

final_shift = base_height/2
result = result.translate((0,0,final_shift))

result.val().exportStl("MCTS_with_CoT.stl")