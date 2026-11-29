import cadquery as cq
result = cq.Workplane('XY').rect(0.75, 0.28043).extrude(0.02045).faces('>Z').rect(0.318403, 0.157741).center((0, 0), (0, 0)).translate((0, 0.021963, 0)).cutThruAll().rotate((1, 0, 0), -90).translate((-0.375, -0.140215, -0.010225))
result.val().exportStl('CTP.stl')