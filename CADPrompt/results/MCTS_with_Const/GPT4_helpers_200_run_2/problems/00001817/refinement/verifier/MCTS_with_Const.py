import cadquery as cq
# Table top dimensions
table_length = 1.20302
table_width = 0.55872
table_thickness = 0.020134
# Leg dimensions
leg_side = 0.060403
leg_height = 0.75
# Create table top
result = cq.Workplane('XY').box(table_length, table_width, table_thickness)
# Calculate leg positions (legs flush at outer corners, outer faces flush with tabletop)
x_offset = (table_length/2) - (leg_side/2)
y_offset = (table_width/2) - (leg_side/2)
z_leg_bottom = -(table_thickness/2) - (leg_height/2)
# Place all four legs
for x_sign in [1, -1]:
    for y_sign in [1, -1]:
        x = x_sign * x_offset
        y = y_sign * y_offset
        # Position at the bottom of the tabletop
        leg = cq.Workplane('XY').center(x, y).transformed(offset=(0,0,z_leg_bottom)).box(leg_side, leg_side, leg_height)
        result = result.union(leg)
result.val().exportStl("MCTS_with_Const.stl")
