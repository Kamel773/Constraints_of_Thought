from cadquery import cq

d = 0.374906
h = 0.1875

cq_obj = (cq.Workplane("XY")
           .circle(d/2).center(d/2, d*2 - 0.187124)
           .polygon(3, d)
           .combine()
           .extrude(h)
           .translate((0,0,-h/2)))

cq_obj.val().exportStl("CoT.stl")