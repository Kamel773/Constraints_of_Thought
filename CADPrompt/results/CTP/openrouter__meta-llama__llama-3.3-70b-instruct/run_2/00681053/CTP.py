import cadquery as cq
result = cq.Workplane('XY').rect(0.46077, 0.75).extrude(0.048077).union(cq.Workplane('XY').rect(0.46077, 0.75).rotate(cq.Vector(0, 0, 0), cq.Vector(0, 0, 1), 120).extrude(0.048077))
result.val().exportStl('CTP.stl')