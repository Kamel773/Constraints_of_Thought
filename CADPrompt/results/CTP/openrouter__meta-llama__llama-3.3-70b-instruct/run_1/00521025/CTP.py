import cadquery as cq
result = cq.Workplane('XY').rect(1, 0.1).extrude(1.25).faces('>Z').rect(0.5, 0.1).extrude(-0.075).translate((0, 0, 0.25)).cut(cq.Workplane('XY').rect(1, 0.1).extrude(1.25))
result = result.translate((0.5, 0, 0.5))
result.val().exportStl('CTP.stl')