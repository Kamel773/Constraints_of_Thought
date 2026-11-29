from cadquery import cq

drawing = (cq.Workplane("XY").circle(0.3).extrude(1.5).faces(">Z").workplane().rect(0.235, 0.6).extrude(-0.292)).val().exportStl("MCTS.stl")