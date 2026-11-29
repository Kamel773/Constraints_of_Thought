from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(1.04094, 0.465517)
       .extrude(0.75)
      )

tot.val().exportStl("ToT.stl")