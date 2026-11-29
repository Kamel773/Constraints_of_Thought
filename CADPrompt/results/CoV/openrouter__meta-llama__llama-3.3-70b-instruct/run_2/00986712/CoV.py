import cadquery as cq

drawing = (cq.Workplane('XY')
             .rect(0.875, 0.15).extrude(1.5)
             .edges('|Z').fillet(0.025)
             )

drawing = (drawing.faces('<Z').workplane()
               .hole(0.03, 0.639071+0.15/2, 0.875-2*0.639071-0.03)
               .hole(0.03, 0.639071+0.15/2, 0.875-0.639071)
               )

drawing.val().exportStl('CoV.stl')