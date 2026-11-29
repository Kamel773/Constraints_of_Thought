import cadquery as cq
result = (cq.Workplane('XY')
               .circle(0.374906/2)
               .center(0.374906/2, 0.374906*2 - 0.187124)
               .polyline([(0,0), (0,0.374906), ((0.374906*0.7) + 0.01883 - 0.0001, 0.374906)])
               .extrude(0.1875)
               .translate((0,0,-0.1875/2)))
result.val().exportStl('CTP.stl')