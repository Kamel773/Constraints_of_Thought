from cadquery import cq

tag = (cq.Workplane('XY')
       .rect(0.75,0.75)
       .edges('<<').fillet(0.375)
       .wires()
       .toPending()
       .extrude(0.16071)
       .faces('>>').fillet(0.1339285)
       .cut((cq.Workplane('XY')
            .circle(0.1339285).extrude(0.16071))
       )

# Export the result as an STL file
result = tag.val()
result.exportStl("CoT_RS.stl")