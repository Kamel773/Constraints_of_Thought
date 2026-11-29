import cadquery as cq
result = cq.Workplane('XY').circle(0.988192 / 2).extrude(0.75).faces('>Z').wires().toPending().hole(0.79436 / 2, 8)
result.val().exportStl('CTP.stl')