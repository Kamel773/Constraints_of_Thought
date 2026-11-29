import cadquery as cq
outer_length = 0.06
outer_width = 0.06
height = 0.75
padding = 0.0045
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding
pipe = (
    cq.Workplane('XY')
    .rect(outer_length, outer_width)
    .extrude(height)
    .faces('>Z').workplane()
    .rect(inner_length, inner_width)
    .cutBlind(-height)
)
result = pipe
result.val().exportStl("MCTS_with_Const.stl")