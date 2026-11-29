import cadquery as cq
result = cq.Workplane("XY").circle(0.503822/2).extrude(0.75)
result = result.faces("<Z").workplane().circle(0.426316/2).cutBlind(-0.710526)
rod = cq.Workplane("XY").circle(0.05921/2).extrude(0.631579)
result = result.faces(">Z").workplane().moveTo(0, -0.503822/2 + 0.05921/2).union(rod)
result.val().exportStl("CoV.stl")