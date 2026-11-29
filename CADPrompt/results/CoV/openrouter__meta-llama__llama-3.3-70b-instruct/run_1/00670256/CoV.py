import cadquery as cq
result = cq.Workplane("XY").rect(0.1875, 0.1875).extrude(0.75) - cq.Workplane("XY").rect(0.1875 - 2*0.014063, 0.1875 - 2*0.014063).extrude(0.75)
result = result.rotate((1, 0, 0), (0, 0, 0), 90)
result.val().exportStl("CoV.stl")