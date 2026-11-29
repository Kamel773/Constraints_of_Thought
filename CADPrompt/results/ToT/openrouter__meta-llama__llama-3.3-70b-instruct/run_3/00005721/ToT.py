from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(1.5, 0.73113)
       .extrude(-0.00472)
       .rotate((0,0,1), (0,0,0), 45)
       .val()
       .exportStl("ToT.stl"))