import cadquery as cq

cov = (cq.Workplane("XY").moveTo(0.595715, 0).lineTo(0,0.85714).lineTo(-0.595715, 0).close())
result = cov.extrude(0.1).fillet(0.01)
result = result.faces("<Z").fillet(0.01)
result = result.faces(">Z").fillet(0.01)
result = result.faces("XY").hole(0.047143)
cov = result
result.val().exportStl("CoV.stl")