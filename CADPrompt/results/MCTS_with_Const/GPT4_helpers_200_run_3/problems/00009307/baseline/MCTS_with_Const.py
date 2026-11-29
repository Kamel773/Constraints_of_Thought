import cadquery as cq
# Dimensions
table_length = 1.5
table_width = 0.32143
table_height = 0.064286
leg_length = 0.064286
leg_width = 0.32143
leg_height = 0.47129
# Tabletop
tabletop = cq.Workplane("XY").box(table_length, table_width, table_height, centered=(True, True, False))
# Leg positions (centered under tabletop, 1/3 of length from each end)
leg_offset_x = (table_length/2) - (table_length/3) + (leg_length/2)
# Left leg position
left_leg = cq.Workplane("XY").box(leg_length, leg_width, leg_height, centered=(True, True, False))
left_leg = left_leg.translate((-leg_offset_x, 0, 0))
# Right leg position
right_leg = cq.Workplane("XY").box(leg_length, leg_width, leg_height, centered=(True, True, False))
right_leg = right_leg.translate((leg_offset_x, 0, 0))
# Both legs start at the bottom of the tabletop
legs = left_leg.union(right_leg).translate((0, 0, table_height))
# Combine tabletop and legs into one solid
result = tabletop.union(legs)
result.val().exportStl("MCTS_with_Const.stl")