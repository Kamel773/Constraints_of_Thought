import cadquery as cq
result = (
    cq.Workplane("XY")
   .circle(0.75).extrude(0.06)
   .union(
        cq.Workplane("XY")
       .circle(1.5 / 2).extrude(0.06)
       .cut(
            cq.Workplane("XY")
           .rect(0.21, 0.45)
           .center(0.75 / 2 + 0.12 + 0.21 / 2, 0)
           .extrude(0.06)
        )
       .cut(
            cq.Workplane("XY")
           .circle(0.75 / 2).extrude(0.375)
        )
    )
)
result.val().exportStl("MCTS_with_Const.stl")