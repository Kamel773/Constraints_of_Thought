import cadquery as cq
result = cq.Workplane("XY").box(0.337772, 0.75, 0.021792)
result = result.faces("<Z").workplane().rect(0.301444, 0.713684).cutThruAll()
result = result.faces("<Z").workplane().rect(0.301444, 0.713684)
result = result.extrude(0.01)
result.val().exportStl("CoV.stl")