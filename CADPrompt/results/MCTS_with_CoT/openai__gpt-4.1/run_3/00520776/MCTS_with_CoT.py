import cadquery as cq
result = cq.Workplane("XY").circle(1.5/2).extrude(0.381001)
result = result.faces("+Z").workplane(centerOption="CenterOfMass").circle(0.060198/2).cutThruAll()
result.val().exportStl("MCTS_with_CoT.stl")