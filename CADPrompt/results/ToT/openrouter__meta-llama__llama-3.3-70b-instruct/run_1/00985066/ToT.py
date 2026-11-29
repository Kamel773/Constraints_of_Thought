from cadquery import cq

table = (cq.Workplane("XY")
          .rect(0.35, 1.175)
          .extrude(-0.025)
          .faces("<Z")
          .fillet(0.01)
          .edges("|Z")
          .rect(0.05, 0.35)
          .extrude(-0.725)
          .faces("<Z")
          .fillet(0.01)
           )
table.val().exportStl("ToT.stl")