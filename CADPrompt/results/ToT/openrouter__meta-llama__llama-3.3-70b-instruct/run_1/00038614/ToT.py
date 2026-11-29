from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(1.5, 1.5)
       .extrude(0.00265)
       .faces("<Z")
       .rect(1.5 - 2 * 0.17649, 1.5 - 2 * 0.17649)
       .cutThruAll()
      )

tot.val().exportStl("ToT.stl")