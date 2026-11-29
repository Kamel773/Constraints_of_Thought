from cadquery import cq

cyl = (cq.Workplane("XY")
           .circle(0.75).extrude(0.09494)
           .faces("+Z")
           .workplane()
           .circle(0.46519)
           .cutThruAll()
           )

cyl.val().exportStl("MCTS.stl")