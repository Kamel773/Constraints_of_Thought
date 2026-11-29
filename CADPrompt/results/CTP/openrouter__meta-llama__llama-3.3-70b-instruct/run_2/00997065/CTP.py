import cadquery as cq

result = (cq.Workplane('XY')
              .rect(1.1056, 1.22951)
              .faces('>Z')
              .fillet(0.1)
              .workplane(offset=0.1)
              .rect(1.76342, 0.368852)
              .workplane(offset=-0.368852)
              .rect(1.76342, 0.368852)
              .combine()
              .extrude(0.122951)
              .val())
result.exportStl('CTP.stl')