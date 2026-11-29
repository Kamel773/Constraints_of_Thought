from cadquery import cq

cq = cq
result = (cq.Workplane("XY")
           .circle(0.03906).extrude(0.75)
           .faces(">Z")
           .circle(0.02337).cutThruAll()
           .val()
           .translate((0, 0, 0.375))
           )
result.exportStl("ToT.stl")