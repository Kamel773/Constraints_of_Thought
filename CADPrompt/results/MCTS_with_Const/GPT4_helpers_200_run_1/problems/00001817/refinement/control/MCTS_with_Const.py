import cadquery as cq
length = 1.20302
width = 0.55872
top_thickness = 0.020134
leg_size = 0.060403
leg_height = 0.75
table_top = cq.Workplane('XY').box(length, width, top_thickness)
x_leg = (length / 2) - (leg_size / 2)
y_leg = (width / 2) - (leg_size / 2)
z_leg = - (top_thickness / 2) - (leg_height / 2)
leg_positions = [
    ( x_leg,  y_leg),
    ( x_leg, -y_leg),
    (-x_leg,  y_leg),
    (-x_leg, -y_leg)
]
legs = cq.Workplane('XY')
for x, y in leg_positions:
    legs = legs.union(
        cq.Workplane('XY').transformed(offset=(x, y, z_leg)).box(leg_size, leg_size, leg_height)
    )
result = table_top.union(legs)
result.val().exportStl("MCTS_with_Const.stl")