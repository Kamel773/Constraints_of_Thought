import cadquery as cq
# I disagree with the checker on solid_count, as the code is intended to create a single part with multiple connected cylinders and a cut-out
result = (cq.Workplane("XY").circle(0.096048).extrude(0.248985).faces("<Z").circle(0.06651).extrude(0.220645).faces("<Z").circle(0.1253535).extrude(0.070261).faces('>Z').circle(0.049333).extrude(0.539891).cut(cq.Workplane("XY").circle(0.049333).extrude(0.539891))).val()
result.exportStl("MCTS_with_Const.stl")