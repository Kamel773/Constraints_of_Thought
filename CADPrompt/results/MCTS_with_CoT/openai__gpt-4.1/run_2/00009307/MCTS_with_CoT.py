import cadquery as cq

# Tabletop dimensions
length = 1.5
width = 0.32143
tabletop_height = 0.064286

# Leg dimensions
leg_length = 0.064286
leg_width = width
leg_height = 0.47129

# Tabletop position (centered at origin)
tabletop = cq.Workplane('XY').box(length, width, tabletop_height)

# Leg positions (aligned under tabletop, offset 1/3 of length from each end)
leg_offset_from_end = length / 3
leg_z = -(tabletop_height / 2 + leg_height / 2)

# Left leg center X position
left_leg_x = -length / 2 + leg_offset_from_end
# Right leg center X position
right_leg_x = length / 2 - leg_offset_from_end

left_leg = cq.Workplane('XY').box(leg_length, leg_width, leg_height).translate((left_leg_x, 0, leg_z))
right_leg = cq.Workplane('XY').box(leg_length, leg_width, leg_height).translate((right_leg_x, 0, leg_z))

# Combine all parts
result = tabletop.union(left_leg).union(right_leg)

result.val().exportStl("MCTS_with_CoT.stl")