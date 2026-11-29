import cadquery as cq

drawing = (cq.Workplane("XY").rect(0.448905, 0.75).faces("+Z").rect(0.328467, 0.229927).cutThruAll().vertices().fillet(0.01))
result = drawing.faces("+Z").rect(0.328467, 0.229927).cutThruAll().vertices().fillet(0.01)
result = result.extrude(0.136861)
result.val().exportStl("CoV.stl")