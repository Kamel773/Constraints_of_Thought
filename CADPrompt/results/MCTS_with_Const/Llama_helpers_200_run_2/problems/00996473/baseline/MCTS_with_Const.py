import cadquery as cq
result = (
    cq.Workplane("XY")
    .rect(1.5,0.40625)
    .extrude(0.023438)
    .faces("<Z").hole(0.046875 / 2)
    .faces(">Z").hole(0.046875 / 2)
    .faces(">Z").hole(0.046875 / 2)
    .translate((0, 0, 0.023438 / 2))
    .translate((0.242188 + 0.039062, 0.048699, 0))
    .faces("<Z").hole(0.046875/ 2).translate((1.5 - (0.242228 + 0.39062) - 0.046875/ 2, 0.40625/ 2 - 0.048699 - 0.046875 / 2, 0))
    .faces("<Z").hole(0.046875/ 2).translate((1.5 - (0.242228 + 0.39062) - 0.046875/ 2, 0.40625/ 2 - 0.048699 + 0.046875 / 2, 0))
)
result.val().exportStl("MCTS_with_Const.stl")