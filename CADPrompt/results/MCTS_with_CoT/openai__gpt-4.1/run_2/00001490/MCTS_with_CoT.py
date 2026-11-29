import cadquery as cq
cylinder = cq.Workplane("XY").circle(0.75).extrude(0.48649)
hole = cylinder.workplane().hole(0.243243243243244, 0.48649)
hole.val().exportStl("MCTS_with_CoT.stl")