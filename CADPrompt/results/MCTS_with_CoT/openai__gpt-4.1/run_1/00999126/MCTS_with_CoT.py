import cadquery as cq

# Base dimensions
base_length = 1.48234
base_width = 0.413495
base_height = 0.039009

# Right cutout dimensions and position
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_offset = 0.115044  # from right edge

# Left cutout dimensions and position
left_cutout_length = 0.320737
left_cutout_width = 0.187173
left_cutout_offset = 0.101171  # from left edge

# Create base rectangle
wp = cq.Workplane("XY")
base = wp.rect(base_length, base_width)

# Positions for cutouts (relative to center)
# X axis: center is 0, left is -base_length/2, right is +base_length/2
# Y axis: center is 0, bottom is -base_width/2, top is +base_width/2

# Right cutout center X:
right_cutout_center_x = (base_length / 2) - right_cutout_offset - (right_cutout_length / 2)
right_cutout_center_y = 0

# Left cutout center X:
left_cutout_center_x = (-base_length / 2) + left_cutout_offset + (left_cutout_length / 2)
left_cutout_center_y = 0

# Add right cutout
base = base.pushPoints([(right_cutout_center_x, right_cutout_center_y)]).rect(right_cutout_length, right_cutout_width)
# Add left cutout
base = base.pushPoints([(left_cutout_center_x, left_cutout_center_y)]).rect(left_cutout_length, left_cutout_width)

# Extrude (cutThroughAll=True to cut all cutouts)
solid = base.extrude(base_height)

# Apply X translation and Z centering
offset_x = 0.008832
offset_z = base_height / 2
solid = solid.translate((offset_x, 0, offset_z))

# Export STL
solid.val().exportStl("MCTS_with_CoT.stl")