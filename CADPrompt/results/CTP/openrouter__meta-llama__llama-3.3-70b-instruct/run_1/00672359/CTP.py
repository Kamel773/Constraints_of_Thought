import cadquery as cq
result = (cq.Workplane('XY')
              .rect(0.32592, 0.32592)
              .extrude(0.023387)
              .faces('>Z')
              .rect(0.32592, 0.32592/2)
              .cutThruAll())
result = result.faces('<Z').workplane().rect(0.32592, 0.32592/2).cutThruAll()
result.val().exportStl('CTP.stl')