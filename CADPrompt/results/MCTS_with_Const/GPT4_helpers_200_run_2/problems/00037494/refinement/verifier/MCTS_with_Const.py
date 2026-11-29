import cadquery as cq
outer_size = 0.23077
inner_padding = 0.023077
extrude_len = 0.75
inner_size = outer_size - 2 * inner_padding
# Create outer square on XZ plane
result = cq.Workplane('XZ').rect(outer_size, outer_size).extrude(extrude_len)
# Cut inner square hole through the length
result = result.faces('>Y').workplane(origin=(0,0,0)).rect(inner_size, inner_size).cutBlind(-extrude_len)
result.val().exportStl("MCTS_with_Const.stl")
