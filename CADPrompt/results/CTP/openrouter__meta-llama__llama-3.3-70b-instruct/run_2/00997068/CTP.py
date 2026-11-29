import cadquery as cq
result = cq.Workplane('XY').rect(0.74801, 0.00875).extrude(0.03125).faces('>Z').rect(0.1625, 0.0125).cutThruAll()
result.val().exportStl('CTP.stl')