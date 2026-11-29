from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(0.02812, 0.02812)
       .extrude(0.75))

tot.val().exportStl("ToT.stl")