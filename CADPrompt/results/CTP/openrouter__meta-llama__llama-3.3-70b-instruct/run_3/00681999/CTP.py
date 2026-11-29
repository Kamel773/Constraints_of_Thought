import cadquery as cq
result = (cq.Workplane()
           .rect(10, 10)
           .extrude(0.25)
           .faces('>Z').cut(cq.Workplane().moveTo(5-0.25/2, 5-0.25/2).rect(0.25, 0.25).extrude(0.3))
           )
result.val().exportStl('CTP.stl')