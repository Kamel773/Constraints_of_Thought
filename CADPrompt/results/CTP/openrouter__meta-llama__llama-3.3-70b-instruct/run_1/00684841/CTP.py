import cadquery as cq

cq.Workplane = cq.Workplane
result = cq.Workplane('XZ').circle(0.18).extrude(cq.Workplane('XY').rect(0.0075, 0.750037).center(-0.00375, 0).val())
result = result.faces().filter(lambda f: f.Center().z > 0).extrude(-0.18, combine=False)
result = result.cut(cq.Workplane('XZ').circle(0.18).extrude(cq.Workplane('XY').rect(0.0075, 0.750037).center(-0.00375, 0).val()))
result = result.translate((0.180047, -0.375015, 0)).rotate((0, 0, 1), 180)
result.val().exportStl('CTP.stl')