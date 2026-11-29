import cadquery as cq
result = (cq.Workplane("XY").rect(0.86802, 0.86802).edges().add(cq.Workplane("XY").moveTo(0, 0.86802).circle(0.43401).edges())[0]).extrude(0.152284)
result.val().exportStl("MCTS_with_CoT.stl")