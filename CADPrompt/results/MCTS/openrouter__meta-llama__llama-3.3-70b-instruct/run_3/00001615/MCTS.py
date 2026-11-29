from cadquery import cq

cylinder = cq.Workplane("XY").circle(0.3).extrude(1.5)
rectangular_prism = cq.Workplane("XY").rect(0.235, 0.6).extrude(0.292)
result = cylinder.cut(rectangular_prism)
result.val().exportStl("MCTS.stl")