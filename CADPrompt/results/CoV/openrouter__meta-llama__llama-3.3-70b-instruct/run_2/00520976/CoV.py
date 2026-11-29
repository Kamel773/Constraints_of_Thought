import cadquery as cq
result = cq.Workplane('XY').box(0.75, 0.75,0.25)
result = result.cut(cq.Workplane('XY').translate((0.75-0.15, 0.75-0.15, 0)).box(0.15, 0.15,0.5))
result.val().exportStl('CoV.stl')