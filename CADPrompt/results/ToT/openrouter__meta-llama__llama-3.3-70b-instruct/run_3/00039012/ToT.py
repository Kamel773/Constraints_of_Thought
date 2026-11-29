from cadquery import cq

tot = (cq.Workplane("XY")
       .circle(0.35124).extrude(0.75)  # inner circle
       .faces("<Z")
       .circle(0.4125).extrude(-0.01125)  # outer circle
      )

tot.val().exportStl("ToT.stl")