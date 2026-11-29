from cadquery import cq

cylinder = (cq.Workplane("XY").circle(0.0392875).extrude(0.75).faces("<Z").fillet(0.001))
cutout = (cq.Workplane("XY").moveTo(0,-0.039327).circle(0.039327).extrude(0.75))
result = cylinder.cut(cutout)
result.val().exportStl("CoT_RS.stl")