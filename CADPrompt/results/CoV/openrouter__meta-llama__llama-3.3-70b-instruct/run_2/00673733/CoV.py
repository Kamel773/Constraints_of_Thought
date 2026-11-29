import cadquery as cq
result = cq.Workplane('XY').cylinder(0.249945/2, 0.75).cut(cq.Workplane('XY').cylinder(0.249945/2, 0.75).translate((0,0,0.125404)))
result = result.translate((0, -0.75/2, 0))
result.val().exportStl('CoV.stl')