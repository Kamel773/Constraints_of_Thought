from cadquery import cq

cq = cq
result = (cq.Workplane("XY")
           .rect(0.20312, 0.20312)
           .extrude(0.75)
           .rotate((0, 1, 0), (0, 0, 0),-90))
result.val().exportStl("ToT.stl")