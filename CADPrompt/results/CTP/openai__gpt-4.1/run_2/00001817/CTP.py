import cadquery as cq

table_length = 1.20302
table_width = 0.55872
table_top_thickness = 0.020134
leg_width = 0.060403
leg_length = 0.060403
leg_height = 0.75

tabletop = cq.Workplane('XY').box(table_length, table_width, table_top_thickness, centered=(True, True, False)).translate((0,0,0))
leg1 = cq.Workplane('XY').box(leg_length, leg_width, leg_height, centered=(True,True,True)).translate((-(table_length/2 - leg_length/2), -(table_width/2 - leg_width/2), -leg_height/2))
leg2 = cq.Workplane('XY').box(leg_length, leg_width, leg_height, centered=(True,True,True)).translate(((table_length/2 - leg_length/2), -(table_width/2 - leg_width/2), -leg_height/2))
leg3 = cq.Workplane('XY').box(leg_length, leg_width, leg_height, centered=(True,True,True)).translate((-(table_length/2 - leg_length/2), (table_width/2 - leg_width/2), -leg_height/2))
leg4 = cq.Workplane('XY').box(leg_length, leg_width, leg_height, centered=(True,True,True)).translate(((table_length/2 - leg_length/2), (table_width/2 - leg_width/2), -leg_height/2))

result = cq.Compound.makeCompound([tabletop.val(), leg1.val(), leg2.val(), leg3.val(), leg4.val()])

# The fix: Compound has exportStl, not .val().exportStl
result.exportStl('CTP.stl')