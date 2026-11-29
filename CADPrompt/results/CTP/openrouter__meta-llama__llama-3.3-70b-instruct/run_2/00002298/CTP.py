import cadquery as cq
result = cq.Workplane().rect(0.75, 0.28043).extrude(0.02045).faces('>Z').workplane().rect(0.318403, 0.157741).center((0.75/2, 0.28043/2 + 0.021963)).cutThruAll()
result = result.rotate((1,0,0), -90)
result.val().exportStl('CTP.stl')