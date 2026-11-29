from cadquery import cq

tag = (cq.Workplane("XY")
         .rect(0.75, 0.75).extrude(0.16071)
         .faces("<Z").fillet(0.01)
           )

cut = (cq.Workplane("XY")
       .circle(0.1875 / 2).extrude(0.16071)
        )

result = tag.cut(cut)
result.val().exportStl("MCTS.stl")