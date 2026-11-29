import cadquery as cq

cov = (cq.Workplane('XY')
              .box(1, 0.1, 1.25)
              .faces('>Z')
              .hole(0.05)
              .translate((0.1, -0.225, 0.25))
              )

cov.val().exportStl('CoV.stl')