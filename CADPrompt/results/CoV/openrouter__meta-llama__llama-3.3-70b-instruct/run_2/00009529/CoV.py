import cadquery as cq
result = cq.Workplane("XY").box(1.5, 0.55102, 0.08347)
result = result.union(cq.Workplane("XY").transformed(offset=(0.75, 0, 0)).box(0.438776, 0.438776, 0.280162))
result = result.union(cq.Workplane("XY").transformed(offset=(-0.75, 0, 0)).box(0.331633, 0.331633, 0.127551))
result.val().exportStl("CoV.stl")