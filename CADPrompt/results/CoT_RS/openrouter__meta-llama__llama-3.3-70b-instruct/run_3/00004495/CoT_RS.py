from cadquery import cq

cq = cq.Workplane("XY")
result = (cq
           .circle(0.85714/2).extrude(0.75)
           .faces(">Z").shell(-0.535714/2)
           )
result.val().exportStl("CoT_RS.stl")