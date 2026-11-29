import cadquery as cq
result = cq.Workplane().rect(0.75, 0.75).extrude(0.00195)
second_object = cq.Workplane().rect(0.281257, 0.0625).extrude(0.00195).translate((0.25, 0, 0))
result = result.union(second_object)
result.val().exportStl('CTP.stl')