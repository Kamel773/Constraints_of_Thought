from cadquery import cq

cq = cq
result = (cq.Workplane("XY")
           .rect(0.61135, 0.36026)
           .extrude(0.33843)
           )
ToT = result.val()
ToT.exportStl("ToT.stl")