import cadquery as cq

# Dimensions
length = 1.48234
width = 0.413495
height = 0.039009

# Right cutout
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_offset = 0.115044

# Left cutout
left_cutout_length = 0.320737
left_cutout_width = 0.187173
left_cutout_offset = 0.101171

# X-axis adjustment
x_shift = 0.008832

# Create base
base = cq.Workplane("XY").rect(length, width).extrude(height)

# Cut right cutout
right_cutout_center_x = (length/2) - right_cutout_offset - (right_cutout_length/2)
right_cutout_center_y = 0
base = base.faces("<Z").workplane().center(right_cutout_center_x, right_cutout_center_y).rect(right_cutout_length, right_cutout_width).cutBlind(-height)

# Cut left cutout
left_cutout_center_x = -(length/2) + left_cutout_offset + (left_cutout_length/2)
left_cutout_center_y = 0
base = base.faces("<Z").workplane().center(left_cutout_center_x, left_cutout_center_y).rect(left_cutout_length, left_cutout_width).cutBlind(-height)

# Shift in X and center vertically
final = base.translate((x_shift, 0, height/2))

final.val().exportStl("MCTS_with_CoT.stl")