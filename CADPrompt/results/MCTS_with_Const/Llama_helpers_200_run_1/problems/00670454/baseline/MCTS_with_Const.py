import cadquery as cq
result = (
    cq.Workplane("XY")
    .rect(1.125, 1.5)
    .extrude(0.039474)
    .faces("<Z").workplane()
    .moveTo(0.108553, 0.098684)
    .hole(0.059211 / 2)
    .faces("<Z").workplane()
    .moveTo(0.108553, 1.5 - 0.098684)
    .hole(0.059211 / 2)
)
result.val().exportStl("MCTS_with_Const.stl")