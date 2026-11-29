import cadquery as cq

result = (cq.Workplane('XY')
              .rect(0.042, 0.0018)
              .faces('>Z').workplane()
              .rect(0.021, 0.021, center=True)
              .faces('<Z').workplane()
              .rect(0.0192, 0.0192, center=True)
              .extrude(0.84))
result.val().exportStl('CTP.stl')