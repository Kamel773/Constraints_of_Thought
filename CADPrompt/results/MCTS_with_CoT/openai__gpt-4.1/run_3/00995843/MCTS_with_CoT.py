import cadquery as cq
result = cq.Workplane("XY").circle(0.567213 / 2).extrude(0.5625)
result = result.faces("+Z").workplane().circle(0.266022 / 2).extrude(0.1875)
result.val().exportStl("MCTS_with_CoT.stl")