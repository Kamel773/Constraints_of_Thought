import cadquery as cq
# Table top dimensions
length = 1.20302
width = 0.55872
top_thickness = 0.020134
# Leg dimensions
leg_side = 0.060403
leg_height = 0.75
# Create table top centered at (0,0,0) (bottom at z= -top_thickness/2)
table_top = cq.Workplane("XY").box(length, width, top_thickness)
# Calculate positions for legs (with legs aligned to the corners and their top faces flush with bottom of table top)
leg_offset_x = (length/2) - (leg_side/2)
leg_offset_y = (width/2) - (leg_side/2)
leg_z = -(top_thickness/2) - (leg_height/2)
# Create one leg
leg = cq.Workplane("XY").box(leg_side, leg_side, leg_height)
# Positions for four corners
leg_positions = [
    ( leg_offset_x,  leg_offset_y),
    (-leg_offset_x,  leg_offset_y),
    (-leg_offset_x, -leg_offset_y),
    ( leg_offset_x, -leg_offset_y)
]
# Add all four legs to the table top
result = table_top
for x, y in leg_positions:
    result = result.union(leg.translate((x, y, leg_z)))
result.val().exportStl("MCTS_with_CoT.stl")