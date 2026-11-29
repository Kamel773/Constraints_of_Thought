import cadquery as cq

drawing = (cq.Workplane('XY')
             .box(1, 0.1, 1.25)
             .faces('>Z').workplane()
             .rect(0.5, 0.1)
             .extrude(-0.075)
             .translate((0.5 - 0.25,0, 0.25)))

drawing.val().exportStl('CoV.stl')