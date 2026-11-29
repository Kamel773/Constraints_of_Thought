import cadquery as cq

result = cq.Workplane("XY").rect(0.043025, 0.985934).extrude(-1.39258)
result.val().exportStl("CoV.stl")