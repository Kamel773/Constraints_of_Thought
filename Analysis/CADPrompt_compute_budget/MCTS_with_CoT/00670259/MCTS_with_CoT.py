import cadquery as cq
outer_len = 0.06
outer_wid = 0.06
height = 0.75
padding = 0.0045
inner_len = outer_len - 2 * padding
inner_wid = outer_wid - 2 * padding
result = (
    cq.Workplane('XY')
    .rect(outer_len, outer_wid)
    .extrude(height)
    .faces('>Z')
    .workplane()
    .rect(inner_len, inner_wid)
    .cutBlind(-height)
)
result.val().exportStl("MCTS_with_CoT.stl")