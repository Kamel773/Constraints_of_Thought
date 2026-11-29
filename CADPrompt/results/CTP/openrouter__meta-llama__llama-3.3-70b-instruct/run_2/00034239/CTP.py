import cadquery as cq
result = cq.Workplane().rect(1.5, 1.2).extrude(0.15).faces().fillet(0.01).cut(cq.Workplane().circle(0.3375).extrude(0.15)).cut(cq.Workplane().transformed(offset=(Vector(-0.75+0.033, 0, 0))).circle(0.0984).extrude(0.15)).cut(cq.Workplane().transformed(offset=Vector(0.75-0.033, 0, 0)).circle(0.0984).extrude(0.15))
result.val().exportStl('CTP.stl')