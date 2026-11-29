from cadquery import cq

cq.Workplane("XY").rect(0.375, 0.11438).extrude(0.75).val().exportStl("MCTS.stl")