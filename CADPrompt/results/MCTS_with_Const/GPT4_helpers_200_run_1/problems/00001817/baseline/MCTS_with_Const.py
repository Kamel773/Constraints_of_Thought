import cadquery as cq
# Table top dimensions
length = 1.20302
width = 0.55872
top_thickness = 0.020134
# Leg dimensions
leg_size = 0.060403
leg_height = 0.75
# Table top (centered at (0,0, top_thickness/2))
table_top = cq.Workplane('XY').box(length, width, top_thickness)
# Compute leg positions (from outer corners, so legs are flush with tabletop edges)
x_leg = (length/2) - (leg_size/2)
y_leg = (width/2) - (leg_size/2)
z_leg = - (top_thickness/2) - (leg_height/2)
# Four corner positions
leg_positions = [
    ( x_leg,  y_leg),
    ( x_leg, -y_leg),
    (-x_leg,  y_leg),
    (-x_leg, -y_leg)
]
legs = cq.Workplane('XY')
for x, y in leg_positions:
    legs = legs.union(
        cq.Workplane('XY').transformed(offset=(x, y, z_leg))
        .box(leg_size, leg_size, leg_height)
    )
# Combine tabletop and legs
result = table_top.union(legs)
result.val().exportStl("MCTS_with_Const.stl")