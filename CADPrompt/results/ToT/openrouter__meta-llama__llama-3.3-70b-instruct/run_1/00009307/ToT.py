from cadquery import cq

desk = (cq.Workplane("XY")
          .rect(1.5, 0.32143)
          .extrude(0.064286)
           )

leg = (cq.Workplane("XY")
       .rect(0.064286, 0.32143)
       .extrude(0.47129)
        )

# Position the legs
leg1 = leg.translate((0.5 - (1.5 / 3), 0, 0.064286))
leg2 = leg.translate(((1.5 / 3) - 0.5, 0, 0.064286))

# Combine the table and legs
result = desk.union(leg1).union(leg2)

# Export the result as an STL file
result.val().exportStl("ToT.stl")