import cadquery as cq
result = (cq.Workplane("XY")
    .circle(0.166071 / 2).extrude(0.28139)
    .faces(">Z").workplane()
    .circle(0.364286 / 2).extrude(0.282321)
)
result.val().exportStl("MCTS_with_CoT.stl")