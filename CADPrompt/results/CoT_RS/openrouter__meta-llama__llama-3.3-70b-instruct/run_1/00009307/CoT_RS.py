
from cadquery import cq

# Create the table surface
table = (cq.Workplane('XY')
          .rect(1.5, 0.32143)
          .extrude(0.064286))

# Create the legs
leg = (cq.Workplane('XY')
        .rect(0.064286, 0.32143)
        .extrude(0.47129))

# Position the legs
leg1 = leg.translate((0.5 - 0.25, 0, 0))
leg2 = leg.translate((0.5 + 0.25 - 0.064286, 0, 0))

# Combine the table and the legs
desk = table.union(leg1).union(leg2)

# Save the result
desk.val().exportStl('CoT_RS.stl')
   