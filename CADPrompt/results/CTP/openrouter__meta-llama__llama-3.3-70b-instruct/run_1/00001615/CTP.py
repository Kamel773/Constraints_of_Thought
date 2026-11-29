import cadquery as cq
result = cq.Workplane().cylinder(0.3, 1.5).faces('>Z').rect(0.6, 0.235).center(0, 0).cutThruAll()
result.val().exportStl('CTP.stl')