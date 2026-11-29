import cadquery as cq
result = cq.Workplane().rect(0.908225, 0.333015).extrude(0.006055)
result = result.faces('<Z').fillet(0.001)
result = result.vertices().rect(0.090822, 90822).extrude(-0.006055)
result = result.cut(cq.Workplane().moveTo(0.090822, 0.090822).rect(0.090822, 90822).extrude(-0.006055))
result = result.cut(cq.Workplane().moveTo(0.242193, 0.090822).rect(0.090822, 90822).extrude(-0.006055))
result = result.cut(cq.Workplane().moveTo(0.090822, 0.817403).rect(0.090822, 90822).extrude(-0.006055))
result = result.cut(cq.Workplane().moveTo(0.242193, 0.817403).rect(0.090822, 90822).extrude(-0.006055))
result.val().exportStl('CTP.stl')