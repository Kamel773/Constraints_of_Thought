import cadquery as cq
length = 1.20302
width = 0.55872
top_thickness = 0.020134
leg_size = 0.060403
leg_height = 0.75
result = cq.Workplane('XY').box(length, width, top_thickness)
x_offset = (length / 2) - (leg_size / 2)
y_offset = (width / 2) - (leg_size / 2)
leg_z = -(top_thickness / 2) - (leg_height / 2)
leg_coords = [
    ( x_offset,  y_offset),
    ( x_offset, -y_offset),
    (-x_offset,  y_offset),
    (-x_offset, -y_offset)
]
for x, y in leg_coords:
    leg = cq.Workplane('XY').center(x, y).transformed(offset=(0, 0, leg_z)).box(leg_size, leg_size, leg_height)
    result = result.union(leg)
result.val().exportStl("MCTS_with_Const.stl")
