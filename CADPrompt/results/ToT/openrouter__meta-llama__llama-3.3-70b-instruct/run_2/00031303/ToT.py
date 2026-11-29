from cadquery import cq

tag = (cq.Workplane("XY")
      .rect(0.75, 0.75)
      .extrude(0.16071)
      .faces(">Z")
      .fillet(0.125)
      .faces(">Z")
      .hole(0.13393)
      )

tag.val().exportStl("ToT.stl")