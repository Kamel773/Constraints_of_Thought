from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(0.20312, 0.20312)
       .extrude(0.75)
       .rotate((0, 0, 0), (0, 1, 0), -90))

tot.val().exportStl("ToT.stl")