import cadquery as cq
result = cq.Workplane().rect(0.475652, 0.049547).extrude(0.317101).union(cq.Workplane().rect(0.475652, 0.198188).extrude(0.317101))
result.val().exportStl('CTP.stl')