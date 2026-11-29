import cadquery as cq

result = cq.Workplane('XZ').moveTo(0, 0.18).threePointArc((0.18,0), (0,0.18), (0, 0.36)).close().extrude(cq.Workplane('XY').rect(0.0075, 0.750037).val().center(-0.00375, 0))
result = result.cut(cq.Workplane('XZ').moveTo(0, 0.179).threePointArc((0.179,0), (0,0.179), (0, 0.358)).close().extrude(cq.Workplane('XY').rect(0.0075, 0.750037).val().center(-0.00375, 0)))
result = result.translate((0.180047, -0.37515, 0)).rotate((0, 0, 1), 180)
result.val().exportStl('CoV.stl')