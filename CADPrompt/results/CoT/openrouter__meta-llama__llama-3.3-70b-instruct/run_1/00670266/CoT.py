from cadquery import cq

tag = (cq.Workplane("XY")
          .rect(1.08869, 0.870954)
          .fillet(0.217746)
          .extrude(0.108869)
          .faces('>Z')
          .workplane(centerOption="CenterOfMass")
          .circle(0.195965 / 2).cutThruAll()
          .translate((0.228625, 0))
          )

tag.val().exportStl("CoT.stl")