
from cadquery import cq

# Create the surface of the table
table = cq.Workplane('XY').rect(1.5, 0.32143).extrude(0.064286)

# Create two legs for the table
leg = cq.Workplane('XY').rect(0.064286, 0.32143).extrude(0.47129)

# Position one leg on the left side and the other on the right side of the table
leg1 = leg.translate((-(1.5 - 0.064286) / 3 - 0.064286 / 2, 0, 0))
leg2 = leg.translate(((1.5 - 0.064286) / 3 - 0.064286 / 2, 0, 0))

# Combine the table and the legs
desk = table.union(leg1).union(leg2)

# Save the output
result = desk.val().exportStl('CoT_RS.stl')
