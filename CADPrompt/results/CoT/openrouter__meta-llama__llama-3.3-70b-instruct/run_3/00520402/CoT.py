from cadquery import cq

cylinder = (cq.Workplane("XY")
             .circle(0.0392875).extrude(0.75)
             .faces(">Z").shell(-0.029159))

semi_circular_cut = (cq.Workplane("XY")
                         .circle(0.039327).extrude(0.75)
                         .faces(">Z").fillet(0.01)
                         .translate((0, 0, 0.375))
                         .rotate((0, 0, 0), (0, 0, 1), 90))

result = cylinder.cut(semi_circular_cut)
result.val().exportStl("CoT.stl")