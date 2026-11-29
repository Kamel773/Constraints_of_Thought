import cadquery as cq

table_length = 1.5
table_width = 0.32143
table_thickness = 0.064286
leg_length = 0.064286
leg_width = 0.32143
leg_height = 0.47129
leg_offset_from_end = table_length / 3
result = cq.Workplane("XY").box(table_length, table_width, table_thickness)
leg_z = -0.5 * table_thickness - 0.5 * leg_height
left_leg_x = -0.5 * table_length + leg_offset_from_end
right_leg_x = 0.5 * table_length - leg_offset_from_end
leg_y = 0
left_leg = cq.Workplane("XY").transformed(offset=(left_leg_x, leg_y, leg_z)).box(leg_length, leg_width, leg_height)
right_leg = cq.Workplane("XY").transformed(offset=(right_leg_x, leg_y, leg_z)).box(leg_length, leg_width, leg_height)
result = result.union(left_leg).union(right_leg)
result.val().exportStl("MCTS_with_Const.stl")