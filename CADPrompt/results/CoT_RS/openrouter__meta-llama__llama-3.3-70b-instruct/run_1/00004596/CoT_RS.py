from cadquery import cq

cylinder = (cq.Workplane('XY').circle(0.375).extrude(1.5)
                .faces('>Z').shell(0.03125))

cylinder.val().exportStl('CoT_RS.stl')