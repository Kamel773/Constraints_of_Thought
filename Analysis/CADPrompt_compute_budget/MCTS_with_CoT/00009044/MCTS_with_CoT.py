import cadquery as cq
cylinder = cq.Workplane("XY").circle(1.5 / 2).extrude(0.375)
cylinder = cylinder.faces("<Z").workplane(centerOption="CenterOfMass").hole(0.237219)
cylinder.val().exportStl("MCTS_with_CoT.stl")