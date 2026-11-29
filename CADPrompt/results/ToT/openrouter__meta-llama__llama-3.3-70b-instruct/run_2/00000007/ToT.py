from cadquery import cq

tot = (cq.Workplane("XY")
       .circle(0.75).extrude(0.20923)
       .val()
       .exportStl("ToT.stl"))