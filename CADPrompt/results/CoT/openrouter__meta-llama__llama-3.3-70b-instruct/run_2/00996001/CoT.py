
from cadquery import cq

# Create a new CadQuery assembly
table = cq.Workplane('XY')

# Create a U-shaped sketch
table = table.rect(0.083333, 0.083333) 
        .extrude(0.475) 
        .faces('>Z').fillet(0.01)

# Create upright columns
upright_column1 = table.workplane(offset=-0.083333/2 - 0.416667/2, inverse=True).rect(0.416667, 0.083333).extrude(0.475)
upright_column2 = table.workplane(offset=0.083333/2 + 0.416667/2, inverse=True).rect(0.416667, 0.083333).extrude(0.475)

# Combine all parts
table = table.union(upright_column1)
table = table.union(upright_column2)

# Create a small circular hole
hole = table.faces('>Z').workplane().circle(0.1375/2).extrude(-0.01)

# Subtract the hole
table = table.cut(hole)

# Save as STL
table.val().exportStl('CoT.stl')
