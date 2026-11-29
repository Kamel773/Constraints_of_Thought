from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(0.495408, 0.744939)
       .workplane(offset=0.233091, invert=True)
       .rect(0.148743, 0.744939)
       .loft(combine=True)
       .val()
       .exportStl("ToT.stl")
)