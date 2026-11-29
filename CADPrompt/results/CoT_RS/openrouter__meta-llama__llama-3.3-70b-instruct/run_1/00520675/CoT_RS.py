from cadquery import cq

cylinder = (cq.Workplane("XY").circle(0.75).extrude(0.6))
shelled_cylinder = cylinder.faces(">Z").shell(-0.075)
final_cylinder = shelled_cylinder.translate((0, 0, -0.3))
result = final_cylinder.val().exportStl("CoT_RS.stl")