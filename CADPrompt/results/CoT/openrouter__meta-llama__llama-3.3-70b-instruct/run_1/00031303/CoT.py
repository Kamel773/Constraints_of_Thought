from cadquery import cq

tag = (cq.Workplane('XY').rect(0.75, 0.75).extrude(0.16071)
       .faces('>Z').fillet(0.02)
       .cut(cq.Workplane('XY', (0, 0, 0.080355)).circle(0.13393).extrude(0.080355)))

tag.val().exportStl("CoT.stl")