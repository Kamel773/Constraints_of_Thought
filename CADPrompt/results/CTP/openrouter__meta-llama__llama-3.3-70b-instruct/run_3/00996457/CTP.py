import cadquery as cq

tree = (cq.Workplane('XY')
           .circle(0.489821)
           .circle(0.489821, (0.260308, 0))
           .extrude(0.006808)
          )

cut = (cq.Workplane('XY')
         .circle(0.319623)
         .circle(0.319623, (0.260308, 0))
         .extrude(0.006808)
        )

result = tree.cut(cut)
result.val().exportStl('CTP.stl')