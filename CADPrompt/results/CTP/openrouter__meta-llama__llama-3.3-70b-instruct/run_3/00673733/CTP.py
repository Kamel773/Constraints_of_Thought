import cadquery as cq
result = cq.Workplane().cylinder(0.1249725, 0.75)
subtracted_cylinder = cq.Workplane().cylinder(0.1249725, 0.75).translate((0, 0, 0.125404))
result = result.cut(subtracted_cylinder)
result = result.translate((0, -0.375, 0))
result.val().exportStl('CTP.stl')