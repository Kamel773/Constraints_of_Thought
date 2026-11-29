import cadquery as cq
result = cq.Workplane('XY').rect(0.75, 0.21429).extrude(0.21429)
result = result.faces('>Z').hole(cq.Workplane('XY').circle(0.05371/2).extrude(-0.21429), (0.21429/2 - 0.048699, 0.75/2), -0.21429)
result = result.faces('>Z').hole(cq.Workplane('XY').circle(0.05371/2).extrude(-0.21429), (0.21429/2 + 0.048699, 0.75/2), -0.21429)
result.val().exportStl('CTP.stl')