from cadquery import cq

tot = (cq.Workplane("XY")
       .moveTo(0, 0)
       .lineTo(1.04094, 0)
       .lineTo(1.04094, 0.465517)
       .lineTo(0, 0.465517)
       .close()
       .extrude(0.75)
      )

tot.val().exportStl("ToT.stl")