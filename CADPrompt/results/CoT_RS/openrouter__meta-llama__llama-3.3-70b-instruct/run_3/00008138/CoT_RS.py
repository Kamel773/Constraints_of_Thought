from cadquery import cq

cylinder = (cq.Workplane("XY").circle(0.07812 / 2).extrude(0.75).faces(">Z").fillet(0.01).shell(0.015625)).cut(cq.Workplane("XY").circle(0.046741 / 2).extrude(0.75))
result = cylinder.translate((0, 0, 0.75 / 2))
result.val().exportStl("CoT_RS.stl")