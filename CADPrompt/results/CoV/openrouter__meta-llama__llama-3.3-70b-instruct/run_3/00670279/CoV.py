import cadquery as cq
result = cq.Workplane("XY").circle(0.75).extrude(0.26068).faces("<Z").circle(0.01).cutThruAll()
result.val().exportStl("CoV.stl")