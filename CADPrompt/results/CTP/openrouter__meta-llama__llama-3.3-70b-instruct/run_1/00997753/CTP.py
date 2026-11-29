import cadquery as cq

result = (cq.Workplane('XY')
              .rect(1.5, 1.5)
              .extrude(0.655147)
              .fillet(0.157235))
result = result.faces('>Z').rect(1.44759, 1.44759).cutThruAll()
result = result.translate((0, 0, 0.655147/2))
result.val().exportStl('CTP.stl')