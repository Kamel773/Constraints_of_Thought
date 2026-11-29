import cadquery as cq
result = cq.Workplane('XY').rect(0.75, 0.75).extrude(0.25).faces('>Z').rect(0.15, 0.15).center(0, 0).cutThruAll()
result.val().exportStl('CTP.stl')