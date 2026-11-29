import cadquery as cq

cq.Workplane('XZ')
.move_to(-0.00375, 0)
.circle(0.18, 90)
.extrude untilFirst([cq.Workplane('XY').moveTo(-0.00375, 0).rect(0.0075, 0.750037).val()])
.cut(cq.Workplane('XZ').moveTo(-0.00375, 0).circle(0.18, 90).extrude(untilFirst([cq.Workplane('XY').moveTo(-0.00375, 0).rect(0.0075, 0.750037).val().translate((0.180047, -0.375015, 0)).rotate((0, 0, 1), 180)])))
.val().exportStl("CTP.stl")