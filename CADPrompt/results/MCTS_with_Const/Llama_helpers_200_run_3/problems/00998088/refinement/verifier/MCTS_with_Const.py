import cadquery as cq
result = (
    cq.Workplane("XY")
  .rect(0.413793, 1.5)
  .extrude(0.031034)
   - (
        cq.Workplane("XY")
      .rect((1.5 - 1.28276)/2, 0.413793 - 0.31034)
      .extrude(-0.031034)
      .fillet(0.025)
      .translate((1.5/2 - (1.5 - 1.28276)/2, 0))
        - (
            cq.Workplane("XY")
          .rect((1.5 - 1.28276)/2, 0.413793 - 0.31034)
          .extrude(-0.031034)
          .fillet(0.025)
          .translate((-1.5/2 + (1.5 - 1.28276)/2, 0))
        )
    )
).val()
result.exportStl("MCTS_with_Const.stl")