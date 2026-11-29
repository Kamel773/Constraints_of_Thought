import cadquery as cq
result = cq.Workplane("XY").box(1.5, 1.02857, 0.17143)
result = (result.faces(">Z").workplane().moveTo(0.263507, 0.219429).hole(0.095635 /2).moveTo(1.5 - 0.263507, 0.219429).hole(0.095635 / 2).moveTo(0.263507, 1.02857 - 0.219429).hole(0.095635 /2).moveTo(1.5 - 0.263507, 1.02857 - 0.219429).hole(0.095635 / 2))
result.val().exportStl("CoV.stl")