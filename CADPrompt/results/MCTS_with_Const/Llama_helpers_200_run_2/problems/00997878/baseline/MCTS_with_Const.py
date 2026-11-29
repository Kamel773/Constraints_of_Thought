import cadquery as cq
result = (
    cq.Workplane("XY")
  .rect(0.448905, 0.75)
  .extrude(-0.136861)
    - (
        cq.Workplane("XY")
      .rect(0.328467, 0.229927)
      .extrude(-0.136861)
      .edges().fillet(0.01)
      .translate((0.060, 0.2605, 0))
    )
    - (
        cq.Workplane("XY")
      .rect(0.328467, 0.229927)
      .extrude(-0.136861)
      .edges().fillet(0.01)
      .translate((0.060, -0.2605, 0))
    )
).val()
result.exportStl("MCTS_with_Const.stl")