import cadquery as cq

cq.Workplane = cq.Workplane
result = (cq.Workplane("XY").rect(0.75, 0.5)
       .union(cq.Workplane("XY").rect(0.5, 0.5).translate((0.25,0, 0)))
       .union(cq.Workplane("XY").rect(0.25, 0.5).translate((0.5, 0,0))))
result = result.extrude(0.25).translate((0.375,0.25,-0.020659))
result.val().exportStl("CoV.stl")