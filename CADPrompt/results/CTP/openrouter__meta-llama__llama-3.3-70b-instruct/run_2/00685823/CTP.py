import cadquery as cq
result = (cq.Workplane("XY").rect(0.668421, 0.334211).faces("<Z").fillet(0.01).vertices().hole(0.13125))
result.val().exportStl("CTP.stl")