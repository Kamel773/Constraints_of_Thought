import cadquery as cq
result = cq.Workplane().circle(0.75).extrude(0.381001).faces('>Z').circle(0.030099).cutThruAll()
result.val().exportStl('CTP.stl')