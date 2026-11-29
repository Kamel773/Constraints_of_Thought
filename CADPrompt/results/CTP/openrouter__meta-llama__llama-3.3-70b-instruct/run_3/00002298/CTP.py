import cadquery as cq
result = cq.Workplane('XY').rect(0.75, 0.28043).extrude(2045).faces('>Z').rect(0.318403,0.157741).cutThruAll().translate((0, 0.021963, 0)).rotate(cq.Vector(1, 0, 0), -90)
result.val().exportStl('CTP.stl')