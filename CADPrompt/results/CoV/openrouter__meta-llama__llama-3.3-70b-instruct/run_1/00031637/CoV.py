import cadquery as cq
result = cq.Workplane("XY").box(1.05964, 0.56859, 0.26362)
result = result.faces(">X").workplane().rect(0.206758, 0.56859).extrude(0.186082)
result = result.faces(">X").workplane().rect(0.206758, 0.56859).cutThruAll()
result.val().exportStl("CoV.stl")