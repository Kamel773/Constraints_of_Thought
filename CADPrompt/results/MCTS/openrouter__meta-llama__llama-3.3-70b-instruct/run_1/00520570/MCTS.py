from cadquery import cq

cq.Workplane("XY").rect(0.767871/2, 0.012814/2).extrude(0.576632).edges().fillet(0.01).val().exportStl("MCTS.stl")