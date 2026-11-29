import cadquery as cq

drawing = (cq.Workplane("XY")
              .rect(1.5, 1.5)
              .extrude(0.655147))
result = (drawing
           .faces("<Z").workplane()
           .rect(1.2, 1.2)
           .cutBlind(-0.655147))
result = result.fillet(0.157235)
result = result.translate((0,0, 0.655147/2))
result.val().exportStl("CoV.stl")