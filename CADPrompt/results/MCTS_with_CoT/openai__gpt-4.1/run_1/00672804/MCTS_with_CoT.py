import cadquery as cq
result = cq.Workplane("XY").rect(1.5, 1.5).extrude(0.1125)
result = result.faces("+Z").workplane(centerOption="CenterOfBoundBox").hole(0.15)
result.val().exportStl("MCTS_with_CoT.stl")