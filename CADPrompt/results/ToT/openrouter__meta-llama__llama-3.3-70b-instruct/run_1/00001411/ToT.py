from cadquery import cq

cq = cq
result = (cq.Workplane("XY").circle(0.014425).extrude(1.5))
result.val().exportStl("ToT.stl")