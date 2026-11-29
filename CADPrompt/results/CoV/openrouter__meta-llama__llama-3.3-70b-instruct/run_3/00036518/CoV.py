import cadquery as cq
result = cq.Workplane('XY').cylinder(0.375/2, 0.691189)
result = result.faces('>Z').workplane().split(cq.Workplane('XY').lineTo(0.208765, 0).lineTo(0.208765, -0.375))
result.val().exportStl('CoV.stl')