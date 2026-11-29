import cadquery as cq
result = cq.Workplane().cylinder(0.059646 / 2, 0.750036).faces('>Z').fillet(0.001).union(cq.Workplane().moveTo(0, 0).moveTo(-0.750036, 0).cylinder(0.059646 / 4, 3.75018))
result.val().exportStl('CTP.stl')