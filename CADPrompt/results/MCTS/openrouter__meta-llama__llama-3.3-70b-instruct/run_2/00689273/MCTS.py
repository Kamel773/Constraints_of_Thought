from cadquery import cq

cylinder = cq.Workplane("XY").circle(0.325804).extrude(0.651607)
block = (cq.Workplane("XY")
              .rect(0.201998, 0.839006)
              .extrude(0.065161)
              .translate((0, 0, 0.325804 + 0.065161/2)))
result = cylinder.faces(">Z").workplane().split(block)
result = result.faces(">Z").workplane().circle(0.1).cutThruAll()
result.val().exportStl("MCTS.stl")