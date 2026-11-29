import cadquery as cq
result = cq.Workplane("XY").rect(10, 10).extrude(1).fillet(0.1)
hole = result.faces("<Z").workplane().moveTo(5, 0).circle(1).cutThruAll()
hole.val().exportStl("MCTS_with_CoT.stl")