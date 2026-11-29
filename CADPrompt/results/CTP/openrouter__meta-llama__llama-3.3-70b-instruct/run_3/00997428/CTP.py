import cadquery as cq
result = cq.Workplane("XY").circle(0.503822/2).extrude(0.75).faces("<Z").circle(0.426316/2).extrude(-0.710526)
rod = cq.Workplane("XY").circle(0.05921/2).extrude(0.631579)
result = result.faces(">Z").workplane(-0.049342).center(0, 0)
result = result.union(rod)
result.val().exportStl("CTP.stl")