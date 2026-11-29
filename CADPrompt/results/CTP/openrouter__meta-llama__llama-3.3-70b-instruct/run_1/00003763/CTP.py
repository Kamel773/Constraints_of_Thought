import cadquery as cq
result = cq.Workplane().cylinder(0.248985, 0.192096 / 2).union(cq.Workplane().moveTo(0, 0).cylinder(0.220645, 0.13302 / 2).union(cq.Workplane().moveTo(0, 0).cylinder(0.070261, 0.250707 / 2).translate((0, 0, 0.248985 + 0.220645)))).cut(cq.Workplane().cylinder(0.539891, 0.098666 / 2))
result.val().exportStl('CTP.stl')