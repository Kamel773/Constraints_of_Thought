import cadquery as cq

cq.Workplane = cq.Workplane
result = cq.Workplane('XY').rect(1.5, 0.413793).extrude(0.031034).faces('+Z').fillet(0.025).workplane().rect((1.5 - 1.28276)/2, 0.413793 - 0.31034)
result = result.edges('>Z and abs(X) == {:.4f}'.format((1.5-1.28276)/2)).fillet(0.025).cutThruAll()
result2 = result.workplane().rect((1.5 - 1.28276)/2, 0.413793 - 0.31034)
result2 = result2.edges('>Z and abs(X) == {:.4f}'.format((1.5-1.28276)/2)).fillet(0.025).cutThruAll()
result = result.cut(result2)
result.val().exportStl('CTP.stl')