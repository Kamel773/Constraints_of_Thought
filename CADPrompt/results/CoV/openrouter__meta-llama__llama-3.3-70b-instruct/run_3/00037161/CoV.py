import cadquery as cq
result = cq.Workplane("XY").box(1.5, 1.5, 0.0255) - cq.Workplane("XY").rect(0.12, 0.24).center(0.06, 0.12).extrude(0.0255)
result.val().exportStl("CoV.stl")