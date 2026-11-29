import cadquery as cq
result = cq.Workplane("XY").rect(0.75, 0.3)
result = result.faces("<Z").fillet(0.05)
result = result.extrude(0.15)
result = result.faces(">Z").fillet(0.05)
result.val().exportStl("CoV.stl")