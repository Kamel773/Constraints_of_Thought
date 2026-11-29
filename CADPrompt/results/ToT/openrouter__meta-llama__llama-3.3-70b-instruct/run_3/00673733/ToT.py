from cadquery import cq

cq = cq
result = (cq.Workplane("XY").circle(0.1249725).extrude(0.75).translate((0, 0, 0.125404)).union(cq.Workplane("XY").circle(0.1249725).extrude(0.75)))
result = result.faces("<Z").fillet(0.01)
result = result.faces(">Z").fillet(0.01)
final_result = result.cut(cq.Workplane("XY").circle(0.1249725).extrude(0.75).translate((0, 0, 0.125404)))
final_result = final_result.translate((0, -0.375, 0))
final_result.val().exportStl("ToT.stl")