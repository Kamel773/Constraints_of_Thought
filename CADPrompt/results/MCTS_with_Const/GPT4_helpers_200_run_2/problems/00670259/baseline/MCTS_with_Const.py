import cadquery as cq
# Dimensions in meters
outer_len = 0.06
outer_wid = 0.06
height = 0.75
padding = 0.0045
inner_len = outer_len - 2 * padding
inner_wid = outer_wid - 2 * padding
# Draw outer square
pipe = (
    cq.Workplane('XY')
    .rect(outer_len, outer_wid)
    .rect(inner_len, inner_wid)
    .extrude(height)
)
result = pipe
result.val().exportStl("MCTS_with_Const.stl")