from cadquery import cq

table = (cq.Workplane("XY")
         .rect(1.20302, 0.55872)
         .extrude(0.020134)
      )

leg = (cq.Workplane("XY")
      .rect(0.060403, 0.060403)
      .extrude(0.75)
      )

assembly = (cq.Assembly()
           .add(table)
           .add(leg, loc=cq.Location(cq.Vector(-0.60151, -0.27936, -0.75)))
           .add(leg, loc=cq.Location(cq.Vector(0.60151, -0.27936, -0.75)))
           .add(leg, loc=cq.Location(cq.Vector(-0.60151, 0.27936, -0.75)))
           .add(leg, loc=cq.Location(cq.Vector(0.60151, 0.27936, -0.75)))
             )

result = assembly.val()
result.exportStl("CoT.stl")