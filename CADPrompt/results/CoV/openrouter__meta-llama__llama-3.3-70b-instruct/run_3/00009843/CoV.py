import cadquery as cq
result = cq.Workplane("XY").box(1.40217, 0.062517,0.75)
result = result.union(cq.Workplane("XY").box(1.27174, 0.06, 0.75).translate((0, 0,0.75)))
trap_base =1.33696
trap_top = 1.2
result = result.union(cq.Workplane("XY").rect(trap_base/2, 0.075).extrude(0.75).translate((0, 0, 1.5)))
result = result.union(cq.Workplane("XY").rect(trap_top/2, 0.075).extrude(0.75).translate((0, 0, 2.25)))
result.val().exportStl("CoV.stl")