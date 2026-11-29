import cadquery as cq
# Dimensions
table_length = 1.5
table_width = 0.32143
table_height = 0.064286
leg_length = 0.064286
leg_width = 0.32143
leg_height = 0.47129
# Tabletop
result = cq.Workplane("XY").box(table_length, table_width, table_height, centered=(True, True, False))
# Leg positions (1/3 of table length from each end)
leg_center_offset = (table_length/2) - (table_length/3)
# Legs are centered along Y, start at Z=table_height
left_leg = cq.Workplane("XY").box(leg_length, leg_width, leg_height, centered=(True, True, False)).translate((-leg_center_offset, 0, table_height))
right_leg = cq.Workplane("XY").box(leg_length, leg_width, leg_height, centered=(True, True, False)).translate((leg_center_offset, 0, table_height))
# Combine tabletop and legs
result = result.union(left_leg).union(right_leg)
result.val().exportStl("MCTS_with_Const.stl")