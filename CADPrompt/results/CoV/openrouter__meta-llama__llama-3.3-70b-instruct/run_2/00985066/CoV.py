import cadquery as cq
result = (cq.Workplane("XY").rect(0.05, 0.35).extrude(0.725) + cq.Workplane("XY").rect(1.175, 0.35).extrude(0.025).translate((-(1.175-0.05)/2, 0, 0.725)))
result.val().exportStl("CoV.stl")