from cadquery import cq

desk = (cq.Workplane("XY")
           .rect(1.5, 0.32143)
           .extrude(0.064286)
      )

leg1 = (cq.Workplane("XY")
         .rect(0.064286, 0.32143)
         .extrude(0.47129)
         .translate(((-1.5+ 0.064286 + (1.5 -2 *0.064286) / 3), 0, 0.064286))
      )

leg2 = (cq.Workplane("XY")
         .rect(0.064286, 0.32143)
         .extrude(0.47129)
         .translate(((1.5- 0.064286 - (1.5 -2 *0.064286) / 3), 0, 0.064286))
      )

result = desk.union(leg1).union(leg2)
result.val().exportStl("CoT.stl")