import cadquery as cq

table_length = 1.20302
table_width = 0.55872
table_top_height = 0.020134
leg_length = 0.060403
leg_width = 0.060403
leg_height = 0.75

top = cq.Workplane('XY').box(table_length, table_width, table_top_height, centered=(True, True, False)).translate((0, 0, 0))
l_x = table_length / 2 - leg_length / 2
l_y = table_width / 2 - leg_width / 2

legs = [
    cq.Workplane('XY').box(leg_length, leg_width, leg_height, centered=(True, True, False)).translate((sx * l_x, sy * l_y, -leg_height))
    for sx in (1, -1) for sy in (1, -1)
]

# Combine all solids into one workplane
assembly = top.union(legs[0]).union(legs[1]).union(legs[2]).union(legs[3])
assembly.val().exportStl('CTP.stl')