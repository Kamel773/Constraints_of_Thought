import cadquery as cq
result = cq.Workplane('XY').moveTo(-0.00375, 0).circle(0.18).extrude(0.750037)
cut = cq.Workplane('XY').moveTo(-0.00375, 0).circle(0.18).extrude(0.750037).translate((0, 0, -0.75037))
result = result.cut(cut)
result = result.translate((0.180047, -0.37515, 0)).rotate((0, 0, 1), 180)
result.val().exportStl('CTP.stl')