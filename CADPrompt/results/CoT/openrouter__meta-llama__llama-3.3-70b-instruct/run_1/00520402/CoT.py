from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.0392875).extrude(0.75)
              .faces(">Z").shell(-0.029159))

cut = (cq.Workplane("XY")
         .circle(0.039327).extrude(0.75)
         .faces(">Z").split(cylinder)
         .vals()[0]
         .rotate((0,0,1), (0,0,0), 90)
         .translate((0,0,0.375)))

result = cylinder.cut(cut)
result.val().exportStl("CoT.stl")