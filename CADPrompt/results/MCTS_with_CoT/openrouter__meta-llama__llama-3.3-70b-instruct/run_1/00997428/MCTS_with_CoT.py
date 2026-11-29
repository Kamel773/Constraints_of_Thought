import cadquery as cq
result = (
  cq.Workplane("XY")
    .circle(0.251911).extrude(0.75)
    - cq.Workplane("XY")
      .circle(0.213158)
      .extrude(-0.710526)
    + cq.Workplane("XY")
      .circle(0.029605)
      .extrude(0.631579)
      .translate((0, 0, 0.75 - 0.049342 - 0.029605))
)
result.val().exportStl("MCTS_with_CoT.stl")