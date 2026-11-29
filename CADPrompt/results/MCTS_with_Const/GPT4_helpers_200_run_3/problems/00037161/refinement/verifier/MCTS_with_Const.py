import cadquery as cq
result = cq.Workplane("XY").box(1.5, 1.5, 0.0255)
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").rect(0.12, 0.24).cutBlind(-0.0255)
result.val().exportStl("MCTS_with_Const.stl")