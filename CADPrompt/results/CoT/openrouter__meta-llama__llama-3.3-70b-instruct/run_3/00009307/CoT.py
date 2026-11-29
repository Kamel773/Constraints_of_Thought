from cadquery import cq

desk = (cq.Workplane("XY")
           .rect(1.5, 0.32143)
           .extrude(0.064286)
      )

leg1 = (cq.Workplane("XY")
         .rect(0.064286, 0.32143)
         .extrude(0.47129)
         .translate([(1.5/3)-0.064286/2, -0.32143/2, 0.064286])
      )

leg2 = (cq.Workplane("XY")
         .rect(0.064286, 0.32143)
         .extrude(0.47129)
         .translate([1.5 - (1.5/3) - 0.064286/2, -0.32143/2, 0.064286])
      )

desk = desk.add(leg1).add(leg2)
desk.val().exportStl("CoT.stl")