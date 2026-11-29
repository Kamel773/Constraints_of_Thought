import cadquery as cq
result = cq.Workplane("XY").box(0.416808, 0.033235, 0.75)
result2 = cq.Workplane("YZ").rect(0.211685, 65736).extrude(0.411987).translate((0, 0.033235/2- 0.065736/2 - 0.0065309, 0))
result = result.union(result2)
result.val().exportStl("CoV.stl")