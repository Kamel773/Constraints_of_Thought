import cadquery as cq

# Define dimensions
table_length = 1.5
table_width = 0.32143
table_height = 0.064286
leg_length = 0.064286
leg_width = 0.32143
leg_height = 0.47129

# Create tabletop and legs
tabletop = cq.Workplane('XY').box(table_length, table_width, table_height).translate((0, 0, leg_height + table_height / 2))
left_leg = cq.Workplane('XY').box(leg_length, leg_width, leg_height).translate((-(table_length / 2) + (table_length / 3), 0, leg_height / 2))
right_leg = cq.Workplane('XY').box(leg_length, leg_width, leg_height).translate(((table_length / 2) - (table_length / 3), 0, leg_height / 2))

# Combine parts into a single compound
result = cq.Compound.makeCompound([tabletop.val(), left_leg.val(), right_leg.val()])

# Export to STL
result.exportStl('CTP.stl')