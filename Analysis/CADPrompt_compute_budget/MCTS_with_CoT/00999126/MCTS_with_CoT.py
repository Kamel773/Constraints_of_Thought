import cadquery as cq
# Parameters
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
# Start sketch
wp = cq.Workplane('XY')
# Draw base rectangle
base = wp.rect(length, width)
# Cutout: positions are from edges, so calculate center positions relative to the center of base
# Y is along width, X is along length
# Right cutout center X
right_x = (length / 2) - right_cutout_offset - (right_cutout_length / 2)
right_y = 0  # Centered in Y
# Left cutout center X
left_x = -(length / 2) + left_cutout_offset + (left_cutout_length / 2)
left_y = 0
# Add right cutout
base = base.pushPoints([(right_x, right_y)]).rect(right_cutout_length, right_cutout_width)
# Add left cutout
base = base.pushPoints([(left_x, left_y)]).rect(left_cutout_length, left_cutout_width)
# Extrude and cut
solid = base.extrude(height)
# Translate: shift X by 0.008832, and Z by height/2 to center vertically
solid = solid.translate((0.008832, 0, height / 2))
solid.val().exportStl("MCTS_with_CoT.stl")