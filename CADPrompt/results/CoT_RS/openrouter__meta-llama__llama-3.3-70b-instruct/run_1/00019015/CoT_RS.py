from cadquery import cq

cylinder = cq.Workplane('XY').cylinder(0.65929, 0.468766)
prism = cq.Workplane('XY').rect(1.5, 0.1875).extrude(0.075)
assembly = cylinder.union(prism.translate((0, 0, 0.468766)))
result = assembly.val().exportStl("CoT_RS.stl")