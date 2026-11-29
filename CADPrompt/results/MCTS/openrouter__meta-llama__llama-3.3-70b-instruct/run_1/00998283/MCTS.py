from cadquery import cq

cq.Workplane('XY').moveTo(0, -0.075).line(0.3, 0).line(-0.075, 0.15).line(-0.225, 0).close().extrude(0.75).val().exportStl("MCTS.stl")