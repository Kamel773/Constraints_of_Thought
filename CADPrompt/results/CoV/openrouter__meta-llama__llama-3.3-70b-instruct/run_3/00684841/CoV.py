import cadquery as cq

circle = cq.Workplane('XZ').circle(0.18)
result = circle.extrude(cq.Workplane('XY').rect(0.0075, 0.750037).val())
result = result.translate((-0.00375,0,0))

circle2 = cq.Workplane('XZ').circle(0.179)
result2 = circle2.extrude(cq.Workplane('XY').rect(0.0075, 0.750037).val())
result2 = result2.translate((-0.00375, 0, 0))

result = result.cut(result2)
result = result.translate((0.180047, -0.37515, 0)).rotate((0, 0, 1), 180)
result.val().exportStl('CoV.stl')