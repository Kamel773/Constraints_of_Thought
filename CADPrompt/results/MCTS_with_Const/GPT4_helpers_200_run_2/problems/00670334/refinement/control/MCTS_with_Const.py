import cadquery as cq
result = cq.Workplane("XY").rect(0.75, 0.4).extrude(0.2375)
result = result.faces(">Z").workplane(centerOption="CenterOfMass").hole(0.11875)
result.val().exportStl("MCTS_with_Const.stl")