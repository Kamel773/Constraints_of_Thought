import cadquery as cq
result = cq.Workplane("XY").circle(1.5 / 2).extrude(0.09494)
result = result.faces("<Z").workplane(centerOption="CenterOfBoundBox").hole(0.93038)
result.val().exportStl("MCTS_with_CoT.stl")