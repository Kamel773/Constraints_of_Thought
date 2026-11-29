import cadquery as cq
# Table top dimensions
table_length = 1.20302
table_width = 0.55872
table_thickness = 0.020134
# Leg dimensions
leg_side = 0.060403
leg_height = 0.75
# Create table top (centered at origin)
result = cq.Workplane('XY').box(table_length, table_width, table_thickness)
# Calculate leg positions (offset so legs are at corners, flush with tabletop bottom)
x_offset = (table_length/2) - (leg_side/2)
y_offset = (table_width/2) - (leg_side/2)
z_leg = -(table_thickness/2) - (leg_height/2)
leg_positions = [
    ( x_offset,  y_offset),
    (-x_offset,  y_offset),
    (-x_offset, -y_offset),
    ( x_offset, -y_offset)
]
for x, y in leg_positions:
    leg = cq.Workplane('XY').center(x, y).transformed(offset=(0,0,z_leg)).box(leg_side, leg_side, leg_height)
    result = result.union(leg)
result.val().exportStl("MCTS_with_Const.stl")
