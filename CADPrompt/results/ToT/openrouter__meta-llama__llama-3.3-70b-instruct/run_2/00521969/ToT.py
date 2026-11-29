from cadquery import cq

tot = (cq.Workplane("XY")
     .rect(0.74999, 0.73843)
     .fillet(0.038)
     .extrude(0.11078)
     .val()
      )

tot.exportStl("ToT.stl")