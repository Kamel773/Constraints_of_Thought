import cadquery as cq
result = cq.Workplane("XY").box(1.5, 1.37143, 78171)
groove = cq.Workplane("XY").rect(0.085714, 78171).extrude(-0.685714, combine=False)
result = result.cut(groove)
result.val().exportStl("CoV.stl")