from cadquery import cq

cq = cq
result = (cq.Workplane("XY").circle(0.75).extrude(0.48649)
             .faces(">Z").workplane().circle(0.121621621621622).
             cutThruAll())
result.val().exportStl("ToT.stl")