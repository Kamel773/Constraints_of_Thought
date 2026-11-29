import cadquery as cq
result = cq.Workplane().cylinder(0.1875, 0.691189).faces('>Z').workplane().rect(0.208765, 0.375).extrude(-0.691189)
result = result.rotate((0, 0, 1), (0, 0, 0), 30)
result.val().exportStl('CTP.stl')