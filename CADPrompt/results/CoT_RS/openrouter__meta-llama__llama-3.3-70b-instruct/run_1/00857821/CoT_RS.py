from cadquery import cq

d = 0.374906
h = 0.1875

cq_shape = (cq.Workplane('XY')
              .circle(d/2).center(d/2, d*2 - 0.187124)
              .polygon(4, d/2)
              .combine()
              .extrude(h)
              .translate((0,0,h/2)))

cq_shape.val().exportStl('CoT_RS.stl')