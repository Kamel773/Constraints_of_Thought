import cadquery as cq
result = (cq.Workplane()
           .rect(1.11043, 0.55953)
           .extrude(0.625913)
           .union(cq.Workplane()
                  .rect(1.27908, 0.619642)
                  .extrude(0.75)
                  .translate((0.16865, 0, 0)))).val()
result.exportStl("CTP.stl")