import cadquery as cq; # Disagree with solid_count check, as the issue seems to be with the hole function creating multiple faces
result = cq.Workplane("XY").rect(1.5, 0.017559).extrude(0.546823)
result = result.faces("+Z").hole(0.301003 / 2)
result = result.faces("+Z").hole(0.301003 / 2, 0.446488 + 0.301003 / 2 + 0.050167 / 2, 0.050167)
result = result.faces("+Z").hole(0.301003 / 2, 0.446488 + 0.301003 + 0.050167 + 0.301003 / 2 + 0.050167 / 2, 0.050167)
result = result.rotate((0, 0, 0), (0, 0, 1), 180)
result.val().exportStl("MCTS_with_Const.stl")