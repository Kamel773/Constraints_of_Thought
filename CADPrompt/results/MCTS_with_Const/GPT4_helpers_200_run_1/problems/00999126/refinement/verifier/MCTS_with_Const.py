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
left_cutout_length = 0.320737
left_cutout_width = 0.187173
left_cutout_offset = 0.101171  # from left edge

# Create base rectangle
base = cq.Workplane("XY").rect(base_length, base_width, centered=True).extrude(base_height)

# Calculate X positions for cutout centers
# Right cutout center X: right edge - offset - half length
right_edge_x = base_length / 2
right_cutout_center_x = right_edge_x - right_cutout_offset - (right_cutout_length / 2)

# Left cutout center X: left edge + offset + half length
left_edge_x = -base_length / 2
left_cutout_center_x = left_edge_x + left_cutout_offset + (left_cutout_length / 2)

# Cut right cutout
base = base.faces(">Z").workplane(origin=(0,0,base_height)).center(right_cutout_center_x, 0)
base = base.rect(right_cutout_length, right_cutout_width, centered=True).cutBlind(-base_height)

# Cut left cutout
base = base.faces(">Z").workplane(origin=(0,0,base_height)).center(left_cutout_center_x, 0)
base = base.rect(left_cutout_length, left_cutout_width, centered=True).cutBlind(-base_height)

# Translate: shift in X by 0.008832 units, and in Z by base_height/2 upwards
result = base.translate((0.008832, 0, base_height / 2))

result.val().exportStl("MCTS_with_Const.stl")
