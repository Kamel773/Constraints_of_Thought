import cadquery as cq
result = cq.Workplane().circle(0.485133/2).translate((0.993343- 0.485133/2 - 0.157385/2, 0)).circle(0.157385/2)
result = result.extrude(0.243343)
result.val().exportStl('CTP.stl')