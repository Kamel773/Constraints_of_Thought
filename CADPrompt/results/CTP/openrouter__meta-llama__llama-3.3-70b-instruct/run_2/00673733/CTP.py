import cadquery as cq
result = cq.Workplane().cylinder(0.249945/2, 0.75)
subtract_shape = cq.Workplane('XY').moveTo(0,0).cylinder(0.249945/2, 0.75).translate((0,0,0.125404))
result = result.cut(subtract_shape)
result = result.translate((0, -0.75/2, 0))
result.val().exportStl('CTP.stl')