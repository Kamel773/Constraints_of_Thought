import cadquery as cq
result = cq.Workplane("XY").box(1.5, 1.2,0.15)
result = result.faces("+Z").workplane().hole(0.675/2)
hole1 = result.faces("+Z").workplane().hole(0.1968/2)
result = result.union(hole1.move(cq.Vector(1.5/2 - 0.033 - 0.1968/2, 0, 0)))
hole2 = result.faces("+Z").workplane().hole(0.1968/2)
result = result.union(hole2.move(cq.Vector(-(1.5/2 - 0.033 - 0.1968/2), 0, 0)))
result.val().exportStl("CoV.stl")