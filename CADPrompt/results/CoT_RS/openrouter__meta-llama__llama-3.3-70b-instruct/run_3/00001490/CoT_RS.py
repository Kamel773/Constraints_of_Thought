from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.75).extrude(0.48649)
              .faces(">Z").hole(0.121621621621622)
              )

cylinder.val().exportStl("CoT_RS.stl")