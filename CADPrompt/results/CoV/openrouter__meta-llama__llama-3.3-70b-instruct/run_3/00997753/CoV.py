import cadquery as cq

result = cq.Workplane("XY").rect(1.5, 1.5).extrude(0.655147)
result = result.faces("top").workplane().rect(1.44759, 1.44759, centered=True).cutThruAll()
result = result.faces("<Z").fillet(0.1) # changed to fillet the bottom face first
result = result.faces(">Z").fillet(0.1) # then fillet the top face
result = result.translate((0, 0, -0.655147/2))
result.val().exportStl("CoV.stl")