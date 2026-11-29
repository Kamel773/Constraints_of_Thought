import cadquery as cq
result = cq.Workplane("XY").box(1.16102,0.0729, 1.5)
result = result.faces("Z").workplane(-0.595655).hole(0.072899)
result = result.workplane(offset = 0.252909).hole(0.072899)
result = result.faces("Z").workplane(-0.595655).hole(0.072899)
result = result.workplane(offset = -0.127776).hole(0.072899)
result.val().exportStl("CoV.stl")