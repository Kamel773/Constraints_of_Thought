import cadquery as cq
result = cq.Workplane().rect(1.5, 0.9).extrude(0.75).faces('>Z').hole(0.225)
result = result.translate((0.075- 0.75, 0, 0))
result.val().exportStl('CTP.stl')