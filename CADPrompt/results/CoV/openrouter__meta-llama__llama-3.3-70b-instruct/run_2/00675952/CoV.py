import cadquery as cq
result = cq.Workplane("XY").moveTo(0.592682, 0.191057).line(1.49593, 0).line(0, 0.382114).line(-0.585, 0).close().extrude(0.589754)
result = result.translate((26423, 0, 0))
result.val().exportStl("CoV.stl")