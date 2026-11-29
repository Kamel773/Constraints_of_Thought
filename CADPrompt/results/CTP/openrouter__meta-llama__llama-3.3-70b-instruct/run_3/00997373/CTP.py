import cadquery as cq
result = (cq.Workplane()
           .rect(1.5, 0.016304)
           .extrude(1.22283)
           .faces('+Z')
           .fillet(0.001)
           .cut(
               cq.Workplane().circle(0.0652175).extrude(1.22283),
               [(0.433378, 0, 0.097826), (0.433378, 0, 0.293478), (0.433378, 0, 0.48913)]
           )
          ).val()
result.exportStl('CTP.stl')