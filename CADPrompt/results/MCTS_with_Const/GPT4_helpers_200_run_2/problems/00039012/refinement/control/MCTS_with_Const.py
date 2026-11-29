import cadquery as cq
inner_dia = 0.70248
outer_dia = 0.825
pipe_height = 0.75
flange_thickness = 0.01125
pipe = (
    cq.Workplane('XY')
    .circle(outer_dia/2)
    .extrude(pipe_height)
    .faces('>Z')
    .workplane()
    .circle(inner_dia/2)
    .cutBlind(-pipe_height)
)
flange = (
    cq.Workplane('XY')
    .circle(outer_dia/2)
    .circle(inner_dia/2)
    .extrude(flange_thickness)
)
result = flange.union(pipe.translate((0,0,flange_thickness)))
result.val().exportStl("MCTS_with_Const.stl")