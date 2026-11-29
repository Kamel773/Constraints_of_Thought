import cadquery as cq
result = (
  cq.Workplane('XY')
   .rect(0.35, 0.725)
   .extrude(0.05)
   .union(
      cq.Workplane('XY').rect(1.175, 0.35).extrude(0.025)
     .translate((0, 0.35 / 2 + 0.725 - 0.025 / 2, 0))
    )
   .union(
      cq.Workplane('XY').rect(0.35, 0.725)
     .extrude(0.05)
     .translate((1.175 - 0.35, 0, 0))
    )
   .fillet(0.01)
)
result.val().exportStl("MCTS_with_CoT.stl")