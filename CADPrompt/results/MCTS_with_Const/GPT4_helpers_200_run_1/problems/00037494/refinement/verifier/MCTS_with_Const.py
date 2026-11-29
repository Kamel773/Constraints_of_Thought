import cadquery as cq
outer_length = 0.23077
outer_width = 0.23077
extrude_depth = 0.75
padding = 0.023077
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding
result = cq.Workplane('XZ').center(0, 0).rect(outer_length, outer_width).extrude(extrude_depth, both=False)
result = result.faces('>Y').workplane(centerOption='CenterOfMass', origin=(0,0,0)).rect(inner_length, inner_width).cutBlind(-extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")