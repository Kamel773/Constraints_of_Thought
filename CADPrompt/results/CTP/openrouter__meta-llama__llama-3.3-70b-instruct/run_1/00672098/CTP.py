import cadquery as cq
result = cq.Workplane('XY').rect(0.337772, 0.75).extrude(0.021792).faces('>Z').rect(0.301352, 0.71368).cutThruAll()
result = result.faces('>Z').rect(0.301352, 0.71368).cutThruAll()
result.val().exportStl('CTP.stl')