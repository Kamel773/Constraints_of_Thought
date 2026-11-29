import cadquery as cq
result = (cq.Workplane()
           .rect(1.5, 1.5)
           .extrude(0.00265)
           .faces('>Z').rect(1.5 - 2 * 0.17649, 1.5 - 2 * 0.17649).translate((0.17649, 0.17649))
           .cutThruAll())
result.val().exportStl('CTP.stl')