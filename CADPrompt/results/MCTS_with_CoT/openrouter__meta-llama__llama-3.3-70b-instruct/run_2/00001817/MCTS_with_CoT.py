import cadquery as cq
# Create a rectangular table top with the specified dimensions
table_top_length = 1.2302
table_top_width = 0.55872
table_top_height = 0.020134
table_top = cq.Workplane('XY').rect(table_top_length, table_top_width).extrude(-table_top_height)
# Create four legs, each being a long extruded square with the specified dimensions
leg_length =0.06403
leg_width =0.060403
leg_height = 0.75
leg = cq.Workplane('XY').rect(leg_length, leg_width).extrude(-leg_height)
# Position the four legs at each corner of the table top
leg1 = leg.translate((table_top_length/2 - leg_length/2, table_top_width/2 - leg_width/2, -table_top_height - leg_height))
leg2 = leg.translate((table_top_length/2 - leg_length/2, -table_top_width/2 + leg_width/2, -table_top_height - leg_height))
leg3 = leg.translate((-table_top_length/2 + leg_length/2, table_top_width/2 - leg_width/2, -table_top_height - leg_height))
leg4 = leg.translate((-table_top_length/2 + leg_length/2, -table_top_width/2 + leg_width/2, -table_top_height - leg_height))
# Combine all parts into one solid
result = table_top.union(leg1).union(leg2).union(leg3).union(leg4)
result.val().exportStl("MCTS_with_CoT.stl")