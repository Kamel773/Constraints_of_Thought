from cadquery import cq

cq = cq
result = (cq.Workplane("XY")
           .rect(1.49593, 0.589754)
           .workplane(offset=0.382114, invert=True)
           .rect(0.910569, 0.589754)
           .loft(combine=True)
           .translate((0.026423, 0))
           .val()
           .exportStl("ToT.stl"))