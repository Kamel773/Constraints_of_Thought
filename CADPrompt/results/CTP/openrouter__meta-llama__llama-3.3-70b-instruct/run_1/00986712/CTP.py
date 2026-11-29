import cadquery as cq
result = (cq.Workplane("XY").rect(0.875, 0.15).extrude(1.5).fillet(0.25)).faces("<Z").workplane().hole(0.15, 0.875/2-0.15-0.639071).hole(0.15, 0.875/2+0.15-0.639071)
result.val().exportStl("CTP.stl")