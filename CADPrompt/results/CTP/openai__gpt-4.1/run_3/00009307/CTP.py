import cadquery as cq

table_length = 1.5
table_width = 0.32143
table_height = 0.064286
leg_length = 0.064286
leg_width = 0.32143
leg_height = 0.47129

tabletop = cq.Workplane('XY').box(table_length, table_width, table_height).translate((0, 0, table_height/2))
leg1 = cq.Workplane('XY').box(leg_length, leg_width, leg_height).translate((table_length/3-table_length/2, 0, -leg_height/2))
leg2 = cq.Workplane('XY').box(leg_length, leg_width, leg_height).translate((-table_length/3+table_length/2, 0, -leg_height/2))

result = cq.Compound.makeCompound([tabletop.val(), leg1.val(), leg2.val()])

# The error was: 'Compound' object has no attribute 'val'.
# The correct way is to call exportStl directly on the Compound object.
result.exportStl('CTP.stl')