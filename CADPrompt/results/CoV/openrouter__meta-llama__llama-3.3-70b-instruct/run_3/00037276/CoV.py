import cadquery as cq
result = cq.Workplane("XY").moveTo(0, 0).circle(0.485133/2)
result = result.moveTo(0.993343- 0.485133/2 -0.157385/2, 0).circle(0.157385/2)
result = result.add(cq.Workplane("XY").moveTo(0, 0).lineTo(0.993343- 0.485133/2 - 0.157385/2, 0))
result = result.extrude(0.243343)
result.val().exportStl("CoV.stl")