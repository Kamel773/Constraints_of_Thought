import cadquery as cq
result = cq.Workplane("XY").cylinder(0.096048, 0.248985)
result = result.union(cq.Workplane("XY").cylinder(6651, 0.220645).translate((0, 0,0.248985)))
result = result.union(cq.Workplane("XY").cylinder(0.1253535, 0.070261).translate((0, 0, 0.46963)))
result = result.cut(cq.Workplane("XY").cylinder(0.049333, 0.539891))
result.val().exportStl("CoV.stl")