import cadquery as cq
result = (cq.Workplane()
             .rect(0.334211, 0.668421)
             .extrude(0.668421)
             .faces('>Z').cut(cq.Workplane()
                  .circle(0.13125)
                  .translate((0.167, 0.537))
                  .extrude(0.668421)))
result.val().exportStl('CTP.stl')